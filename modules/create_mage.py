import json
import os
import sys
from random import randint
from tkinter import Button, NW, Canvas, Text
from PIL import Image, ImageTk

from modules.create_root import create_child_window
from modules.working_with_files import open_image, read_txt
from modules.progress import data, reload_data, path

mage_dict = {}
photo = []


def create_mage_button(root, canvas, width, height, width_menu):
    global mage_dict
    path = r"source\image"

    some_image = Image.open(fr"{path}\mage.png")

    percentage = ((710 - height) / 710) * 100
    scale_factor = (100 - percentage) / 100
    new_size = (int(some_image.size[0] * scale_factor), int(some_image.size[1] * scale_factor))
    y = int(140 * scale_factor)

    some_image = some_image.resize(new_size, Image.LANCZOS)
    some_image = ImageTk.PhotoImage(some_image)

    mage_button = Button(root, bg='#000', bd=0, activebackground='#000', highlightthickness=0,
                         image=some_image, command=lambda: create_mage_window(root, width_menu))
    mage_button.image = some_image
    canvas.create_window(350 - 115, y, anchor=NW, window=mage_button)
    mage_dict['mage_button'] = mage_button
    return mage_dict


def generate_phrases():
    path = r"source\txt"

    hello_text = read_txt(f"{path}/hello.txt").split('\n')
    thanks_text = read_txt(f"{path}/thanks.txt")
    bye_text = read_txt(f"{path}/bye.txt").split('\n')
    return (hello_text[randint(0, len(hello_text) - 1)], thanks_text, bye_text[randint(0, len(bye_text) - 1)])


def write_history(text):
    global path
    from datetime import datetime
    current_datetime = datetime.now()
    date = current_datetime.strftime('%H_%M-%d_%m_%Y')

    if os.path.exists(f"{path}/history.json"):
        with open(f'{path}/history.json', 'r', encoding='utf-8') as file:
            history = json.load(file)
        history[date] = text
    else:
        history = {date: text}
    with open(f'{path}/history.json', 'w', encoding='utf-8') as file:
        json.dump(history, file, indent=4, ensure_ascii=True)


def send_message(user_text, mage_text, phrases, mage_button, width_menu):
    user_history = user_text.get('1.0', 'end-1c').strip()
    if not user_history or len(user_history) < 10:
        return

    potion = user_history.split('\t')[0].replace('[', '').replace(']', '') if '\t' in user_history else '1'
    if potion.isdigit():
        potion = int(potion)
        data['potion'] += potion
    else:
        data['potion'] += 1
    width_menu[0].itemconfig(width_menu[1], text=data['potion'])
    mage_button['state'] = 'disabled'
    user_text['state'] = 'disabled'
    mage_text['state'] = 'normal'
    mage_text.delete('1.0', 'end')
    mage_text['font'] = ('Book Antiqua', 14, 'bold')
    mage_text.insert(1.0, f'\t- {phrases[1]}\n\t- {phrases[2]}')
    mage_text['state'] = 'disabled'
    reload_data()
    write_history(user_history)


def create_mage_window(root, width_menu):
    global mage_dict
    global photo
    child, canvas = create_child_window(root, 770, 470, '#d9ab6f', 'Мудрец')
    path = r"source\image"
    frame_image = open_image(rf"{path}\frame.png", (276, 276))
    mage_image = open_image(rf"{path}\mage_on_floor.png", (255, 255))

    canvas.create_image(0, 0, anchor=NW, image=mage_image)
    canvas.create_image(-10, -10, anchor=NW, image=frame_image)
    footer_canvas = Canvas(child, bg='#171717', highlightthickness=0)
    mage_text = Text(child, bg='#d9ab6f', fg='#000', font=('Book Antiqua', 14, 'bold'), wrap='word')
    user_text = Text(child, bg='#121212', fg='#fff', font=('Book Antiqua', 14, 'bold'), wrap='word',
                     insertbackground='#fff')
    send_button = Button(child, bg='#121212', fg='#fff', text='↵',
                         activebackground='#121212', font=('Book Antiqua', 28, 'bold'),
                         command=lambda: send_message(user_text, mage_text, phrases, send_button, width_menu))

    phrases = generate_phrases()
    mage_text.insert(1.0, f'\t- {phrases[0]}')
    user_text.insert(1.0, f'[1]\t- ')
    mage_text['state'] = 'disabled'

    canvas.create_window(615, 271, width=127, height=163, anchor=NW, window=send_button)
    canvas.create_window(28, 271, width=559, height=163, anchor=NW, window=user_text)
    canvas.create_window(270, 10, width=485, height=235, anchor=NW, window=mage_text)
    canvas.create_window(0, 255, width=770, height=250, anchor=NW, window=footer_canvas)
    photo = [frame_image, mage_image]
