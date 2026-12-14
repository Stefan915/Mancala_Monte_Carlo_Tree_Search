import arcade
import Board as GL
import Input as I
import Player
from MCVisualizer import Button, Text, DrawTree, ChildX

BOARD_SIZE_X = 300
BOARD_SIZE_Y = 300

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 500
SCREEN_TITLE = "Mancala"

class MyGame(arcade.Window):

    def __init__(self):
        global mousePressed
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)

        self.background_color = arcade.color.BUBBLE_GUM
        self.Board = GL.Board()
        self.tab = 0
        self.node = None
        self.values = ["50", "100", "10"]
        self.field = None
        self.human_bot_input = None
        self.running = False
        self.results = [0, 0, 0]
        self.match = None
        I.mousePressed = False

        self.Board.pit_positions = {
            13: (120, 250, 100, 200),
            6: (880, 250, 100, 200),
        }
        for col in range(6):
            x = 250 + col * 100
            self.Board.pit_positions[col] = (x, 200, 84, 50)
            self.Board.pit_positions[12 - col] = (x, 300, 84, 50)

        text_color = arcade.color.DARK_BLUE
        self.pit_labels = {}
        for index, (x, y, _, height) in self.Board.pit_positions.items():
            is_store = index in (6, 13)
            label_y = y if is_store else y - height / 2 - 20
            self.pit_labels[index] = arcade.Text(
                "", x, label_y, text_color, 22 if is_store else 16,
                anchor_x="center", anchor_y="center"
            )

        self.status_label = arcade.Text("", 500, 50, text_color, 15, anchor_x="center", anchor_y="center")
        self.labels = [
            arcade.Text("Calculator", 500, 400, text_color, 13, anchor_x="center",  anchor_y="center"),
            arcade.Text("Tu", 500, 100, text_color, 13, anchor_x="center",  anchor_y="center")
        ]


    def on_draw(self):
        self.clear()
        for i, name in enumerate(["Joc", "Arbore", "Boti 1v1"]):
            Button(name, 100 + i * 165, 465, self.tab == i)

        if self.tab == 1:
            DrawTree(self.Board.P2.MonteCarlo.Root, self.node)
            return
        if self.tab == 2:
            self.DrawMatch()
            return

        editing = self.human_bot_input is not None
        value = self.human_bot_input if editing else self.Board.P2.Iterations

        Button(f"Iteratii: {value}", 660, 465, editing)
        Button("Joc nou", 900, 465)
        self.Board.Draw()

        for index, count_label in self.pit_labels.items():
            count = self.Board.holes[index]
            count_label.text = str(count)
            count_label.draw()

            if index in (6, 13) or count == 0:
                continue

            x, y, _, _ = self.Board.pit_positions[index]

            rows = (count + 7) // 8

            for i in range(count):
                row, col = divmod(i, 8)
                balls_in_row = min(8, count - row * 8)
                ball_x = x + (col - (balls_in_row - 1) / 2) * 6.5
                ball_y = y + ((rows - 1) / 2 - row) * 6.5
                arcade.draw_circle_filled(ball_x, ball_y, 3, arcade.color.DARK_BLUE)

        if self.Board.isOver():
            winner, _ = self.Board.getBiggestScore()
            messages = {0.5: "Remiza", 1: "Ai castigat!", 2: "Calculatorul a castigat."}
            self.status_label.text = messages[winner]
        elif self.Board.CurrentPlayer is self.Board.P1:
            self.status_label.text = "Randul tau. Alege o groapa din randul de jos."
        else:
            self.status_label.text = "Randul calculatorului"

        self.status_label.draw()
        for label in self.labels:
            label.draw()

    def DrawMatch(self):
        Text("Boti 1v1", 500, 390, 24)
        for i, label in enumerate(["Bot 1 - iteratii", "Bot 2 - iteratii", "Partide"]):
            x = 250 + i * 250
            Text(label, x, 335)
            Button(self.values[i], x, 290, self.field == i)

        Text("Iteratii pe mutare (1-5000). Botii incep pe rand.", 500, 245, 12)
        Button("Stop" if self.running else "Start", 500, 195)
        games = sum(self.results)
        if games:
            Text(f"Partide: {games}/{self.values[2]}     Remize: {self.results[0]}", 500, 135)
            for i in [1, 2]:
                wins = self.results[i]
                Text(f"Bot {i}: {wins} victorii ({100 * wins / games:.1f}%)", 50 + i * 300, 85)
        elif self.running:
            Text("Se joaca prima partida...", 500, 125)
        elif not self.ValidInputs():
            Text("Valorile trebuie sa fie intre 1 si 5000.", 500, 125)
        else:
            Text("Alege un camp si scrie o valoare intre 1 si 5000.", 500, 125)

    def ValidInputs(self):
        return all(value and 1 <= int(value) <= 5000 for value in self.values)

    def PlayMatch(self):
        if self.match is None:
            self.match = GL.Board()
            self.match.P1 = Player.Bot(self.match, int(self.values[0]))
            self.match.P2.Iterations = int(self.values[1])
            self.match.CurrentPlayer = self.match.P1
            if sum(self.results) % 2:
                self.match.CurrentPlayer = self.match.P2

        self.match.Update()
        if self.match.isOver():
            winner, _ = self.match.getBiggestScore()
            if winner == 0.5:
                winner = 0
            self.results[winner] += 1
            self.match = None
            self.running = sum(self.results) < int(self.values[2])

    def on_update(self, delta_time):
        if self.tab == 0:
            self.Board.Update()
        elif self.tab == 2 and self.running:
            self.PlayMatch()
        I.mousePressed = False

    def on_mouse_press(self, x, y, button, modifiers):
        if button != arcade.MOUSE_BUTTON_LEFT:
            return

        self.field = None
        self.human_bot_input = None
        if self.tab == 0 and abs(x - 660) <= 75 and abs(y - 465) <= 20:
            self.human_bot_input = ""
            return
        if abs(y - 465) <= 20:
            for i in range(3):
                if abs(x - 100 - i * 165) <= 75:
                    self.tab = i
                    self.node = self.Board.P2.MonteCarlo.Root
                    I.mousePressed = False
            if self.tab == 0 and abs(x - 900) <= 75:
                self.Board.initHoles()
                self.Board.CurrentPlayer = self.Board.P1
                self.Board.P2.MonteCarlo.Root = None
                self.node = None
                I.mousePressed = False
            return

        if self.tab == 0:
            I.mouseX = x
            I.mouseY = y
            I.mousePressed = True
        elif self.tab == 1 and self.node:
            if abs(x - 100) <= 75 and abs(y - 50) <= 20 and self.node.Parent:
                self.node = self.node.Parent
            elif abs(y - 180) <= 20:
                for i, child in enumerate(self.node.Children):
                    if abs(x - ChildX(self.node, i)) <= 75:
                        self.node = child
                        break
        elif self.tab == 2:
            if abs(y - 290) <= 20 and not self.running:
                for i in range(3):
                    if abs(x - 250 - i * 250) <= 75:
                        self.field = i
            if abs(x - 500) <= 75 and abs(y - 195) <= 20:
                if self.running:
                    self.running = False
                elif self.ValidInputs():
                    self.results = [0, 0, 0]
                    self.match = None
                    self.running = True

    def on_key_press(self, key, modifiers):
        if self.human_bot_input is not None:
            if key == arcade.key.BACKSPACE:
                self.human_bot_input = self.human_bot_input[:-1]
            elif key == arcade.key.ENTER and self.human_bot_input:
                iterations = int(self.human_bot_input)
                if 1 <= iterations <= 5000:
                    self.Board.P2.Iterations = iterations
                    self.human_bot_input = None
            return
        if self.field is None:
            return
        if key == arcade.key.BACKSPACE:
            self.values[self.field] = self.values[self.field][:-1]
            self.results = [0, 0, 0]

    def on_text(self, text):
        if self.human_bot_input is not None:
            if len(text) == 1 and text in "0123456789":
                if len(self.human_bot_input) < 4:
                    self.human_bot_input += text
            return
        if self.field is None or text not in "0123456789":
            return
        value = self.values[self.field] + text
        if len(value) <= 5:
            self.values[self.field] = value
            self.results = [0, 0, 0]
