# Advent of Code Day 1
from pathlib import Path
import numpy as np

def read_tolist(input_data):
    data = []

    with open(input_data, 'r') as IN_DATA:
        for line in IN_DATA.readlines():
            data.append(line.strip())

    return data

def part_one(in_data):
    ID_files = {}
    for number in in_data:
        if number in ID_files:
            ID_files[number] += 1
        elif number not in ID_files:
            ID_files[number] = 1

    sorted_ids = sorted(ID_files.items(), key=lambda item: item[1])

    top3 = sorted_ids[-3:]
    bottom3 = sorted_ids[:3]

    top3_ids = []
    for num in top3:
        top3_ids.append(int(num[0]))

    bottom3_ids = []
    for num in bottom3:
        bottom3_ids.append(int(num[0]))

    answer = np.prod(bottom3_ids)

    return answer


def main():
    test_path = Path(REAL)
    test_data = read_tolist(test_path)
    p1 = part_one(test_data)
    print(p1)

if __name__ == "__main__":
    TEST = "Test_input.txt"
    REAL = r"C:\Users\aucnh\Documents\Code\Advent_of_code\Day 1\part1.txt"
    main()