import arcade
import GameLogic as GL
import Input as I

BOARD_SIZE_X = 300
BOARD_SIZE_Y = 300

SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080
SCREEN_TITLE = "Mancala"

class MyGame(arcade.Window):

    def __init__(self):
        global mousePressed
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)

        self.background_color = arcade.color.DARK_SLATE_BLUE
        self.Board = GL.Board()

        I.mousePressed = False

    def on_draw(self):
        self.clear()

    def on_update(self, delta_time):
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
