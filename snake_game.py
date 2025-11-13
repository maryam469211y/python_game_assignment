import tkinter as tk
import random



# --- Snake Game ---


WIDTH = 400
HEIGHT = 400
SIZE = 20

root = tk.Tk()
root.title("Snake Game")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#222222")
canvas.pack()

snake = [(100, 100), (80, 100), (60, 100)]
snake_dir = "Right"
food = None
score = 0
running = True
score_text = None  # will store the on-screen score

def create_food():
    global food
    x = random.randint(0, (WIDTH - SIZE) // SIZE) * SIZE
    y = random.randint(0, (HEIGHT - SIZE) // SIZE) * SIZE
    food = (x, y)
    canvas.create_rectangle(x, y, x + SIZE, y + SIZE, fill="#00FF00", tags="food")

def move_snake():
    global running, snake, food ,score
    if not running: return

    x, y = snake[0]
    if snake_dir == "Up": y -= SIZE
    elif snake_dir == "Down": y += SIZE
    elif snake_dir == "Left": x -= SIZE
    elif snake_dir == "Right": x += SIZE

    new_head = (x, y)
    if x < 0 or y < 0 or x >= WIDTH or y >= HEIGHT or new_head in snake:
        running = False
        canvas.create_text(WIDTH/2, HEIGHT/2-20, text="Game Over", fill="red", font=("Arial", 24))
        canvas.create_text(WIDTH/2, HEIGHT/2+20, text="Press 'R' to Restart", fill="white", font=("Arial", 16))
        return

    snake.insert(0, new_head)
    canvas.create_rectangle(x, y, x + SIZE, y + SIZE, fill="green")

    if new_head == food:
        score += 1
        update_score()
        root.title(f" snake Game | Score: {score}")
        
        canvas.delete("food")
        create_food()
    else:
        tail = snake.pop()
        canvas.create_rectangle(tail[0], tail[1], tail[0]+SIZE, tail[1]+SIZE, fill="black", outline="black")

    root.after(100, move_snake)


def change_dir(event):
    global snake_dir
    keys = {"Up", "Down", "Left", "Right"}
    if event.keysym in keys:
        snake_dir = event.keysym

def update_score():
    global score_text
    if score_text:
        canvas.delete(score_text)  # remove old score
    score_text = canvas.create_text(10, 10, text=f"Score: {score}", fill="white", font=("Arial", 14), anchor="nw")


def restart_game(event=None):
    global snake, snake_dir, food, score, running
    canvas.delete("all")
    snake = [(100, 100), (80, 100), (60, 100)]
    snake_dir = "Right"
    score = 0
    update_score()
    running = True
    root.title("Snake Game | Score: 0")
    create_food()
    move_snake()

canvas.bind_all("<Key>", change_dir)
root.bind("r", restart_game)  # Press 'R' to restart
create_food()
move_snake()
root.mainloop()
