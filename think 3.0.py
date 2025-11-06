from ursina import *
from random import choice

app = Ursina()

window.title = "THINK - Puzzle Game"
window.borderless = False
window.fullscreen = False
window.color = color.black

# ------------- GLOBAL VARIABLES -------------
current_level = 0
total_levels = 10  # You can increase to 50 later
timer_duration = 20
time_left = timer_duration
riddle_answered = False
game_started = False

# ------------- RIDDLE DATA -------------
riddles = [
    ("What has to be broken before you can use it?", "egg"),
    ("I’m tall when I’m young, and short when I’m old. What am I?", "candle"),
    ("What month of the year has 28 days?", "all"),
    ("What is full of holes but still holds water?", "sponge"),
    ("What question can you never answer yes to?", "are you asleep"),
    ("What goes up but never comes down?", "age"),
    ("What gets wet while drying?", "towel"),
    ("What can you catch but not throw?", "cold"),
    ("What has many keys but can’t open a single lock?", "piano"),
    ("Where does today come before yesterday?", "dictionary")
]

# ------------- MENU UI -------------
menu_bg = Entity(model='quad', scale=(16,9), color=color.black)
title = Text("THINK", scale=4, origin=(0,0), y=0.3, color=color.azure)

start_button = Button(text="START GAME", color=color.green, scale=(0.3,0.1), y=0.05)
how_button = Button(text="HOW TO PLAY", color=color.orange, scale=(0.3,0.1), y=-0.1)
quit_button = Button(text="QUIT", color=color.red, scale=(0.3,0.1), y=-0.25)

how_text = Text(
    "You have 20 seconds to solve the riddle.\n"
    "Type your answer and press ENTER.\n"
    "If you fail, walls will crush you!",
    origin=(0,0),
    y=-0.6,
    enabled=False,
    color=color.azure
)

# ------------- GAME ENTITIES -------------
Sky(color=color.black)

room = Entity(model='cube', scale=(10,5,10), color=color.gray, collider='box')
door = Entity(model='cube', scale=(2,3,0.1), color=color.gold, position=(0,0,-4.9))
player = Entity(model='cube', color=color.azure, scale=(1,2,1), position=(0,0,2))

camera.position = (0, 5, -15)
camera.look_at(room)

# UI for Game
riddle_text = Text("", y=0.4, scale=1.5, color=color.white, enabled=False)
timer_text = Text("", y=0.3, color=color.red, enabled=False)
message_text = Text("", y=-0.2, scale=1.5, color=color.green, enabled=False)
input_field = InputField(y=-0.35, scale_x=0.5, enabled=False)
level_text = Text("", x=-0.85, y=0.45, color=color.azure, enabled=False)
click_tip = Text("Press ENTER to submit your answer", y=-0.45, color=color.yellow, enabled=False)

# ------------- FUNCTIONS -------------

def show_menu():
    global game_started
    game_started = False

    # Hide game elements
    for e in [riddle_text, timer_text, message_text, input_field, level_text, click_tip]:
        e.enabled = False
    room.enabled = False
    door.enabled = False
    player.enabled = False

    # Show menu
    for e in [menu_bg, title, start_button, how_button, quit_button]:
        e.enabled = True


def start_game():
    global game_started
    game_started = True

    # Hide menu UI
    for e in [menu_bg, title, start_button, how_button, quit_button, how_text]:
        e.enabled = False

    # Enable 3D world
    room.enabled = True
    door.enabled = True
    player.enabled = True

    # Show game UI
    for e in [riddle_text, timer_text, message_text, input_field, level_text, click_tip]:
        e.enabled = True

    load_level(0)


def how_to_play():
    how_text.enabled = not how_text.enabled


def quit_game():
    application.quit()


def load_level(level):
    global current_level, time_left, riddle_answered
    current_level = level
    time_left = timer_duration
    riddle_answered = False
    message_text.text = ""
    input_field.text = ""

    question, _ = riddles[level]
    riddle_text.text = question
    level_text.text = f"Level {level + 1}"
    timer_text.text = f"Time Left: {time_left}"
    door.color = color.gold
    room.scale_z = 10


def next_level():
    global current_level
    current_level += 1
    if current_level < len(riddles):
        load_level(current_level)
    else:
        message_text.text = "🎉 YOU WON THE GAME 🎉"
        invoke(show_menu, delay=3)


def retry_level():
    load_level(current_level)


def update():
    global time_left, riddle_answered

    if not game_started:
        return

    if time_left > 0 and not riddle_answered:
        time_left -= time.dt
        timer_text.text = f"Time Left: {int(time_left)}"
        room.scale_z = 10 * (time_left / timer_duration)

        if time_left <= 0:
            message_text.text = "💀 You got crushed! Retry?"
            invoke(retry_level, delay=2)


def input(key):
    global riddle_answered
    if key == 'enter' and game_started and not riddle_answered:
        answer = input_field.text.strip().lower()
        correct = riddles[current_level][1]
        if answer == correct:
            riddle_answered = True
            message_text.text = "✅ Correct! Proceeding..."
            door.color = color.lime
            invoke(next_level, delay=2)
        else:
            message_text.text = "❌ Wrong answer!"


# ------------- BUTTON BINDS -------------
start_button.on_click = start_game
how_button.on_click = how_to_play
quit_button.on_click = quit_game

show_menu()
app.run()
