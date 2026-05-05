import time 


DEV = False
TIME = False


def get_smallest_divisor(n: int) -> int:
    if (n % 2 == 0):
        return 2
    i = 3
    while(i * i <= n):
        if (n % i == 0):
            return i
        i += 2
    return n


def get_mask(size: int, column: int):
    return ((1 << size) - 1) << column


def replace_square(
        board: list[int], 
        row: int, 
        column: int, 
        size: int) -> None:
    mask = get_mask(size, column)

    for i in range(row, row + size):
        board[i] ^= mask

    if DEV:
        print("Изменение board:")
        for r in board:
            print(' '.join(f"{bin(r)[:1:-1]:0{len(board)}}"))


def get_first_empty(board: list[int]) -> tuple[int, int] | None:
    for row_index, row in enumerate(board):
        if (row < (1 << len(board)) - 1):
            mask = 1
            for col_index in range(len(board)):
                if not (mask << col_index) & row:
                    return (row_index, col_index)
    return None

def get_max_square(board: list[int], row: int, column: int):
    size = 1
    max_possible = min(len(board) - row, len(board) - column)
    
    while size <= max_possible:
        mask = get_mask(size, column)
        can_place = True
        
        for i in range(row, row + size):
            if mask & board[i]:
                can_place = False
                break
        
        if can_place:
            size += 1
        else:
            break
    
    result = size - 1
    
    if DEV:
        print(f"В позиции ({row}, {column}) максимальный квадрат {result}")
        for r in board:
            print(' '.join(f"{bin(r)[:1:-1]:0{len(board)}}"))
        print()
    
    return result

def get_best_board_squaring(size: int):
    
    board = [0] * size

    replace_square(board, 0, 0, 1)
    first_empty = get_first_empty(board)

    if first_empty is None:
        return []
    
    max_square_size = get_max_square(board, *first_empty)

    stack = [(*first_empty, max_square_size)]
    replace_square(board, *first_empty, max_square_size)

    min_count = len(board) ** 2
    best_res: list[tuple[int, int, int]] = []

    while stack:

        first_empty = get_first_empty(board)
        cur_count = len(stack)
        
        if first_empty is None and cur_count < min_count:
                min_count = cur_count
                best_res = stack[:]

        elif cur_count >= min_count:
            params = stack.pop()
            replace_square(board, *params)
            while stack:
                params = stack.pop()
                replace_square(board, *params)
                row, column, size = params
                if size > 1:
                    new_params = row, column, size - 1
                    stack.append(new_params)
                    replace_square(board, *new_params)
                    break

        elif first_empty:
            max_square_size = get_max_square(board, *first_empty)
            stack.append((*first_empty, max_square_size))
            replace_square(board, *first_empty, max_square_size)
        
        else:
            row, column, size = stack.pop()
            while stack and size > 1:
                row, column, size = stack.pop()
                replace_square(board, row, column, size)

            stack.append((row, column, size - 1))
            replace_square(board, row, column, size)

    return best_res


def get_squaring(n : int) -> list[tuple[int, int, int]]:
    sd = get_smallest_divisor(n)
    res = []

    if sd == 2:
        if DEV:
            print("Примитивный случай, длина стороны квадратна чётная")
        res.append((1, 1, n // 2))
        res.append((1, n // 2 + 1, n // 2))
        res.append((n // 2 + 1, 1, n // 2))
        res.append((n // 2 + 1, n // 2 + 1, n // 2))
        return res
    
    scale = n // sd

    if DEV:
        print(f"Сторона квардрата нечётная. Наименьший делитель: {sd}. " + 
              f"Масштаб: {scale}")

    res.append((1, 1, (sd + 1) // 2))
    res.append((1, (sd + 1) // 2 + 1, (sd - 1) // 2))
    res.append(((sd + 1) // 2 + 1, 1, (sd - 1) // 2))

    board_squaring = get_best_board_squaring((sd + 1) // 2)

    offset = (sd - 1) // 2 + 1
    offset_squares = lambda x: ((x[0]) + offset, x[1] + offset, x[2])

    res.extend(map(offset_squares, board_squaring))
    upsacle_square = lambda x:((x[0]-1)*scale + 1, (x[1]-1)*scale+1, x[2]*scale)

    return list(map(upsacle_square, res))


def print_res(res: list[tuple[int, int, int]]) -> None:
    if DEV:
        print("\nРезльтат:")
    print(len(res))
    for square in res:
        print(" ".join(map(str, square)))


def main():
    start = time.time()
    n = 37**2 #int(input())
    res = get_squaring(n)
    print_res(res)

    if TIME:
        print(f"Время работы: {time.time() - start}")

if __name__ == "__main__":
    main()
