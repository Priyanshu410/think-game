from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()
window.title = 'THINK - 60 Level Puzzle Game'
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

# --- 60 UNIQUE RIDDLES ---
riddles = [
    ("What has to be broken before you can use it?", "egg"),
    ("I’m tall when I’m young, and short when I’m old. What am I?", "candle"),
    ("What month has 28 days?", "all"),
    ("What is full of holes but still holds water?", "sponge"),
    ("What question can you never answer yes to?", "are you asleep"),
    ("What gets wetter the more it dries?", "towel"),
    ("What can you catch but not throw?", "cold"),
    ("What goes up but never comes down?", "age"),
    ("The more you take, the more you leave behind. What am I?", "footsteps"),
    ("What has many keys but can’t open a single lock?", "piano"),
    ("What can travel around the world while staying in a corner?", "stamp"),
    ("What kind of band never plays music?", "rubber band"),
    ("What has hands but can’t clap?", "clock"),
    ("What runs but never walks?", "river"),
    ("What has eyes but cannot see?", "needle"),
    ("What has a head and a tail but no body?", "coin"),
    ("What building has the most stories?", "library"),
    ("What gets sharper the more you use it?", "brain"),
    ("What can fill a room but takes up no space?", "light"),
    ("What kind of coat is always wet when you put it on?", "paint"),
    ("What word is spelled wrong in every dictionary?", "wrong"),
    ("What has a neck but no head?", "bottle"),
    ("What begins with T, ends with T, and has T in it?", "teapot"),
    ("What comes once in a minute, twice in a moment, but never in a thousand years?", "m"),
    ("What can’t talk but will reply when spoken to?", "echo"),
    ("What goes up and down but doesn’t move?", "stairs"),
    ("What has one eye but cannot see?", "needle"),
    ("What comes down but never goes up?", "rain"),
    ("What belongs to you but others use it more?", "name"),
    ("What has words but never speaks?", "book"),
    ("What can run but never walks?", "water"),
    ("What gets broken without being held?", "promise"),
    ("What kind of tree can you carry in your hand?", "palm"),
    ("What begins with an E but only has one letter?", "envelope"),
    ("What has four fingers and a thumb but isn’t alive?", "glove"),
    ("What can’t be used until it’s broken?", "egg"),
    ("What is always in front of you but can’t be seen?", "future"),
    ("What has a bed but never sleeps?", "river"),
    ("What gets bigger the more you take away?", "hole"),
    ("What goes through cities and fields but never moves?", "road"),
    ("What has no beginning, end, or middle?", "circle"),
    ("What has teeth but cannot bite?", "comb"),
    ("What can be cracked, made, told, and played?", "joke"),
    ("What goes up but never stays up?", "smoke"),
    ("What gets whiter the dirtier it gets?", "chalkboard"),
    ("What comes once in a year, twice in a week, but never in a day?", "e"),
    ("What kind of room has no doors or windows?", "mushroom"),
    ("What is easy to lift but hard to throw?", "feather"),
    ("What is so fragile that saying its name breaks it?", "silence"),
    ("What can you hold without touching it?", "conversation"),
    ("What has roots that nobody sees and is taller than trees?", "mountain"),
    ("What is always coming but never arrives?", "tomorrow"),
    ("What can’t be burned in a fire or drowned in water?", "ice"),
    ("What can one catch that is not thrown?", "cold"),
    ("What’s black when clean and white when dirty?", "chalkboard"),
    ("What has ears but cannot hear?", "corn"),
    ("What kind of ship has two mates but no captain?", "relationship"),
    ("What goes up with two legs and comes down with three?", "human"),
    ("What kind of cup doesn’t hold water?", "cupcake"),
    ("What flies without wings?", "time"),
    ("What invention lets you look right through a wall?", "window"),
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
    if index >= len(riddles):
        show_win_screen()
        return
    current_level = index
    riddle, _ = riddles[index]
    riddle_text.text = f"Level {index + 1}: {riddle}"
    level_text.text = f"Level: {index + 1}"
    time_left = time_limit
    game_running = True
    answered = False
    typing_mode = False
    message_text.text = ""
    input_field.text = ""
    room.color = color.random_color()
    door.color = color.cyan
    room.z = 0
    door.z = 4.9
    player.enabled = True
    mouse.locked = True
    click_tip.text = "Press T to type your answer"


def submit_answer():
    global answered, game_running, typing_mode
    ans = input_field.text.strip().lower()
    correct = riddles[current_level][1]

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
    message_text.text = "🏆 You completed all 60 levels! You’re a THINK Master!"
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

        room.z += time.dt * (10 / time_limit)
        door.z = room.z + 4.9

        if time_left <= 0:
            message_text.text = "💀 Time’s up! Press R to retry."
            message_text.color = color.red
            game_running = False


def input(key):
    global typing_mode

    if key == 't':
        typing_mode = not typing_mode
        if typing_mode:
            player.enabled = False
            mouse.locked = False
            click_tip.text = "Typing mode ON (Press Enter to submit)"
        else:
            player.enabled = True
            mouse.locked = True
            click_tip.text = "Press T to type your answer"

    if key == 'enter' and typing_mode:
        submit_answer()

    if key == 'r' and not game_running:
        retry_level()
    if key == 'n' and answered:
        next_level()


# --- START GAME ---
load_level(0)
app.run()
