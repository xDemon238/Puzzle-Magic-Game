from random import randint
from PIL import Image
import base64
import json
import os
import io

from modules.generate_order import generate_puzzle
from modules.cut_image import cut_image


def save_data(main_bg, width, height, column, puzzle):
    global data, path

    buffered = io.BytesIO()
    main_bg.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")

    data = {
        'width': width,
        'height': height,
        'column': column,
        'row': column,
        'puzzle': puzzle,
        'potion': 1,
        'crystal': '',
        'main_bg': img_str,
    }

    with open(f'{path}/data.json', 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
    data['main_bg'] = decode_image(data['main_bg'])
    return data


def load_data():
    global data, path
    with open(f'{path}/data.json', 'r', encoding='utf-8') as file:
        data = json.load(file)

    cypher = ['X', 'V', 'E', 'G', 'A', 'S', 'Q', 'F', 'I', 'B']
    crystal = str(data['crystal'])
    cypher_crystal = ''
    for i in crystal:
        cypher_crystal += str(cypher.index(i))
    if cypher_crystal != '':
        data['crystal'] = int(cypher_crystal)

    data['main_bg'] = decode_image(data['main_bg'])
    return data


def reload_data():
    global data, path

    buffered = io.BytesIO()
    data['main_bg'].save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
    data['main_bg'] = img_str

    cypher = ['X', 'V', 'E', 'G', 'A', 'S', 'Q', 'F', 'I', 'B']
    crystal = str(data['crystal'])
    cypher_crystal = ''
    for i in crystal:
        cypher_crystal += cypher[int(i)]
    data['crystal'] = cypher_crystal

    with open(f'{path}/data.json', 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
    data['main_bg'] = decode_image(data['main_bg'])

    cypher = ['X', 'V', 'E', 'G', 'A', 'S', 'Q', 'F', 'I', 'B']
    crystal = str(data['crystal'])
    cypher_crystal = ''
    for i in crystal:
        cypher_crystal += str(cypher.index(i))
    data['crystal'] = int(cypher_crystal)


def pick_image():
    path = f'image'

    image_list = ''
    if os.path.exists(path):
        image_list = os.listdir(path)

    if not image_list:
        path = f'source/image'
        image_num = 'main.png'
    else:
        image_num = image_list[randint(0, len(image_list) - 1)]
    main_bg = Image.open(f'{path}/{image_num}')
    return main_bg


def get_image_size(main_bg, max_limit, min_limit):
    width, height = main_bg.size
    if width > max_limit or height > max_limit:
        width = height = max_limit
        main_bg = cut_image(main_bg, width, height)
        main_bg = main_bg.resize(main_bg.size)
    elif width < min_limit or height < min_limit:
        width = height = min_limit
        main_bg = main_bg.resize((min_limit, min_limit))
    width = round(width, -2)
    height = round(height, -2)
    return main_bg, width, height


def decode_image(img_str):
    img_data = base64.b64decode(img_str)
    return Image.open(io.BytesIO(img_data))


path = f'source/data'
with open(f'{path}/save.json', 'r', encoding='utf-8') as file:
    save = json.load(file)
file_path = f'{save['path']}/data.json'
path = save['path']

if os.path.isfile(file_path):
    data = load_data()
else:
    column = save['column']
    row = save['row']
    max_limit, min_limit = 710, 500
    main_bg = pick_image()
    main_bg, width, height = get_image_size(main_bg, max_limit, min_limit)
    puzzle = generate_puzzle(row, column)
    data = save_data(main_bg, width, height, column, puzzle)
