from adventofcode import readFile
from SoftServeMainboard import SoftServeMainboard

def getPart01(input: list[str]) -> str:
    mainboard = SoftServeMainboard(len(input), len(input[0]))
    for row in range(len(input)):
        for col in range(len(input[row])):
            mainboard.set(row=row, col=col, c=input[row][col])
    
    filled = mainboard.fillInAllTraces()
    #while filled != filled.fillInTraces():
    #    filled2 = filled.fillInTraces()
    #    filled = filled2

    timeToPrint = filled.timeToPrint()
    #print(timeToPrint)
    return str(timeToPrint)

def getPart02(input: list[str]) -> str:
    return ""

def __main__():
    lines = readFile("e:\\code\\git-repos\\adventofcode2026\\input_day09.txt")
    print(f"Day 09 Part 01: {getPart01(lines)}")
    print(f"Day 09 Part 02: {getPart02(lines)}")

__main__()

