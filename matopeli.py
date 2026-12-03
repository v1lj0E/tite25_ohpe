# 'pip install PySide6' tarvitaan 
import sys
import random
import winsound
from PySide6.QtWidgets import QApplication, QGraphicsView, QGraphicsScene, QMenu
from PySide6.QtGui import QPainter, QPen, QBrush, QFont
from PySide6.QtCore import Qt, QTimer

# vakiot
CELL_SIZE = 20
GRID_WIDTH = 20
GRID_HEIGHT = 15
FOOD_COUNT = 3

class SnakeGame(QGraphicsView):
    def __init__(self):
        super().__init__()

        self.setScene(QGraphicsScene(self))
        self.setRenderHint(QPainter.Antialiasing)
        self.setSceneRect(0, 0, CELL_SIZE * GRID_WIDTH, CELL_SIZE * GRID_HEIGHT)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_game)
        
        # starting game by button
        self.game_started = False
        self.game_over = False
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
        key = event.key()
        if self.game_over:
            if key not in (Qt.Key_Left, Qt.Key_Right, Qt.Key_Up, Qt.Key_Down):
                self.scene().clear()
                self.start_game()
            event.accept()
            return

        if not self.game_started:
            self.game_started = True
            self.scene().clear()
            self.start_game()
            event.accept()
            return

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
            self.game_over = True
            game_over_text = self.scene().addText(
                "Game Over\nPress any key to start a new game",
                QFont("Arial", 18),
            )
            text_rect = game_over_text.boundingRect()
            text_x = (GRID_WIDTH * CELL_SIZE - text_rect.width()) / 2
            text_y = (GRID_HEIGHT * CELL_SIZE - text_rect.height()) / 2
            game_over_text.setPos(text_x, text_y)
            winsound.Beep(880, 600)
            return

        self.snake.insert(0, new_head)
        
       
        if new_head in self.foods:
            winsound.Beep(880, 150)
            self.score += 1
            self.foods.remove(new_head)
            self.foods.append(self.spawn_food())
        else:
            self.snake.pop()
    
        self.print_game()

        return

    def print_game(self):
        self.scene().clear()

        for segment in self.snake:
            x, y = segment
            self.scene().addRect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE, QPen(Qt.green), QBrush(Qt.green))

        for fx, fy in self.foods:
            self.scene().addRect(fx * CELL_SIZE, fy * CELL_SIZE, CELL_SIZE, CELL_SIZE, QPen(Qt.red), QBrush(Qt.red))
        self.scene().addText(f"Score: {self.score}", QFont("Arial", 12))
        if self.score == self.level_limit:
            self.level_limit += 5
            self.timer_delay = max(1, int(self.timer_delay * 0.9))
            self.timer.setInterval(self.timer_delay)

    def spawn_food(self):
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if (x, y) not in self.snake and (x, y) not in self.foods:
                return x, y
        
    def start_game(self):
        self.game_over = False
        self.direction = Qt.Key_Right
        self.snake = [(5, 5), (5, 6), (5, 7)]
        self.foods = []
        for _ in range(FOOD_COUNT):
            self.foods.append(self.spawn_food())
        self.score = 0
        self.level_limit = 5
        self.timer_delay = 300
        self.timer.start(self.timer_delay)

def main():
    app = QApplication(sys.argv)
    game = SnakeGame()
    game.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()