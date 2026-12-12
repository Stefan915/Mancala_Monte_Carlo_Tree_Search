### Scop:

Implementarea jocului Mancala cu posibilitatea de a juca impotriva calculatorului, algoritmul folosit pentru adversar fiind unul bazat pe cautarea pe arbori Monte Carlo. Jocul ales este unul potrivit datorita complexitatii sale ridicate din punct de vedere al strategiei alese (este foarte influentat de numarul de niveluri parcurse) si simplitatii mutarilor (la un moment dat, un jucator are de ales doar dintre 6 mutari), fapt care poate demonstra in mod foarte usor cresterea capacitatii de joc al adversarului cu un cost computational mai mic. Desi are un numar de mutari posibile la un moment dat foarte mic, complexitatea creste exponential datorita multitudinii de factori la care jucatorul trebuie sa fie atent, avand aproximativ 6^20 stari posibile.
----------------------------------------------------------------------------------------------
### Limbaje:
- Python:
  - Jocul principal + AI
- Matlab (poate)
  - Studiu de caz
  - Simulare
  - Grafice interesante formule/progres joc
----------------------------------------------------------------------------------------------
### Membri:
| Persoană | Contribuția la MCTS | Responsabilități | Scop |
|---|---|---|---|
| **1 - Arbore și selecție** | Structura nodurilor; selecția cu UCT/UCB1; extinderea arborelui prin mutări neexplorate | Vizualizarea arborelui și a statisticilor nodurilor în `MCVisualizer.py` | Dintr-o stare de joc, construiește arborele și selectează/extinde nodul de la care începe simularea |
| **2 - Simulare și reguli** | Simularea unei partide (*rollout*); politică aleatoare, apoi o variantă euristică; calculul recompensei | Regulile complete în `GameLogic.py`, funcțiile de evaluare în `Fitness.py` și verificarea cazurilor speciale | Poate simula corect o partidă din orice stare și poate întoarce rezultatul |
| **3 - Retropropagare și integrare** | Retropropagarea rezultatelor; bucla completă MCTS; bugetul de iterații/timp; alegerea mutării finale | Integrarea în `Bot.MakeDecision()`, interfața minimă de joc și experimentele de performanță | Calculatorul folosește MCTS într-o partidă om–calculator, cu dificultate configurabilă |

| **Vrinceanu Sterica**                 | **Buzatu Stefan**                   | **Gheorghiu Adelina Ioana**         |
|---------------------------------------|-------------------------------------|-------------------------------------|
| Proiectarea arborelui                 | Proiectarea stării                  | Proiectarea fluxului aplicației     |
| Implementarea selecției și extinderii | Implementarea regulilor             | Bucla completă MCTS                 |
| Statisticile căutării                 | Simulare și recompensă              | Bot și configurarea simulărilor     |
| Experimente și grafice                | Suport pentru colegi și experimente | Interfața jocului                   |
| Verificarea componentei               | Verificarea componentei             | Verificarea componentei             |
| Documentație                          | Documentație                        | Documentație                        |
| Verificarea unui coleg și integrare   | Verificarea unui coleg și integrare | Verificarea unui coleg și integrare |