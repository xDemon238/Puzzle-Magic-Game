width_menu = None


def create_main(width, height, x_shift, y_shift, png_width, png_height):
    global width_menu

    from PIL import Image, ImageTk
    from tkinter import Canvas, NW

    from modules.create_mage import create_mage_button
    from modules.create_root import create_root
    from modules.create_settings import create_settings_button
    from modules.show_puzzle import show_puzzle
    from modules.working_with_files import open_image
    from modules.progressbar import create_progressbar
    from modules.progress import data

    root, canvas = create_root(width, height, "#000", '')
    print(data)
    main_bg = ImageTk.PhotoImage(data['main_bg'])
    canvas.create_image(x_shift, y_shift, image=main_bg, anchor=NW)
    photo_list, mini_list, positions = show_puzzle(canvas, png_width, png_height, data['row'], data['column'],
                                                   data['puzzle'], x_shift, y_shift)

    width_menu_canvas = Canvas(root, bg='#000', highlightthickness=0)
    canvas.create_window(round(positions[-1][0] + png_width / 1.3), 0, width=400, height=height,
                         anchor=NW, window=width_menu_canvas)

    height_menu_canvas = Canvas(root, bg='#000', highlightthickness=0)
    canvas.create_window(0, round(positions[-1][1] + png_width / 1.3), width=width - 340, height=100,
                         anchor=NW, window=height_menu_canvas)

    path = f'source/image'
    bg_image = open_image(rf"{path}\bg.png", (350, height))
    potion_image = Image.open(rf"{path}\potion.png")
    potion_image = potion_image.resize((140, 140))
    percentage = ((710 - height) / 710) * 100
    scale_factor = (100 - percentage) / 100
    new_size = (int(potion_image.size[0] * scale_factor), int(potion_image.size[1] * scale_factor))
    potion_image = potion_image.resize(new_size, Image.LANCZOS)
    potion_image = ImageTk.PhotoImage(potion_image)
    potion_y = int(310 * scale_factor)
    lpotion_y = int((320 * scale_factor) + new_size[1] / 2)
    percentage = ((710 - 350) / 710) * 100
    scale_factor = (100 - percentage) / 100
    lpotion_x = int((237 * scale_factor) + new_size[0] / 2)

    crystal_image = Image.open(rf"{path}\empty.png")
    crystal_image = crystal_image.resize((140, 140))
    percentage = ((710 - height) / 710) * 100
    scale_factor = (100 - percentage) / 100
    new_size = (int(crystal_image.size[0] * scale_factor), int(crystal_image.size[1] * scale_factor))
    crystal_image = crystal_image.resize(new_size, Image.LANCZOS)
    crystal_image = ImageTk.PhotoImage(crystal_image)

    crystal_y = int(470 * scale_factor)
    lcrystal_y = int((465 * scale_factor) + new_size[1] / 2)
    percentage = ((710 - 350) / 710) * 100
    scale_factor = (100 - percentage) / 100
    lcrystal_x = int((250 * scale_factor) + new_size[0] / 2)

    width_menu_canvas.create_image(115, potion_y, anchor=NW, image=potion_image)
    width_menu_canvas.create_image(150, crystal_y, anchor=NW, image=crystal_image)
    potion_label = width_menu_canvas.create_text(lpotion_x, lpotion_y, text=data['potion'], fill='#fff',
                                                 font=('Book Antiqua', 25, 'bold'))
    crystal_text = f'{data['crystal']}💎' if data['crystal'] else ''
    crystal_label = width_menu_canvas.create_text(lcrystal_x, lcrystal_y, text=crystal_text, fill='#c300ff',
                                                  font=('Book Antiqua', 25, 'bold'))
    width_menu_canvas.create_image(0, 0, anchor=NW, image=bg_image)

    progressbar_dict = create_progressbar(root, positions, x_shift, width, png_width, data['column'])
    mage_dict = create_mage_button(root, width_menu_canvas, width, height,
                                   [width_menu_canvas, potion_label, crystal_label])
    settings_dict = create_settings_button(root, width_menu_canvas, width, height)
    image_list = [main_bg, bg_image, potion_image, photo_list, mini_list]
    dict_list = [progressbar_dict, mage_dict, settings_dict]
    label_list = [potion_label, crystal_label]
    width_menu = [width_menu_canvas, potion_label, crystal_label]
    return root, width_menu_canvas, image_list, dict_list, label_list
