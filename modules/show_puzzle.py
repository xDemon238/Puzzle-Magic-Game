from PIL import Image, ImageTk
from functools import partial
from tkinter import NW


def generate_positions(png_width, png_cent, row, column, x_shift, y_shift):
    for row_num in range(row):
        for col_num in range(column):
            x_position = png_width * col_num - png_cent * (2 * col_num + 1) + x_shift
            y_position = png_width * row_num - png_cent * (2 * row_num + 1) + y_shift
            yield (x_position, y_position)


def show_puzzle(canvas, png_width, png_height, row, column, puzzle, x_shift, y_shift):
    from modules.remove_puzzle import remove_image
    image_paths = []
    coord_list = []

    photo_list = []
    mini_list = []

    png_cent = (png_width // 10) * 2 + (png_width / 200)
    positions = list(generate_positions(png_width, png_cent, row, column, x_shift, y_shift))
    for row in puzzle:
        for i in row:
            if not i:
                image_paths.append(False)
                coord_list.append(False)
                continue

            path = fr"source/pattern\{i}.png"
            image_paths.append(path)
            coord_list.append(f"{puzzle.index(row)},{row.index(i)}")

    for i, image_path in enumerate(image_paths):
        if not image_path:
            continue
        img = Image.open(image_path)
        if i % 2 == 1:
            img = img.resize((png_width + 4, png_height + 4), Image.Resampling.LANCZOS)
        else:
            img = img.resize((png_width, png_height), Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(img)
        photo_list.append(photo)

        if i % 2 == 1:
            image_id = canvas.create_image(positions[i][0] - 2, positions[i][1] - 2, image=photo, anchor=NW)
        else:
            image_id = canvas.create_image(positions[i][0], positions[i][1], image=photo, anchor=NW)

    thumbnail_img_path = 'source/puzzle_pattern/empty.png'

    thumbnail_img = Image.open(thumbnail_img_path).resize((png_width // 2, png_height // 2), Image.Resampling.LANCZOS)
    for i, image_path in enumerate(image_paths):
        if not image_path:
            continue
        thumbnail_photo = ImageTk.PhotoImage(thumbnail_img)
        mini_list.append(thumbnail_photo)

        thumbnail_id = canvas.create_image(positions[i][0] + png_width // 4, positions[i][1] + png_height // 4,
                                           image=thumbnail_photo, anchor=NW)
        canvas.tag_bind(thumbnail_id, '<Button-1>',
                        partial(remove_image, image_id=image_id, thumbnail_id=thumbnail_id, canvas=canvas,
                                x=positions[i][0] + png_width // 2, y=positions[i][1] + png_height // 2,
                                coord=coord_list[i]))
    return photo_list, mini_list, positions
