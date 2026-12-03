from collections import OrderedDict

def readFile(filename: str) -> list[str]:
    lines = []
    with open(filename) as f:
        for line in f:
            lines.append(line.strip())
    return lines

def getPart01(input: list[str]) -> str:
    counts = {}
    for i in input:
        if i not in counts:
            counts[i] = 0
        counts[i]+=1
    count_sorted = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    print(count_sorted)
    product = 1
    for i in range(3):
        product *= int(count_sorted[i][0])
    return str(product)

def getPart02(input: list[str]) -> str:
    counts = {}
    for i in input:
        if i not in counts:
            counts[i] = 0
        counts[i]+=1
    count_sorted = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    print(count_sorted)
    product = 1
    for i in range(3):
        product *= int(count_sorted[len(count_sorted)-(i+1)][0])
    return str(product)

def __main__():
    lines = readFile("e:\\code\\git-repos\\adventofcode2026\\input_day01.txt")
    print(f"Day 01 Part 01: {getPart01(lines)}")
    print(f"Day 01 Part 02: {getPart02(lines)}")

__main__()

