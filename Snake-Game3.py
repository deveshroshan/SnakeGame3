import random
import tkinter as tk

WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE

BG_COLOR = "#111111"
GRID_COLOR = "#222222"
SNAKE_COLOR = "#2ecc71"
FOOD_COLOR = "#e74c3c"
TEXT_COLOR = "#ffffff"
OVER_COLOR = "#ff6b6b"

root = tk.Tk()
root.title("Snake Game")
root.resizable(False, False)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg=BG_COLOR, highlightthickness=0)
canvas.pack()

score_var = tk.StringVar(value="Score: 0")
score_label = tk.Label(root, textvariable=score_var, bg=BG_COLOR, fg=TEXT_COLOR, font=("Arial", 14, "bold"))
score_label.pack(fill="x")

status_label = tk.Label(root, text="", bg=BG_COLOR, fg=OVER_COLOR, font=("Arial", 12, "bold"))
status_label.pack(pady=(0, 10))

state = {
    "snake": [],
    "direction": (1, 0),
    "food": None,
    "score": 0,
    "game_over": False,
}


def spawn_food(snake):
    while True:
        food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
        if food not in snake:
            return food


def reset_game():
    state["snake"] = [
        (GRID_WIDTH // 2, GRID_HEIGHT // 2),
        (GRID_WIDTH // 2 - 1, GRID_HEIGHT // 2),
        (GRID_WIDTH // 2 - 2, GRID_HEIGHT // 2),
    ]
    state["direction"] = (1, 0)
    state["food"] = spawn_food(state["snake"])
    state["score"] = 0
    state["game_over"] = False
    status_label.config(text="")
    draw_game()


def draw_game():
    canvas.delete("all")

    for x in range(0, WIDTH, CELL_SIZE):
        canvas.create_line(x, 0, x, HEIGHT, fill=GRID_COLOR)
    for y in range(0, HEIGHT, CELL_SIZE):
        canvas.create_line(0, y, WIDTH, y, fill=GRID_COLOR)

    for x, y in state["snake"]:
        canvas.create_rectangle(
            x * CELL_SIZE,
            y * CELL_SIZE,
            x * CELL_SIZE + CELL_SIZE,
            y * CELL_SIZE + CELL_SIZE,
            fill=SNAKE_COLOR,
            outline="#1f8a4c",
        )

    fx, fy = state["food"]
    canvas.create_oval(
        fx * CELL_SIZE,
        fy * CELL_SIZE,
        fx * CELL_SIZE + CELL_SIZE,
        fy * CELL_SIZE + CELL_SIZE,
        fill=FOOD_COLOR,
        outline="#b83c2f",
    )

    score_var.set(f"Score: {state['score']}")
    if state["game_over"]:
        status_label.config(text="Game Over! Press Enter to restart")


def change_direction(new_direction):
    dx, dy = state["direction"]
    ndx, ndy = new_direction
    if (dx, dy) == (-ndx, -ndy):
        return
    state["direction"] = new_direction


def move_snake():
    if state["game_over"]:
        return

    dx, dy = state["direction"]
    head_x, head_y = state["snake"][0]
    new_head = (head_x + dx, head_y + dy)

    if (
        new_head[0] < 0
        or new_head[0] >= GRID_WIDTH
        or new_head[1] < 0
        or new_head[1] >= GRID_HEIGHT
        or new_head in state["snake"][:-1]
    ):
        state["game_over"] = True
        draw_game()
        return

    state["snake"].insert(0, new_head)
    if new_head == state["food"]:
        state["score"] += 1
        state["food"] = spawn_food(state["snake"])
    else:
        state["snake"].pop()

    draw_game()
    root.after(100, move_snake)


def handle_key(event):
    key = event.keysym
    if key == "Up":
        change_direction((0, -1))
    elif key == "Down":
        change_direction((0, 1))
    elif key == "Left":
        change_direction((-1, 0))
    elif key == "Right":
        change_direction((1, 0))
    elif key == "Return" and state["game_over"]:
        reset_game()


root.bind("<KeyPress>", handle_key)
canvas.focus_set()

reset_game()
move_snake()
root.mainloop()