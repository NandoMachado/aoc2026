from read_input import read_file


def day_2(puzzle_input: str) -> int:
    pos = {color: i for i, color in enumerate("roygbv")}
    n = len(pos)
    current = 0
    total = 0

    for char in puzzle_input:
        target = pos[char]
        total += (target - current - 1) % n + 1
        current = target

    return total


if __name__ == "__main__":
    result = day_2(read_file(2)[0])
    print(result)
