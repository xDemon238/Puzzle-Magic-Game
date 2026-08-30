from PIL import Image, ImageTk


def open_image(path, resize: tuple = None):
    image = Image.open(path)
    if resize:
        image = ImageTk.PhotoImage(image.resize((resize[0], resize[1]), Image.LANCZOS))
    else:
        image = ImageTk.PhotoImage(image)
    return image


def read_txt(path):
    with open(path, 'r', encoding='utf-8') as file:
        text = file.read().strip()
    return text
