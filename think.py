from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import time

app = Ursina()

# ---------- GAME DATA ----------
levels = [
    {"riddle": "What has to be broken before you can use it?", "answer": "egg", "time": 20, "color": color.red},
    {"riddle": "I'm tall when I'm young, and I'm short when I'm old. What am I?", "answer": "candle", "time": 20, "color": color.violet},
    {"riddle": "The more you take, the more you leave behind. What am I?", "answer": "footsteps", "time": 18, "color": color.azure},
    {"riddle": "I have keys but no locks. I have space but no room. What am I?", "answer": "keyboard", "time": 18, "color": color.lime},
    {"riddle": "What can travel around the world while staying in a corner?", "answer": "stamp", "time": 16, "color": color.orange},
    {"riddle": "What has hands but can’t clap?", "answer": "clock", "time": 16, "color": color.cyan},
    {"riddle": "What gets wetter the more it dries?", "answer": "towel", "time": 14, "color": color.pink},
    {"riddle": "What has a heart that doesn’t beat?", "answer": "artichoke", "time": 14, "color": color.green},
    {"riddle": "I speak without a mouth and hear without ears. What am I?", "answer": "echo", "time": 12, "color": color.blue},
    {"riddle": "What can fill a room but takes up no space?", "answer": "light", "time": 12, "color": color.yellow},
]

# ---------- VARIABLES ----------
current_level = 0
remaining_time = levels[current_level]["time"]
game_running = True
answer_correct = False

# ---------- ROOM SETUP ----------
window.title = 'THINK - Puzzle Game'
window.fullscreen = False
camera.fov = 90
camera.position = (0, 1.5, -5)

# Room walls
room = Entity(model='cube', scale=(10, 5, 10), color=color.dark_gray, position=(0, 0, 0), collider='box')
door = Entity(model='cube', color=color.cyan, scale=(2, 3, 0.2), position=(0, -1, 4.9))

# ---------- UI ELEMENTS ----------
riddle_text = Text(text="", y=.4, x=-.45, origin=(0, 0), scale=1, color=color.azure)
timer_text = Text(text=f"Time: {remaining_time}", y=.45, x=.4, scale=1.2, color=color.cyan)
message_text = Text(text="", y=-.35, origin=(0, 0), color=color.white)
input_field = InputField(y=-.45, default_value="", limit_content_to="abcdefghijklmnopqrstuvwxyz", color=color.gray)

# ---------- CONTROL ----------
def load_level(i):
    global current_level, remaining_time, answer_correct, game_running

    current_level = i
    level = levels[current_level]
    remaining_time = level["time"]
    answer_correct = False
    game_running = True

    room.color = level["color"].tint(-.4)
    door.color = color.cyan
    riddle_text.text = f"Level {i+1}: {level['riddle']}"
    message_text.text = ""
    input_field.text = ""

def submit_answer():
    global answer_correct, game_running
    user_answer = input_field.text.strip().lower()
    correct_answer = levels[current_level]["answer"]

    if user_answer == correct_answer:
        message_text.text = "✅ Correct! Door opening..."
        message_text.color = color.green
        answer_correct = True
        invoke(next_level, delay=2)
    else:
        message_text.text = "❌ Wrong! Try again!"
        message_text.color = color.red

def next_level():
    global current_level
    current_level += 1
    if current_level < len(levels):
        load_level(current_level)
    else:
        message_text.text = "🎉 You completed all 10 levels!"
        message_text.color = color.yellow
        destroy(input_field)
        game_running = False

def retry_level():
    load_level(current_level)

def update():
    global remaining_time, game_running

    if not game_running:
        return

    if not answer_correct:
        remaining_time -= time.dt
        timer_text.text = f"Time: {int(remaining_time)}"

        # Move room slowly toward player
        room.z += time.dt * (10 / levels[current_level]["time"])
        door.z = room.z + 4.9

        if remaining_time <= 0:
            message_text.text = "💀 The room crushed you! Retry (R)"
            message_text.color = color.red
            game_running = False

def input(key):
    if key == 'enter':
        submit_answer()
    if key == 'r':
        retry_level()

# ---------- START ----------
load_level(0)
app.run()
