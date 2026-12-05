from adventofcode import readFile
import math

def splitByLength(line: str, length: int) -> list[str]:
    splitStrings = []
    if length == 0:
        return splitStrings
    if length > len(line):
        splitStrings.append(line)
        return splitStrings
    numSplitStrings = math.ceil(float(len(line)) / float(length))
    for i in range(numSplitStrings):
        splitStrings.append(line[i*length:(i+1)*length])
    return splitStrings

def attemptMerge(s1: str, s2: str) -> str:
    if len(s1) != len(s2):
        return None
    s3 = ""
    for i in range(len(s1)):
        if s1[i] == "?":
            if s2[i] == "?":
                s3 += "?"
            else:
                s3 += s2[i]
        else:
            if s2[i] == "?":
                s3 += s1[i]
            else:
                if s1[i] == s2[i]:
                    s3 += s1[i]
                else:
                    return None
    return s3

def calculateInstructionsRequired(line: str) -> int:
    required = 1
    while required < len(line):
        canMerge = True
        merge = "?" * required
        splits = splitByLength(line, required)
        for i in splits:
            while len(i) < len(merge):
                i += "?"
            if attemptMerge(merge, i) is not None:
                merge = attemptMerge(merge, i)
            else:
                canMerge = False
        if canMerge:
            return required
        required += 1
    return len(line)

def getPart01(input: list[str]) -> str:
    total = 0
    for line in input:
        required = calculateInstructionsRequired(line)
        total += required
    return str(total)

def getPart02(input: list[str]) -> str:
    bigLine = ""
    for line in input:
        bigLine += line
    required = calculateInstructionsRequired(bigLine)
    return str(required)

def __main__():
    lines = readFile("e:\\code\\git-repos\\adventofcode2026\\input_day04.txt")
    print(f"Day 04 Part 01: {getPart01(lines)}")
    print(f"Day 04 Part 02: {getPart02(lines)}")

__main__()

