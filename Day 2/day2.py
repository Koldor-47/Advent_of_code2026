# Day 2 Advent of code Part one
from pathlib import Path

def read_program(program_file):
    program_instructions = []
    with open(program_file, 'r') as Program:
        for letter in Program.read():
            program_instructions.append(letter)

    return program_instructions

def part_one(instructions, pattern):
    robot_sum = 0
    Robot_count = 0
    instruction = instructions.pop(0)
    temp_num = 0
    pattern_len = len(pattern)
    pattern_count = 0
    while True:
        if instruction == pattern[pattern_count] and len(instructions) < 1:
            robot_sum += Robot_count
            break
        elif instruction == pattern[pattern_count]:
            if Robot_count == 0:
                robot_sum += 6
            robot_sum += Robot_count
            instruction = instructions.pop(0)
            Robot_count = 0
        
        Robot_count += 1
        


        if pattern_count < pattern_len - 1:
            pattern_count += 1
        else:
            pattern_count = 0

    return robot_sum

def part_2(pattern):
    letter_order = ["r", "v", "b", "g", "y", "o"]
    rank = {ch: i for i, ch in enumerate(letter_order)}

    sorted_instructions = sorted(pattern, key=rank.get)

    return sorted_instructions

def main():
    TEST_FILE = Path(r"C:\Users\aucnh\Documents\Code\Advent_of_code\Day 2\test_program.txt")
    REAL_FILE = Path(r"C:\Users\aucnh\Documents\Code\Advent_of_code\Day 2\instructions.txt")
    the_pattern = "roygbv"

    program_instructions = read_program(REAL_FILE)

    p2_instruction = part_2(program_instructions)
    num = part_one(p2_instruction, the_pattern)
    print(num)


if __name__ == "__main__":
    main()