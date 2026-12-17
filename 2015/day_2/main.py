"""https://adventofcode.com/2015/day/2"""

def get_dimensions() -> list[list[int]]:
    with open("input.txt", "r", encoding="utf-8") as f:
        contents: str = f.read().strip()

    # Converts input contents into a list and splits dimensions into their own element.
    dimensions: list[str] = contents.split("\n")

    # Splits each dimenstion into it's own list, gets rid of the "x" and coverts each string representation into an integer
    # dimensions = [[int(x) for x in dimension.split("x")] for dimension in dimensions]

    # Same as above, but as a traditional for loop
    new_dimensions: list = []

    for dimension in dimensions:
        split_dimension: list = dimension.split("x")
        integer_dimension: list[int] = [int(x) for x in split_dimension]
        new_dimensions.append(integer_dimension)

    return new_dimensions

def calculate_paper_needed(dimensions: list[list[int]]) -> list[int]:
    paper_amounts: list[int] = []

    for dimension in dimensions:
        length: int = dimension[0]
        width: int = dimension[1]
        height: int = dimension[2]

        # Calculating total area of each present
        area: int = 2 * (length * width) + 2 * (width * height) + 2 * (height * length)

        # Calculating area of smallest side of present
        sorted_dimensions: list = sorted(dimension)
        smallest_side: int = sorted_dimensions[0] * sorted_dimensions[1]

        total_area: int = area + smallest_side
        paper_amounts.append(total_area)

    return paper_amounts

def calculate_total_paper_amount(calculated_amounts: list[int]) -> int:
    total: int = 0

    for amount in calculated_amounts:
        total += amount

    return total

def calculate_ribbon_lengths(dimensions) -> list[int]:
    ribbon_lengths: list[int] = []
    for dimension in dimensions:
        length: int = dimension[0]
        width: int = dimension[1]
        height: int = dimension[2]

        sorted_dimension: list = sorted(dimension)
        smallest_perimeter: int = sorted_dimension[0] + sorted_dimension[0] + sorted_dimension[1] + sorted_dimension[1]
        bow_length: int = length * width * height

        total_ribbon_length:int = smallest_perimeter + bow_length
        ribbon_lengths.append(total_ribbon_length)

    return ribbon_lengths

if __name__ == "__main__":
    # Part 1
    # calculate_paper_needed(get_dimensions())
    print(calculate_total_paper_amount(calculate_paper_needed(get_dimensions())))

    # Part 2
    print(sum(calculate_ribbon_lengths(get_dimensions())))
