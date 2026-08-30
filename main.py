import shutil
import sys
import os

from modules.select_save import create_save_window

create_save_window()

from modules.create_puzzle_pattern import create_puzzle_pattern
from modules.progressbar import update_progress
from modules.create_main import create_main
from modules.progress import data

path = f'source/pattern'
if not os.path.exists(path):
    os.makedirs(path)
    create_puzzle_pattern()  # (250, 150, 255, 255)

png_width = int(round((data['width'] // data['column']) * 1.70, -1))
png_height = png_width
width = data['width'] + 350
height = data['height'] + 50
x_shift, y_shift = 15, 20

try:
    root, width_menu_canvas, image_list, dict_list, label_list = create_main(width, height,
                                                                             x_shift, y_shift,
                                                                             png_width, png_height)
except FileNotFoundError as ex:
    path = f'source/pattern'
    if os.path.exists(path):
        shutil.rmtree(path)
    desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')
    with open(f'{desktop_path}/crashreport.txt', 'w', encoding='utf-8') as file:
        file.write(f'{str(ex)}\n\n ПЕРЕЗАЙДИ В ПРОГРАММУ')
    sys.exit()

except Exception as ex:
    desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')
    with open(f'{desktop_path}/crashreport.txt', 'w', encoding='utf-8') as file:
        file.write(str(ex))
    sys.exit()

percent_num = 0
flat_list = [item for sublist in data['puzzle'] for item in sublist]
for i in flat_list:
    percent_num += 1 if not i else 0
update_progress(percent_num)
root.mainloop()
