"""Cauta ponderi pentru boardFitness prin partide Mancala fara interfata grafica."""

import argparse
import csv
import random
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from functools import partial
from pathlib import Path
from statistics import mean, quantiles

from MonteCarlo import Simulation
from Board import Board


# Referința experimentului rămâne formula de dinaintea optimizării.
DEFAULT_WEIGHTS = (10, 15, 2, 3, 1.5, 6, 2)
WEIGHT_NAMES = ("puncte", "avantaj_puncte", "piese", "avantaj_piese",
                "capturi", "mutari_extra", "optiuni")
# Limite incluse, cu pas de 0,5.
LIMITS = (30, 30, 15, 15, 15, 30, 15)
OUTPUT = Path(__file__).resolve().parents[1] / "statistici_fitness"


class Candidate(Simulation):
    """În experiment variem doar ponderile celor șapte termeni din Fitness.py."""

    def __init__(self, weights):
        self.weights = weights

    def EvaluateMove(self, board, move):
        player = board.CurrentPlayer
        after = board.Clone()
        after.ApplyMove(move)
        store, opponent = (6, 13) if player == board.P1 else (13, 6)
        holes = after.holes
        pieces = sum(holes[store - 6:store])
        other_pieces = sum(holes[opponent - 6:opponent])
        moves = after.GetLegalMoves(player)
        captures = extra_moves = 0
        for hole in moves:
            end = after.simulatePieceMove(hole, player)
            if end == store:
                extra_moves += 1
            elif store - 6 <= end < store and holes[end] == 0:
                captures += 1

        features = (holes[store], holes[store] - holes[opponent], pieces,
                    pieces - other_pieces, captures, extra_moves, len(moves))
        return sum(x * w for x, w in zip(features, self.weights, strict=True))


def openings(count, rng):
    """Poziții distincte, neterminale, după 6–16 mutări legale aleatorii."""
    positions = {}
    while len(positions) < count:
        board = Board()
        for _ in range(rng.randint(6, 16)):
            board.ApplyMove(rng.choice(board.GetLegalMoves(board.CurrentPlayer)))
            if board.isOver():
                break
        if not board.isOver():
            key = (tuple(board.holes), board.CurrentPlayer == board.P1)
            positions[key] = None
    return list(positions)


def play(position, first, second):
    holes, p1_turn = position
    board = Board()
    board.holes = list(holes)
    board.CurrentPlayer = board.P1 if p1_turn else board.P2
    while not board.isOver():
        policy = first if board.CurrentPlayer == board.P1 else second
        move = policy.ChooseMove(board.CurrentPlayer, board, "fitness")
        board.ApplyMove(move)
    return board.holes[6] - board.holes[13]


@dataclass
class Result:
    weights: tuple
    # Diferențele finale de puncte în favoarea candidatului, ca P1 și ca P2.
    margins: list

    def __post_init__(self):
        values = [value for pair in self.margins for value in pair]
        self.wins = sum(x > 0 for x in values)
        self.draws = values.count(0)
        self.losses = len(values) - self.wins - self.draws
        self.score = (self.wins + self.draws / 2) / len(values)
        self.margin = mean(values)

    def rank(self):
        return self.score, self.margin

    def row(self):
        return [*self.weights, self.wins, self.draws, self.losses,
                round(100 * self.score, 4), round(self.margin, 4)]


def evaluate(weights, positions):
    candidate = Candidate(weights)
    reference = Candidate(DEFAULT_WEIGHTS)
    margins = [(play(pos, candidate, reference), -play(pos, reference, candidate))
               for pos in positions]
    return Result(weights, margins)


def random_gene(rng, limit):
    return rng.randint(0, 2 * limit) / 2


def offspring(population, rng):
    # Selecție prin turneu, încrucișare aritmetică și mutație prin resetare (lab. 8).
    def tournament():
        return max(rng.sample(population, 2), key=Result.rank).weights

    mother, father = tournament(), tournament()
    alpha = rng.random()
    return tuple(random_gene(rng, limit) if rng.random() < 0.2
                 else round(2 * (alpha * a + (1 - alpha) * b)) / 2
                 for a, b, limit in zip(mother, father, LIMITS))


def evolve(args, rng, pool, positions):
    genes = [DEFAULT_WEIGHTS]
    while len(genes) < args.population:
        candidate = tuple(random_gene(rng, limit) for limit in LIMITS)
        if candidate not in genes:
            genes.append(candidate)

    history = {}
    for generation in range(1, args.generations + 1):
        fresh = [w for w in genes if w not in history]
        for result in pool.map(partial(evaluate, positions=positions), fresh):
            history[result.weights] = (generation, result)
        population = [history[w][1] for w in genes]
        best = max(population, key=Result.rank)
        print(f"Generatia {generation}: {100 * best.score:.2f}%  {best.weights}", flush=True)
        if generation == args.generations:
            break

        # Elitism: păstrăm câștigătorul. Reevaluarea lui ar da aceleași rezultate.
        genes = [best.weights]
        while len(genes) < args.population:
            child = offspring(population, rng)
            if child not in genes and child not in history:
                genes.append(child)
    return sorted(history.values(), key=lambda item: item[1].rank(), reverse=True)


