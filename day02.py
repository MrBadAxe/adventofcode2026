from adventofcode import readFile

pattern = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}

def getPart01(input: list[str]) -> str:
    position = 0
    robotProgram = input[0]
    for step in robotProgram:
        if position % 6 == pattern[step]:
            position += 6
        else:
            while position % 6 != pattern[step]:
                position += 1
    return str(position)

def getPart02(input: list[str]) -> str:
    return ""

def __main__():
    lines = readFile("e:\\code\\git-repos\\adventofcode2026\\input_day02_short1.txt")
    print(f"Day 02 Part 01: {getPart01(lines)}")
    print(f"Day 02 Part 02: {getPart02(lines)}")

__main__()

