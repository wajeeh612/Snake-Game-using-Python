from tkinter import *
import random, math

GAME_WIDTH = 480
GAME_HEIGHT = 480
SPACE_SIZE = 30
SPEED = 80
SNAKE_LENGTH_AT_START = 4
SNAKE_COLOUR = "#64e3a1"
FOOD_COLOUR = "#FFDE21"
BACKGROUND_COLOUR = "#2C2D2D"

def start_game(event=None):
    global game_started, snake, food
    if not game_started:
        game_started = True
        canvas.delete("start_text")   # Remove the start text
        snake = Snake()               # Create the snake here
        food = Food(snake.coordinates)  # Create the food here
        next_turn(snake, food)        # Start the game loop


class Snake:
    def __init__(self):
        self.body = SNAKE_LENGTH_AT_START
        self.coordinates = []
        self.squares = []

        start_x = (GAME_WIDTH // 2 // SPACE_SIZE) * SPACE_SIZE
        start_y = (GAME_HEIGHT // 2 // SPACE_SIZE) * SPACE_SIZE

        for i in range(SNAKE_LENGTH_AT_START):
            self.coordinates.append([start_x - i * SPACE_SIZE, start_y])

        for x, y in self.coordinates:
            square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOUR, tag = "snake")
            self.squares.append(square)

class Food:
    def __init__(self,snake_coordinates):

        while True:
            x = random.randint(0, (GAME_WIDTH // SPACE_SIZE) - 1) * SPACE_SIZE
            y = random.randint(0, (GAME_HEIGHT // SPACE_SIZE) - 1) * SPACE_SIZE

            if [x, y] not in snake_coordinates:
                self.coordinates = [x, y]
                break

        # Calculate hexagon points (centered in the grid cell also called "SPACE_SIZE" in our case)
        # This will make our food in a hexagonal shape.
        center_x = x + SPACE_SIZE / 2
        center_y = y + SPACE_SIZE / 2
        radius = SPACE_SIZE / 2

        points = []
        for i in range(6):
            angle_deg = 60*i
            angle_rad = math.radians(angle_deg)
            px = center_x + radius * math.cos(angle_rad)
            py = center_y + radius * math.sin(angle_rad)
            points.extend([px, py])

        canvas.create_polygon(points, fill = FOOD_COLOUR, tag="food")



def next_turn(snake, food):
    x, y = snake.coordinates[0]

    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE

    snake.coordinates.insert(0, (x, y))

    square = canvas.create_rectangle( x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill = SNAKE_COLOUR )

    snake.squares.insert(0, square)

    if x == food.coordinates[0] and y == food.coordinates[1]:

        global score
        score += 1

        label.config(text = "Score:{}".format(score))

        canvas.delete("food")
        food = Food(snake.coordinates)



    else:
        del snake.coordinates[-1]

        canvas.delete(snake.squares[-1])

        del snake.squares[-1]


    if collision(snake):
        game_over()


    else:
        window.after(SPEED, next_turn, snake, food)



def collision(snake):
    x,y = snake.coordinates[0]

    if x < 0 or x >= GAME_WIDTH:
        return True
    elif y < 0 or y >= GAME_HEIGHT:
        return True

    for snake_body in snake.coordinates[1:]:
        if x == snake_body[0] and y == snake_body[1]:
            print("Game Over")
            return True

    return False

def change_direction(new_direction):

    global direction

    if new_direction == "up":
        if direction != "down":
            direction = new_direction

    elif new_direction == "down":
        if direction != "up":
            direction = new_direction

    elif new_direction == "right":
        if direction != "left":
            direction = new_direction

    elif new_direction == "left":
        if direction != "right":
            direction = new_direction



def game_over():
    canvas.delete(ALL)
    canvas.create_text(canvas.winfo_width()/2, canvas.winfo_height()/2, text = "Game Over",
                       font = ("Arial", 60), fill = "white", tag = "game_over" )



window = Tk()
window.title("Snake Game")
window.resizable(False, False)

direction = "right"
score = 0

label = Label(window, text = "Score:{}".format(score), font = ("Fonseca", 40))
canvas = Canvas(window, bg = BACKGROUND_COLOUR ,width = GAME_WIDTH, height = GAME_HEIGHT)

label.pack()
canvas.pack()

window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()


x = int((screen_width / 2) - (window_width / 2))
y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{x}+{y}")



window.bind("<Up>", lambda event: change_direction("up"))
window.bind("<Down>", lambda event: change_direction("down"))
window.bind("<Right>", lambda event: change_direction("right"))
window.bind("<Left>", lambda event: change_direction("left"))


window.bind("<Key>", start_game)
game_started = False

canvas.create_text(GAME_WIDTH/2, GAME_HEIGHT/2,
                   text="Press any key to start",
                   font=("Arial", 24),
                   fill="Green",
                   tag="start_text")


"""
# ******** Test Food Spawn Collision ********

snake = Snake()  # Create a test snake
collision_found = False

snake = Snake()  # Create a test snake

for i in range(1000):
    food = Food(snake.coordinates)
    if food.coordinates in snake.coordinates:
        print(f"Collision detected at iteration {i}: {food.coordinates}")
        break
else:
    print("No collisions detected in 1000 iterations. Food spawning is safe.")

"""

# --- Start the actual game window ---
window.mainloop()

