from tkinter import ttk, Label

progressbar_dict = {'value': 0}


def update_progress(value):
    global progressbar_dict
    percentage = (value / progressbar_dict['max_value']) * 100
    progressbar_dict['value'] += percentage
    progressbar_dict['progressbar']['value'] = progressbar_dict['value']
    progressbar_dict['progressbar_label']['text'] = f'{int(progressbar_dict['value'])}%'


def create_progressbar(root, positions, x_shift, width, png_width, column):
    global progressbar_dict
    style = ttk.Style()
    style.theme_use('default')
    style.configure("TProgressbar", thickness=20, background='#fff', troughcolor='#000')

    progressbar = ttk.Progressbar(root, orient='horizontal', style="TProgressbar",
                                  length=width - 350 - 77, mode='determinate')
    progressbar_label = Label(root, text="0%", anchor="center", bg="#000", fg="#fff", font=("Arial", 12, "bold"))
    progressbar_label.place(x=x_shift, y=round(positions[-1][1] + png_width / 1.3) + 3, width=53)
    progressbar.place(x=x_shift + 53, y=round(positions[-1][1] + png_width / 1.3) + 3)
    progressbar_dict['max_value'] = column ** 2
    progressbar_dict['progressbar'] = progressbar
    progressbar_dict['progressbar_label'] = progressbar_label
    return progressbar_dict
