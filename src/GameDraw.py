import arcade
import Board as GL
import Input as I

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
        self.init = True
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
        self.pit_labels = {
            index: arcade.Text("", x, y, text_color, 22, anchor_x="center", anchor_y="center")
            for index, (x, y, _, _) in self.Board.pit_positions.items()
        }

        self.status_label = arcade.Text("", 500, 50, text_color, 15, anchor_x="center", anchor_y="center")
        self.labels = [
            arcade.Text("Mancala", 500, 450, text_color, 32, font_name="Georgia", anchor_x="center",  anchor_y="center"),
            arcade.Text("Calculator", 500, 400, text_color, 13, anchor_x="center",  anchor_y="center"),
            arcade.Text("Tu", 500, 100, text_color, 13, anchor_x="center",  anchor_y="center")
        ]


    def on_draw(self):
        self.clear()
        self.Board.Draw()

        for index, count_label in self.pit_labels.items():
            count_label.text = str(self.Board.holes[index])
            count_label.draw()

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

    def on_update(self, delta_time):

        if self.init:
            self.init = False
            self.Board.Init()

        self.Board.Update()

        # Trebuie sa fie mereu la finalul update-ului
        I.mousePressed = False


    def on_mouse_press(self, x, y, button, modifiers):
        global mousePressed, mouseX, mouseY
        if button == arcade.MOUSE_BUTTON_LEFT:
            print("Click")
            I.mouseX = x
            I.mouseY = y
            I.mousePressed = True