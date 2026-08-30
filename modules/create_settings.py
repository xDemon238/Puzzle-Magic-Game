from tkinter import Button, NW, Checkbutton, IntVar, Entry, Label
from PIL import Image, ImageTk
import shutil
import json
import os

from modules.create_root import create_child_window, create_root
from modules.progress import path

settings_dict = {}


def create_settings_button(root, canvas, width, height):
    global settings_dict
    path = f'source/image'
    some_image = Image.open(rf"{path}\settings.png")

    percentage = ((710 - height) / 710) * 100
    scale_factor = (100 - percentage) / 100
    new_size = (int(some_image.size[0] * scale_factor), int(some_image.size[1] * scale_factor))
    y = int(150 * scale_factor)

    some_image = some_image.resize(new_size, Image.LANCZOS)
    some_image = ImageTk.PhotoImage(some_image)

    settings_button = Button(root, bg='#000', bd=0, activebackground='#000', highlightthickness=0,
                             image=some_image, command=lambda: create_settings_window(root))
    settings_button.image = some_image
    canvas.create_window(50, y, anchor=NW, window=settings_button)
    settings_dict['settings_button'] = settings_button
    return settings_dict


def create_music_toggle(child, canvas):
    def switch_music_toggle(var):
        toggle = True if var.get() else False
        print(toggle)
        path = r"source"

        with open(f'{path}/settings.json', 'r') as file:
            settings = json.load(file)
        settings['sound'] = toggle
        with open(f'{path}/settings.json', 'w') as file:
            json.dump(settings, file, indent=4, ensure_ascii=False)

    path = r"source"
    with open(f'{path}/settings.json', 'r') as file:
        settings = json.load(file)
    print(settings)
    on_off = 1 if settings['sound'] else 0
    var = IntVar(value=on_off)
    music_toggle = Checkbutton(child, text="Звуки", variable=var, font=('Book Antiqua', 14, 'bold', 'underline'),
                               bg='#171717', fg='#fff', selectcolor='#000', activebackground='#171717',
                               activeforeground='#fff'
                               , command=lambda: switch_music_toggle(var))
    canvas.create_window(7, 49, width=406, height=35, anchor=NW, window=music_toggle)
    return music_toggle


def create_import_button(root, canvas):
    global path

    def import_data():
        if os.path.exists(f'{path}/data.json'):
            with open(f'{path}/data.json', 'r') as file:
                data = json.load(file)
        else:
            data = {'crystal': ''}

        if os.path.exists(f'{path}/history.json'):
            with open(f'{path}/history.json', 'r') as file:
                history = json.load(file)
        else:
            history = {}

        new_data = {
            'crystal': data['crystal'],
            'puzzle': data['puzzle'],
            'history': history,
        }
        desktop_path = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
        element = path.split('/')[-1]

        with open(f"{desktop_path}/{element}_data", 'w', encoding='utf-8') as file:
            json.dump(new_data, file, indent=4, ensure_ascii=False)

    import_button = Button(root, text='Экспортировать данные', fg='#fff', bg='#171717',
                           activebackground='#000', activeforeground='#fff',
                           font=('Book Antiqua', 14, 'bold'), command=import_data)
    canvas.create_window(7, 170, width=406, height=35, anchor=NW, window=import_button)
    return import_button


