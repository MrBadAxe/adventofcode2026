def readFile(filename: str) -> list[str]:
    lines = []
    with open(filename) as f:
        for line in f:
            lines.append(line.strip())
    return lines

def getPart01(input: list[str]) -> str:
    return ""

def getPart02(input: list[str]) -> str:
    return ""

def __main__():
    lines = readFile("e:\\code\\git-repos\\adventofcode2026\\input_day02_short1.txt")
    print(f"Day 02 Part 01: {getPart01(lines)}")
    print(f"Day 02 Part 02: {getPart02(lines)}")

__main__()

