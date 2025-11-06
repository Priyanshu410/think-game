from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()
window.title = 'THINK - Puzzle Game'
window.borderless = False
window.fullscreen = False
Sky(color=color.black)

# --- PLAYER SETUP ---
player = FirstPersonController(speed=3, jump_height=1)
camera.fov = 90

# --- ROOM AND LIGHTING ---
room = Entity(model='cube', scale=(10, 5, 10), color=color.dark_gray, position=(0, 0, 0), collider='box')
door = Entity(model='cube', color=color.cyan, scale=(2, 3, 0.2), position=(0, -1, 4.9))
light = PointLight(position=(0, 3, -3), color=color.azure)
AmbientLight(color=color.rgb(30, 30, 50))

# --- LEVEL DATA ---
levels = [
    {"riddle": "What has to be broken before you can use it?", "answer": "egg"},
    {"riddle": "I’m tall when I’m young, and short when I’m old. What am I?", "answer": "candle"},
    {"riddle": "What month has 28 days?", "answer": "all"},
    {"riddle": "What is full of holes but still holds water?", "answer": "sponge"},
    {"riddle": "What question can you never answer yes to?", "answer": "are you asleep"},
    {"riddle": "What gets wetter the more it dries?", "answer": "towel"},
    {"riddle": "What can you catch but not throw?", "answer": "cold"},
    {"riddle": "What goes up but never comes down?", "answer": "age"},
    {"riddle": "The more you take, the more you leave behind. What am I?", "answer": "footsteps"},
    {"riddle": "What has many keys but can’t open a single lock?", "answer": "piano"}
]

current_level = 0
time_limit = 20
time_left = time_limit
game_running = True
answered = False
game_won = False
typing_mode = False

# --- UI ---
riddle_text = Text(y=.4, x=-.45, origin=(0, 0), scale=1, color=color.azure)
timer_text = Text(text=f"Time: {time_left}", y=.45, x=.4, scale=1.2, color=color.cyan)
message_text = Text(text="", y=-.35, origin=(0, 0), color=color.white)
input_field = InputField(y=-.45, default_value="", limit_content_to="abcdefghijklmnopqrstuvwxyz ", color=color.gray)
level_text = Text(text=f"Level: {current_level + 1}", y=.45, x=-.45, scale=1.2, color=color.orange)
click_tip = Text(text="Press T to type your answer", y=-.5, color=color.yellow, scale=.8)

# --- FUNCTIONS ---
def load_level(index):
    global current_level, time_left, game_running, answered, typing_mode
    if index >= len(levels):
        show_win_screen()
        return
    current_level = index
    riddle = levels[index]["riddle"]
    riddle_text.text = f"Level {index + 1}: {riddle}"
    level_text.text = f"Level: {index + 1}"
    time_left = time_limit
    game_running = True
    answered = False
    typing_mode = False
    message_text.text = ""
    input_field.text = ""
    room.z = 0
    door.z = 4.9
    door.color = color.cyan
    player.enabled = True
    mouse.locked = True
    click_tip.text = "Press T to type your answer"


def submit_answer():
    global answered, game_running, typing_mode
    ans = input_field.text.strip().lower()
    correct = levels[current_level]["answer"]

    if ans == correct:
        message_text.text = "✅ Correct! Press N for Next Level."
        message_text.color = color.green
        answered = True
        door.color = color.green
        typing_mode = False
        player.enabled = True
        mouse.locked = True
        click_tip.text = "Press N for next level"
    else:
        message_text.text = "❌ Wrong! Try again."
        message_text.color = color.red


def retry_level():
    load_level(current_level)


def next_level():
    load_level(current_level + 1)


def show_win_screen():
    global game_won
    game_won = True
    destroy(input_field)
    destroy(riddle_text)
    destroy(timer_text)
    destroy(level_text)
    destroy(click_tip)
    message_text.text = "🏆 You completed all 10 levels! You Win!"
    message_text.color = color.yellow
    message_text.scale = 2


def update():
    global time_left, game_running

    if game_won:
        return

    if not game_running:
        return

    if not answered:
        time_left -= time.dt
        timer_text.text = f"Time: {int(time_left)}"

        # Move room toward player
        room.z += time.dt * (10 / time_limit)
        door.z = room.z + 4.9

        if time_left <= 0:
            message_text.text = "💀 Time’s up! Press R to retry."
            message_text.color = color.red
            game_running = False


def input(key):
    global typing_mode

    # --- TOGGLE TYPING MODE ---
    if key == 't':  # Press T to type
        typing_mode = not typing_mode
        if typing_mode:
            player.enabled = False
            mouse.locked = False
            click_tip.text = "Typing mode ON (Press Enter to submit)"
        else:
            player.enabled = True
            mouse.locked = True
            click_tip.text = "Press T to type your answer"

    # --- SUBMIT ANSWER ---
    if key == 'enter' and typing_mode:
        submit_answer()

    # --- RETRY / NEXT LEVEL ---
    if key == 'r' and not game_running:
        retry_level()
    if key == 'n' and answered:
        next_level()


# --- START ---
load_level(0)
app.run()