def create_new_puzzle_button(root, canvas):
    def new_puzzle():
        from modules.create_puzzle_pattern import create_puzzle_pattern

        def create_puzzle(var, entry_list):
            mode = True if var.get() == 1 else False
            fog = True if fog_var.get() == 1 else False
            path = f'source/pattern'

            if os.path.exists(path):
                shutil.rmtree(path)
                os.makedirs(path)

            if mode:
                create_puzzle_pattern('random', fog)
            else:
                colors = []
                for i in entry_list:
                    if int(i.get()) > 255:
                        colors.append(255)
                    elif int(i.get()) < 1:
                        colors.append(1)
                    else:
                        colors.append(int(i.get()))
                if '' in colors:
                    colors = (64, 64, 64, 255)
                create_puzzle_pattern(tuple(colors), fog)

        def validate_input(char):
            return char.isdigit()

        def random_switch(var, entry_list):
            current_value = var.get()
            mode = 'disabled' if current_value == 1 else 'normal'

            for entry in entry_list:
                entry.config(state=mode)

        child, canvas = create_child_window(root, 359, 152, '#171717', '')
        vcmd = child.register(validate_input)

        red_entry = Entry(child, bg='#8B0000', fg='#fff', font=('Book Antiqua', 14, 'bold'), validate='key',
                          validatecommand=(vcmd, '%S'), justify='center', disabledbackground='#300000',
                          disabledforeground='#555')
        green_entry = Entry(child, bg='#0E9000', fg='#fff', font=('Book Antiqua', 14, 'bold'), validate='key',
                            validatecommand=(vcmd, '%S'), justify='center', disabledbackground='#052E00',
                            disabledforeground='#555')
        blue_entry = Entry(child, bg='#000793', fg='#fff', font=('Book Antiqua', 14, 'bold'), validate='key',
                           validatecommand=(vcmd, '%S'), justify='center', disabledbackground='#000231',
                           disabledforeground='#555')
        alpha_entry = Entry(child, bg='#000', fg='#fff', font=('Book Antiqua', 14, 'bold'), validate='key',
                            validatecommand=(vcmd, '%S'), justify='center', disabledbackground='#000',
                            disabledforeground='#555')
        alpha_entry.insert(0, '255')
        entry_list = [red_entry, green_entry, blue_entry, alpha_entry]

        var = IntVar()
        random_toggle = Checkbutton(child, text="рандом", variable=var, font=('Book Antiqua', 14, 'bold'),
                                    bg='#171717', fg='#fff', selectcolor='#000', activebackground='#171717',
                                    activeforeground='#fff', command=lambda: random_switch(var, entry_list))
        fog_var = IntVar()
        fog_toggle = Checkbutton(child, text="туман", variable=fog_var, font=('Book Antiqua', 14, 'bold'),
                                 bg='#171717', fg='#fff', selectcolor='#000', activebackground='#171717',
                                 activeforeground='#fff')
        create_button = Button(child, text='сгенерировать', fg='#fff', bg='#171717',
                               activebackground='#000', activeforeground='#fff',
                               font=('Book Antiqua', 11, 'bold'), command=lambda: create_puzzle(var, entry_list))

        canvas.create_window(5, 8, width=84, height=39, anchor=NW, window=red_entry)
        canvas.create_window(94, 8, width=84, height=39, anchor=NW, window=green_entry)
        canvas.create_window(182, 8, width=84, height=39, anchor=NW, window=blue_entry)
        canvas.create_window(271, 8, width=84, height=39, anchor=NW, window=alpha_entry)
        canvas.create_window(0, 47, width=359, height=30, anchor=NW, window=random_toggle)
        canvas.create_window(0, 78, width=359, height=30, anchor=NW, window=fog_toggle)
        canvas.create_window(95, 110, width=171, height=34, anchor=NW, window=create_button)

    new_puzzle_button = Button(root, text='🧩', fg='#fff', bg='#171717',
                               activebackground='#000', activeforeground='#fff',
                               font=('Book Antiqua', 14, 'bold'), command=new_puzzle)
    canvas.create_window(7, 360, width=190, height=35, anchor=NW, window=new_puzzle_button)
    return new_puzzle_button


def create_delete_button(root, canvas, original_root):
    def delete():
        def confirm_delete():
            global path
            original_root.destroy()

            if os.path.exists(path):
                shutil.rmtree(path)
            if os.path.isfile(f'source/data/saves.json'):
                with open(f"source/data/saves.json", 'r', encoding='utf-8') as file:
                    save = json.load(file)
                element = path.split('/')[-1]
                del save[element]
                with open(f"source/data/saves.json", 'w', encoding='utf-8') as file:
                    json.dump(save, file, indent=4, ensure_ascii=True)
            if os.path.exists('source/data/saves.json'):
                os.remove('source/data/saves.json')
            delete_root.destroy()

        delete_root, canvas = create_root(270, 150, '#000', '')
        text = 'Весь прогресс, изображение и \nтекущий паззл будет удалён\nпродолжить?'
        delete_label = Label(delete_root, text=text, font=('Book Antiqua', 13, 'bold'), fg='#e90000', bg='#000')
        delete_button = Button(delete_root, text=' - сбросить - ', fg='#fff', bg='#e90000',
                               activebackground='#000', activeforeground='#fff',
                               font=('Book Antiqua', 14, 'bold'), command=confirm_delete)
        canvas.create_window(0, 0, width=270, height=100, anchor=NW, window=delete_label)
        canvas.create_window(0, 118, width=270, height=32, anchor=NW, window=delete_button)

    delete_button = Button(root, text='❌', fg='#fff', bg='#171717',
                           activebackground='#000', activeforeground='#fff',
                           font=('Book Antiqua', 14, 'bold'), command=delete)
    canvas.create_window(203, 360, width=190, height=35, anchor=NW, window=delete_button)
    return delete_button


def create_settings_window(root):
    child, canvas = create_child_window(root, 400, 400, '#171717', 'Настройки')
    music_toggle = create_music_toggle(child, canvas)
    import_button = create_import_button(child, canvas)
    new_puzzle_button = create_new_puzzle_button(child, canvas)
    delete_button = create_delete_button(child, canvas, root)
