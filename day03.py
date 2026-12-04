from adventofcode import readFile
from ForestMap import ForestMap

def mapForest(input: list[str]) -> ForestMap:
    grid = ForestMap(len(input), len(input[0]), ".")
    for row in range(len(input)):
        line = input[row]
        for col in range(len(line)):
            grid.set(row=row,col=col,c=line[col])
    return grid

def getPart01(input: list[str]) -> str:
    forest = mapForest(input)
    squares = forest.findSquares()
    return str(len(squares))

def getPart02(input: list[str]) -> str:
    forest = mapForest(input)
    squares = forest.findSquaresSkewed()
    return str(len(squares))

def __main__():
    lines = readFile("e:\\code\\git-repos\\adventofcode2026\\input_day03.txt")
    print(f"Day 03 Part 01: {getPart01(lines)}")
    print(f"Day 03 Part 02: {getPart02(lines)}")

__main__()