def finalists(history):
    # Comparăm și variante în care se schimbă o singură pondere a liderului.
    candidates = {DEFAULT_WEIGHTS: "initial"}
    for _, result in history:
        if result.weights != DEFAULT_WEIGHTS:
            candidates[result.weights] = f"top_{len(candidates)}"
        if len(candidates) == 6:
            break

    leader = history[0][1].weights
    for i, name in enumerate(WEIGHT_NAMES):
        variant = list(leader)
        if variant[i] != DEFAULT_WEIGHTS[i]:
            variant[i] = DEFAULT_WEIGHTS[i]
        else:
            variant[i] = 0
        candidates.setdefault(tuple(variant), "schimbat_" + name)
    return candidates


def paired_interval(result, rng):
    # Resamplăm poziții întregi, deoarece cele două partide sunt dependente.
    scores = [sum(1 if m > 0 else 0.5 if m == 0 else 0 for m in pair) / 2
              for pair in result.margins]
    n = len(scores)
    samples = [sum(rng.choices(scores, k=n)) / n for _ in range(5000)]
    limits = quantiles(samples, n=40, method="inclusive")
    return limits[0], limits[-1]


def save_csv(path, header, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


def run(args):
    rng = random.Random(args.seed)
    positions = openings(args.train + args.validation + args.test, rng)
    train = positions[:args.train]
    validation = positions[args.train:-args.test]
    test = positions[-args.test:]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        history = evolve(args, rng, pool, train)
        candidates = finalists(history)
        ranking = sorted(pool.map(partial(evaluate, positions=validation), candidates),
                         key=Result.rank, reverse=True)

    # Abia după selecție folosim testul independent. Nu mai modificăm ponderile.
    winner = ranking[0].weights
    print(f"Validare: {100 * ranking[0].score:.2f}%  {winner}", flush=True)
    result = evaluate(winner, test)
    low, high = paired_interval(result, random.Random(args.seed))

    folder = args.output
    folder.mkdir(parents=True, exist_ok=True)
    header = [*WEIGHT_NAMES, "victorii", "remize", "infrangeri", "scor_procent", "diferenta_medie"]
    save_csv(folder / "cautare.csv", ["generatie", *header],
             ([gen, *r.row()] for gen, r in history))
    save_csv(folder / "validare.csv", ["varianta", *header],
             ([candidates[r.weights], *r.row()] for r in ranking))
    save_csv(folder / "test.csv", [*header, "ic95_min", "ic95_max", "seed", "populatie",
                                   "generatii", "pozitii_cautare", "pozitii_validare", "pozitii_test"],
             [[*result.row(), round(100 * low, 4), round(100 * high, 4), args.seed,
               args.population, args.generations, args.train, args.validation, args.test]])
    save_csv(folder / "partide_test.csv", ["gropi_0_13", "la_mutare", "diferenta_ca_P1", "diferenta_ca_P2"],
             ([" ".join(map(str, holes)), 1 if turn else 2, *pair]
              for (holes, turn), pair in zip(test, result.margins)))

    print(f"Test: {result.wins} victorii, {result.draws} remize, {result.losses} infrangeri")
    print(f"Scor: {100 * result.score:.2f}% (IC 95%: {100 * low:.2f}% - {100 * high:.2f}%)")
    print(f"Fisiere CSV: {folder}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument("--seed", type=int, default=42, help="Valoarea initiala a generatorului aleatoriu")
    parser.add_argument("--population", type=int, default=20, help="Indivizi pe generatie")
    parser.add_argument("--generations", type=int, default=12, help="Numar de generatii")
    parser.add_argument("--train", type=int, default=80, help="Pozitii pentru cautare")
    parser.add_argument("--validation", type=int, default=384, help="Pozitii pentru alegerea finalistului")
    parser.add_argument("--test", type=int, default=1200, help="Pozitii pentru testul independent")
    parser.add_argument("--workers", type=int, default=4, help="Procese paralele")
    parser.add_argument("--output", type=Path, default=OUTPUT, help="Director pentru cele patru fisiere CSV")
    options = parser.parse_args()
    if options.population < 2 or min(options.generations, options.train, options.validation,
                                     options.test, options.workers) < 1:
        parser.error("Populatia trebuie sa aiba minim 2 indivizi, celelalte dimensiuni minim 1.")
    run(options)
