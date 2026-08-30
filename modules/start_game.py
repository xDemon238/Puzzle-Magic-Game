import json
import os
from tkinter import Scale, HORIZONTAL, Label, NW, Button, Entry

from modules.create_root import create_child_window


def start_game(root, callback=None):
    def on_scale(val):
        val = int(val)
        info_label.config(text=f"Сетка {val} x {val}\n\t\t\t\t{val}\n\t\t{val * val}\n{val}")

    def confirm():
        special_symbols = [' ', '.', ',', '!', '?', ':', ';', '-', '"', "'", '(', ')', '[', ']', '{', '}', '/',
                           '\\''|', '#', '@', '&', '%', '*', '^', '~', '`', '+', '=', '<', '>', '$', '\t', '\n']
        val = int(scale.get())
        save_name = name_entry.get().strip().title()
        for i in special_symbols:
            save_name = save_name.replace(i, '_')
        if save_name == '':
            if 'Название занято!' in name_label['text']:
                name_label['text'] = 'Введите название'
            name_label.config(fg='red', text=f"{name_label['text']}!")
            return
        if len(save_name) > 20:
            save_name = save_name[:20]
        path = f'source/data/'
        folders = [f for f in os.listdir(path) if os.path.isdir(os.path.join(path, f))]
        if save_name in folders:
            if 'Введите название' in name_label['text']:
                name_label['text'] = 'Название занято'
            name_label.config(fg='red', text=f"{name_label['text']}!")
            return
        os.makedirs(f"{path}/{save_name}", exist_ok=True)

        if os.path.isfile(f'{path}/saves.json'):
            with open(f"{path}/saves.json", 'r', encoding='utf-8') as file:
                save = json.load(file)
            save[save_name] = {'name': save_name, 'path': f"{path}/{save_name}", 'column': val, 'row': val}
        else:
            save = {save_name: {'name': save_name, 'path': f"{path}/{save_name}", 'column': val, 'row': val}}
        with open(f"{path}/saves.json", 'w', encoding='utf-8') as file:
            json.dump(save, file, indent=4, ensure_ascii=False)
        child.destroy()

        if callback:
            callback([f for f in os.listdir(path) if os.path.isdir(os.path.join(path, f))])

    w = 380
    child, canvas = create_child_window(root, w, 340, '#171717', '')
    name_label = Label(child, text="Введите название", font=('Arial', 15), bg='#171717', fg='#fff')
    name_entry = Entry(child, bg='#171717', fg='#fff', justify='center', font=('Arial', 15))

    select_size_label = Label(child, text="Выберите размер сетки", font=('Arial', 15), bg='#171717', fg='#fff')
    scale = Scale(child, from_=2, to=44, font=('Arial', 15), orient=HORIZONTAL,
                  bg='#000', fg='#fff', activebackground='#000', bd=0, command=on_scale)
    info_label = Label(child, text="", font=('Arial', 15), bg='#171717', fg='#fff', anchor='w', justify='left')
    confirm_button = Button(child, text='подтвердить', fg='#fff', bg='#171717',
                            activebackground='#000', activeforeground='#fff',
                            font=('Arial', 14), command=confirm)
    scale.set(5)
    canvas.create_window(0, 3, width=w, height=25, anchor=NW, window=name_label)
    canvas.create_window(0, 29, width=w, height=45, anchor=NW, window=name_entry)
    canvas.create_window(0, 90, width=w, height=25, anchor=NW, window=select_size_label)
    canvas.create_window(0, 123, width=w, height=50, anchor=NW, window=scale)
    canvas.create_window(0, 196, width=w, height=100, anchor=NW, window=info_label)
    canvas.create_window(0, 308, width=w, height=32, anchor=NW, window=confirm_button)
