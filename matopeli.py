# 'pip install PySide6' tarvitaan 
import sys
import random
from PySide6.QtWidgets import QApplication, QGraphicsView, QGraphicsScene, QMenu
from PySide6.QtGui import QPainter, QPen, QBrush, QFont
from PySide6.QtCore import Qt, QTimer
from PySide6.QtCore import Qt, QTimer, QElapsedTimer

# vakiot
CELL_SIZE = 20
GRID_WIDTH = 20
GRID_HEIGHT = 15
TICK_MS = 150
FRAME_MS = 16

class SnakeGame(QGraphicsView):
    def __init__(self):
        super().__init__()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_game)

        self.frame_timer = QTimer(self)
        self.frame_timer.timeout.connect(self.print_game)

        self.tick_clock = QElapsedTimer()
        self.prev_snake = []

        self.setScene(QGraphicsScene(self))
        self.setRenderHint(QPainter.Antialiasing)
        self.setSceneRect(0, 0, CELL_SIZE * GRID_WIDTH, CELL_SIZE * GRID_HEIGHT)
        
        # starting game by button
        self.game_started = False
        self.setFocusPolicy(Qt.StrongFocus)
        self.init_screen()

    def init_screen(self):
        start_text = self.scene().addText("Press any key to start", QFont("Arial", 18))
        text_width = start_text.boundingRect().width()
        text_height = start_text.boundingRect().height()
        text_x = (GRID_WIDTH * CELL_SIZE - text_width) / 2
        text_y = (GRID_HEIGHT * CELL_SIZE - text_height) / 2
        start_text.setPos(text_x, text_y)

    def keyPressEvent(self, event):
        if not self.game_started:
            self.game_started = True
            self.scene().clear()
            self.start_game()
            event.accept()
            return

        key = event.key()
        if key in (Qt.Key_Left, Qt.Key_Right, Qt.Key_Up, Qt.Key_Down):
            # päivitetään suunta vain jos se ei ole vastakkainen valitulle suunnalle
            if key == Qt.Key_Left and self.direction != Qt.Key_Right:
                self.direction = key
            elif key == Qt.Key_Right and self.direction != Qt.Key_Left:
                self.direction = key
            elif key == Qt.Key_Up and self.direction != Qt.Key_Down:
                self.direction = key
            elif key == Qt.Key_Down and self.direction != Qt.Key_Up:
                self.direction = key

    def update_game(self):
        head_x, head_y = self.snake[0]

        if self.direction == Qt.Key_Left:
            new_head = (head_x - 1, head_y)
        elif self.direction == Qt.Key_Right:
            new_head = (head_x + 1, head_y)
        elif self.direction == Qt.Key_Up:
            new_head = (head_x, head_y - 1)
        elif self.direction == Qt.Key_Down:
            new_head = (head_x, head_y + 1)

        if new_head in self.snake or not (0 <= new_head[0] < GRID_WIDTH) or not (0 <= new_head[1] < GRID_HEIGHT):
            self.timer.stop()
            self.frame_timer.stop()
            return

        self.prev_snake = list(self.snake)
        self.snake.insert(0, new_head)
        self.snake.pop()

        if new_head == self.food:
            self.food = self.spawn_food()

        self.tick_clock.restart()

    def print_game(self):
        self.scene().clear()

        t = min(self.tick_clock.elapsed() / TICK_MS, 1.0)

        for i, (x, y) in enumerate(self.snake):
            # edellinen paikka: sama indeksi vanhassa käärmeessä,
            # tai viimeinen segmentti jos käärme kasvoi
            px, py = self.prev_snake[min(i, len(self.prev_snake) - 1)]
            draw_x = (px + (x - px) * t) * CELL_SIZE
            draw_y = (py + (y - py) * t) * CELL_SIZE
            self.scene().addRect(draw_x, draw_y, CELL_SIZE, CELL_SIZE,
                                 QPen(Qt.green), QBrush(Qt.green))

        fx, fy = self.food
        self.scene().addRect(fx * CELL_SIZE, fy * CELL_SIZE, CELL_SIZE, CELL_SIZE,
                             QPen(Qt.red), QBrush(Qt.red))

    def spawn_food(self):
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if (x, y) not in self.snake:
                return x, y
        
    def start_game(self):
        self.direction = Qt.Key_Right
        self.snake = [(5, 5), (5, 6), (5, 7)]
        self.prev_snake = list(self.snake)
        self.food = self.spawn_food()
        self.timer.start(TICK_MS)
        self.frame_timer.start(FRAME_MS)
        self.tick_clock.start()

def main():
    app = QApplication(sys.argv)
    game = SnakeGame()
    game.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()