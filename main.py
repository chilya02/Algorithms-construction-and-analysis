DEV = True


def smallest_divisor(n: int) -> int:
    if (n % 2 == 0):
        return 2;
    i = 3; 
    while(i * i <= n):
        if (n % i == 0):
            return i;
        i += 2;

    return n;

def squaring(n : int) -> list[tuple[int, int, int]]:
    sd = smallest_divisor(n)
    res = []
    if sd == 2:
        if DEV:
            print("Примитивный случай, длина стороны квадратна чётная")
        res.append((1, 1, n//2))
        res.append((1, n//2 + 1, n//2))
        res.append((n//2 + 1, 1, n//2))
        res.append((n//2 + 1, n//2 + 1, n//2))
        return res
    
    if DEV:
        print(f"Сторона квардрата нечётная. Наименьший делитель: {sd}")

    res.append((1, 1, (n + 1) // 2))
    res.append((1, (n + 1) // 2 + 1, (n - 1) // 2))
    res.append(((n + 1) // 2 + 1, 1, (n - 1) // 2))
    return res

def print_res(d: list[tuple[int, int, int]]) -> None:
    print(len(d))
    for square in d:
        print(" ".join(map(str, square)))

def main() -> None:
    n = 15
    # int(input())
    res = squaring(n)
    print_res(res)

if __name__ == "__main__":
    main()

