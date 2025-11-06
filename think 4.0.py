from ursina import *
from random import shuffle

app = Ursina()

window.title = "THINK - Puzzle Game"
window.borderless = False
window.fullscreen = False
window.color = color.black

# ---------------- GLOBAL VARIABLES ----------------
current_level = 0
timer_duration = 20
time_left = timer_duration
riddle_answered = False
game_started = False

# ---------------- RIDDLE DATA (60 total) ----------------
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
    ("Where does today come before yesterday?", "dictionary"),
    ("What can travel around the world while staying in a corner?", "stamp"),
    ("What runs but never walks?", "water"),
    ("What can fill a room but takes up no space?", "light"),
    ("What has one eye but can’t see?", "needle"),
    ("What kind of band never plays music?", "rubber band"),
    ("What has words but never speaks?", "book"),
    ("What gets bigger the more you take away?", "hole"),
    ("I shave every day, but my beard stays the same. Who am I?", "barber"),
    ("You can’t see me, but I’m always ahead. What am I?", "future"),
    ("The more you take, the more you leave behind. What am I?", "footsteps"),
    ("I’m found in the sea and on land, but I don’t swim or walk. What am I?", "sand"),
    ("What comes down but never goes up?", "rain"),
    ("What has 13 hearts but no other organs?", "deck of cards"),
    ("What is easy to lift but hard to throw?", "feather"),
    ("I have branches, but no fruit or leaves. What am I?", "bank"),
    ("What has one head, one foot, and four legs?", "bed"),
    ("What can you hold without touching it?", "conversation"),
    ("What begins with an E but only has one letter?", "envelope"),
    ("I am always hungry and must be fed. What am I?", "fire"),
    ("The more you take out of me, the bigger I get. What am I?", "hole"),
    ("I’m not alive, but I can die. What am I?", "battery"),
    ("What has 4 fingers and a thumb but is not alive?", "glove"),
    ("If two’s company and three’s a crowd, what are four and five?", "nine"),
    ("What begins with T, ends with T, and has T in it?", "teapot"),
    ("What invention lets you look right through a wall?", "window"),
    ("I’m always in front of you but can’t be seen. What am I?", "future"),
    ("What has many teeth but can’t bite?", "comb"),
    ("What has a neck but no head?", "bottle"),
    ("The more of this there is, the less you see. What is it?", "darkness"),
    ("What gets sharper the more you use it?", "brain"),
    ("What flies without wings?", "time"),
    ("What kind of room has no doors or windows?", "mushroom"),
    ("What has four wheels and flies?", "garbage truck"),
    ("What comes once in a minute, twice in a moment, but never in a thousand years?", "m"),
    ("If you drop me, I’m sure to crack, but give me a smile and I’ll smile back. What am I?", "mirror"),
    ("What kind of coat is always wet when you put it on?", "paint"),
    ("What has cities, but no houses; forests, but no trees; and water, but no fish?", "map"),
    ("What can’t talk but will reply when spoken to?", "echo"),
    ("What can run but can’t walk?", "water"),
    ("What kind of tree can you carry in your hand?", "palm"),
    ("What belongs to you but is used more by others?", "name"),
    ("I have hands but can’t clap. What am I?", "clock"),
    ("If you’re running in a race and you pass the person in second place, what place are you in?", "second"),
    ("What is black when clean and white when dirty?", "chalkboard"),
    ("What comes once in a lifetime, twice in a moment, but never in one hundred years?", "m"),
    ("What has ears but cannot hear?", "corn"),
    ("What can’t be put in a saucepan?", "lid"),
    ("The more you take, the more you leave behind. What are they?", "footsteps"),
    ("What has one head, one foot, and four legs?", "bed"),
    ("What goes through cities and fields but never moves?", "road")
]
shuffle(riddles)  # Random order every time

# ---------------- MENU UI ----------------
menu_bg = Entity(model='quad', scale=(16,9), color=color.black)
title = Text("THINK", scale=4, origin=(0,0), y=0.3, color=color.azure)

start_button = Button(text="START GAME", color=color.green, scale=(0.3,0.1), y=0.05)
how_button = Button(text="HOW TO PLAY", color=color.orange, scale=(0.3,0.1), y=-0.1)
quit_button = Button(text="QUIT", color=color.red, scale=(0.3,0.1), y=-0.25)

how_text = Text(
    "You have 20 seconds to solve the riddle.\n"
    "Type your answer and press ENTER.\n"
    "If you fail, the walls will crush you!",
    origin=(0,0),
    y=-0.6,
    enabled=False,
    color=color.azure
)

# ---------------- GAME ENTITIES ----------------
Sky(color=color.black)
room = Entity(model='cube', scale=(10,5,10), color=color.gray, collider='box', enabled=False)
door = Entity(model='cube', scale=(2,3,0.1), color=color.gold, position=(0,0,-4.9), enabled=False)
player = Entity(model='cube', color=color.azure, scale=(1,2,1), position=(0,0,2), enabled=False)

camera.position = (0, 5, -15)
camera.look_at(room)

# ---------------- UI ELEMENTS ----------------
riddle_text = Text("", y=0, x=0, origin=(0,0), scale=1.5, color=color.white, enabled=False)  # Centered
timer_text = Text("", y=0.4, color=color.red, enabled=False)
message_text = Text("", y=-0.3, scale=1.5, color=color.green, enabled=False)
input_field = InputField(y=-0.45, scale_x=0.5, enabled=False)
level_text = Text("", x=-0.85, y=0.45, color=color.azure, enabled=False)
click_tip = Text("Press ENTER to submit your answer", y=-0.55, color=color.yellow, enabled=False)

# ---------------- FUNCTIONS ----------------

def show_menu():
    global game_started
    game_started = False
    for e in [riddle_text, timer_text, message_text, input_field, level_text, click_tip, room, door, player]:
        e.enabled = False
    for e in [menu_bg, title, start_button, how_button, quit_button]:
        e.enabled = True

def start_game():
    global game_started
    game_started = True
    for e in [menu_bg, title, start_button, how_button, quit_button, how_text]:
        e.enabled = False
    for e in [riddle_text, timer_text, message_text, input_field, level_text, click_tip, room, door, player]:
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
    level_text.text = f"Level {level + 1}/60"
    timer_text.text = f"Time Left: {time_left}"
    door.color = color.gold
    room.scale_z = 10

def next_level():
    global current_level
    current_level += 1
    if current_level < len(riddles):
        load_level(current_level)
    else:
        message_text.text = "🎉 YOU COMPLETED ALL 60 LEVELS! 🎉"
        invoke(show_menu, delay=4)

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
            message_text.text = "💀 You got crushed! Retry..."
            invoke(retry_level, delay=2)

def input(key):
    global riddle_answered
    if key == 'enter' and game_started and not riddle_answered:
        answer = input_field.text.strip().lower()
        correct = riddles[current_level][1]
        if answer == correct:
            riddle_answered = True
            message_text.text = "✅ Correct! Next level..."
            door.color = color.lime
            invoke(next_level, delay=2)
        else:
            message_text.text = "❌ Wrong answer!"

# ---------------- BUTTON BINDINGS ----------------
start_button.on_click = start_game
how_button.on_click = how_to_play
quit_button.on_click = quit_game

show_menu()
app.run()
