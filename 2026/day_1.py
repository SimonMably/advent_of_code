"https://adventofcode.com/2026/day/1"

from collections import Counter

def get_ids() -> list[int]:
    with open("day_1_input.txt", "r", encoding="utf-8") as f:
        ids: list[int] = [int(line.strip()) for line in f]
        return ids

def get_most_common() -> list[int]:
    # Uses collection.Counter.most_common(3) to retrieve the 3 most common numbers from list
    most_common = [item for item, count in Counter(get_ids()).most_common(3)]
    return most_common

def get_least_common() -> list[int]:
    # Uses collection.Counter.most_common() and list slicing to retieve the 3 least commom numbers from list
    least_common = [item for item, count in Counter(get_ids()).most_common()[:-4:-1]]
    return least_common

def multiply_list_num(id_list: list[int]):

    result: int = 1
    for num in id_list:
        result *= num

    return result

if __name__ == "__main__":
    print(multiply_list_num(get_most_common()))  # Part 1 - Multiply the 3 most common numbers from input together - 826, 760, 626 = 392977760
    print(multiply_list_num(get_least_common()))  # Part 2 - Multiply the 3 most common numbers from input together -262, 453, 792 = 93999312
