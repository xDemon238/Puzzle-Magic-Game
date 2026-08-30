from random import randint

from PIL import Image
import itertools


# (7 - край, 0 - вырез, 1 - выступ)
def create_puzzle_pattern(paint=0, fog_mode=0):
    sides = ['7', '0', '1']
    patterns = [''.join(piece) for piece in itertools.product(sides, repeat=4)]
    path = 'source/puzzle_pattern/'

    up_7 = Image.open(fr"{path}\7---.png").convert("RGBA")
    right_7 = Image.open(fr"{path}\-7--.png").convert("RGBA")
    down_7 = Image.open(fr"{path}\--7-.png").convert("RGBA")
    left_7 = Image.open(fr"{path}\---7.png").convert("RGBA")

    up_1 = Image.open(fr"{path}\1---.png").convert("RGBA")
    right_1 = Image.open(fr"{path}\-1--.png").convert("RGBA")
    down_1 = Image.open(fr"{path}\--1-.png").convert("RGBA")
    left_1 = Image.open(fr"{path}\---1.png").convert("RGBA")

    fog = Image.open(fr"{path}\fog.png").convert("RGBA")

    def colorize_image(image, color):
        image = image.convert("RGBA")
        data = image.getdata()

        new_data = []
        for item in data:
            if color == 'random':
                color = (randint(1, 255), randint(1, 255), randint(1, 255), 255)
            if item[3] != 0:
                new_data.append(color)
            else:
                new_data.append(item)

        image.putdata(new_data)
        return image

    for i in patterns:
        puzzle = Image.open(fr"{path}/main.png")
        up, right, down, left = map(int, str(i))

        if (up == 7 and down == 7) or (right == 7 and left == 7):
            continue

        if up == 1:
            puzzle = Image.alpha_composite(puzzle, up_7)
            puzzle = Image.alpha_composite(puzzle, up_1)
        elif up == 7:
            puzzle = Image.alpha_composite(puzzle, up_7)

        if right == 1:
            puzzle = Image.alpha_composite(puzzle, right_7)
            puzzle = Image.alpha_composite(puzzle, right_1)
        elif right == 7:
            puzzle = Image.alpha_composite(puzzle, right_7)

        if down == 1:
            puzzle = Image.alpha_composite(puzzle, down_7)
            puzzle = Image.alpha_composite(puzzle, down_1)
        elif down == 7:
            puzzle = Image.alpha_composite(puzzle, down_7)

        if left == 1:
            puzzle = Image.alpha_composite(puzzle, left_7)
            puzzle = Image.alpha_composite(puzzle, left_1)
        elif left == 7:
            puzzle = Image.alpha_composite(puzzle, left_7)

        if paint == 'random':
            puzzle = colorize_image(puzzle, paint)
        elif paint:
            puzzle = colorize_image(puzzle, paint)

        print(fog_mode)
        if fog_mode:
            fog_image = fog.resize(puzzle.size)

            result_image = Image.new("RGBA", puzzle.size)

            for x in range(puzzle.width):
                for y in range(puzzle.height):
                    main_pixel = puzzle.getpixel((x, y))
                    fog_pixel = fog_image.getpixel((x, y))

                    if main_pixel[3] == 0:  # Проверяем альфа-канал
                        result_image.putpixel((x, y), main_pixel)
                    else:
                        result_image.putpixel((x, y), fog_pixel)
            puzzle = Image.alpha_composite(puzzle, result_image)

        puzzle = puzzle.resize((500, 500))
        p = f'source/pattern'
        puzzle.save(f"{p}/{i}.png")
