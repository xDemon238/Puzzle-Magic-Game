from random import randint
import threading
import pygame
import json


def remove_image(event, image_id, thumbnail_id, canvas, x, y, coord):
    from modules.progressbar import update_progress
    from modules.progress import data, reload_data
    from modules.create_main import width_menu

    if data['potion'] < 1:
        return
    coord = list(map(int, coord.split(',')))
    data['puzzle'][coord[0]][coord[1]] = False
    data['potion'] -= 1
    crystal = randint(1, 100)
    if data['crystal']:
        print(type(data['crystal']))
        data['crystal'] += crystal
    else:
        data['crystal'] = crystal

    width_menu[0].itemconfig(width_menu[1], text=data['potion'])
    width_menu[0].itemconfig(width_menu[2], text=f'{data['crystal']}💎')
    reload_data()

    path = r"source"

    with open(f'{path}/settings.json', 'r') as file:
        settings = json.load(file)
    if settings['sound']:
        sound_num = randint(1, 4)
        sound = f'source/sound/{sound_num}.mp3'
        threading.Thread(target=play_sound, args=(sound,), daemon=True).start()

    canvas.delete((thumbnail_id - image_id) + 1)
    canvas.delete(thumbnail_id)
    update_progress(1)

    show_text(canvas, f"+{crystal}💎", x, y, 3000)


def play_sound(sound_file):
    pygame.mixer.init()
    pygame.mixer.music.load(sound_file)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        continue
    pygame.mixer.music.stop()


def remove_text(canvas, text_id, duration):
    canvas.after(duration, lambda: canvas.delete(text_id))


def show_text(canvas, text, x, y, duration=3000):
    text_bd = canvas.create_text(x, y, text=text, font=('Arial', 26, 'bold'), fill='#000')
    text_id = canvas.create_text(x - 1, y - 1, text=text, font=('Arial', 24, 'bold'), fill='#ab00f2')

    def move_text():
        nonlocal y
        if y > 0:
            y -= 2
            canvas.coords(text_bd, x, y)
            canvas.coords(text_id, x - 1, y - 1)
            canvas.after(20, move_text)
        else:
            remove_text(canvas, text_id, 20)
            remove_text(canvas, text_bd, 20)

    move_text()
