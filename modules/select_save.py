import json
import os
from tkinter import Button


def create_save_window():
    button_list = []
    from modules.create_root import create_root
    def select_save(i):
        if os.path.isfile(f'{path}/saves.json'):
            with open(f"{path}/saves.json", 'r', encoding='utf-8') as file:
                save = json.load(file)
        else:
            raise FileNotFoundError
        print(i)
        with open(f'{path}/save.json', 'w', encoding='utf-8') as file:
            json.dump(save[i], file, indent=4, ensure_ascii=False)
        root.destroy()

    def create_new_save():
        def on_game_started(new_folders):
            nonlocal confirm_button
            for i in button_list:
                i.destroy()
            confirm_button.destroy()
            print(new_folders)
            for i in new_folders:
                i_button = Button(root, text=i, fg='#fff', bg='#171717',
                                  activebackground='#000', activeforeground='#fff',
                                  font=('Arial', 14), command=lambda folder=i: select_save(folder))
                i_button.pack(pady=5)
                button_list.append(i_button)

            confirm_button = Button(root, text='создать', fg='#fff', bg='#171717',
                                    activebackground='#000', activeforeground='#fff',
                                    font=('Arial', 14), command=create_new_save)
            confirm_button.pack(pady=5)

        from modules.start_game import start_game
        start_game(root, on_game_started)

    root, canvas = create_root(320, 1, '#171717', '')
    x, y = map(int, root.geometry().split('+')[1:])
    root.geometry(f'+{x}+{int(y - (y / 3))}')

    path = f'source/data/'
    folders = [f for f in os.listdir(path) if os.path.isdir(os.path.join(path, f))]
    for i in folders:
        i_button = Button(root, text=i, fg='#fff', bg='#171717',
                          activebackground='#000', activeforeground='#fff',
                          font=('Arial', 14), command=lambda folder=i: select_save(folder))
        i_button.pack(pady=5)
        button_list.append(i_button)
    confirm_button = Button(root, text='создать', fg='#fff', bg='#000',
                            activebackground='#000', activeforeground='#fff',
                            font=('Arial', 14), command=create_new_save)
    confirm_button.pack(pady=15)
    root.mainloop()
