"""https://adventofcode.com/2015/day/1"""

def get_instuctions() -> str:
    with open("input.txt", "r", encoding="utf-8") as f:
        instructions: str = f.read()
    return instructions.strip()

def determine_floor(instructions: str) -> int:
    floor_num: int = 0
    for instruction in instructions:
        if instruction == "(":
            floor_num += 1
        elif instruction == ")":
            floor_num -= 1
    return floor_num

def find_pos_basement(instructions: str) -> int:
    floor_num: int = 0
    for index, instruction in enumerate(instructions):
        if instruction == "(":
            floor_num += 1
        elif instruction == ")":
            floor_num -= 1

        if floor_num == -1:
            return index + 1

# Part 1: To what floor do the instructions take Santa?
print(determine_floor(get_instuctions()))  # 138

# Part 2: What is the position of the character that
#         causes Santa to first enter the basement?
print(find_pos_basement(get_instuctions()))  # 1771
