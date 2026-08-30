import random


def generate_piece(top, right, bottom, left):
    return f"{top}{right}{bottom}{left}"


def generate_puzzle(rows, cols):
    puzzle = [[None for _ in range(cols)] for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):
            if i == 0:
                top = '0'
            else:
                top = '1' if puzzle[i - 1][j][2] == '0' else '0'

            if j == 0:
                left = '0'
            else:
                left = '1' if puzzle[i][j - 1][1] == '0' else '0'

            right = random.choice(['0', '1'])
            bottom = random.choice(['0', '1'])

            puzzle[i][j] = generate_piece(top, right, bottom, left)

    for i in range(len(puzzle[0])):
        puzzle[0][i] = '7' + f'{puzzle[0][i][1:]}'
    for i in range(len(puzzle[-1])):
        puzzle[-1][i] = f'{puzzle[-1][i][:2]}' + '7' + f'{puzzle[-1][i][-1]}'

    for row in range(len(puzzle)):
        puzzle[row][0] = f'{puzzle[row][0][:3]}' + '7'
        puzzle[row][-1] = f'{puzzle[row][-1][:1]}' + '7' + f'{puzzle[row][-1][2:]}'

    return puzzle
