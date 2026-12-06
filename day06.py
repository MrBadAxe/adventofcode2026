from adventofcode import readFile

def generateLightGrid(input: list[str]) -> dict[str, list[str]]:
    grid = {}
    for line in input:
        vertex, edgelist = line.split("-")
        if vertex not in grid:
            grid[vertex] = []
        edges = edgelist.split(",")
        for edge in edges:
            if edge not in grid:
                grid[edge] = []
            grid[vertex].append(edge)
            grid[edge].append(vertex)
    return grid

def removeOuterLayer(grid: dict[str, list[str]]) -> dict[str, list[str]]:
    markedVertices = []
    for vertex in grid.keys():
        if len(grid[vertex]) < 4:
            markedVertices.append(vertex)
    for vertex in markedVertices:
        del grid[vertex]

    for vertex in grid.keys():
        markedEdges = []
        for edge in grid[vertex]:
            if edge not in grid:
                markedEdges.append(edge)
        for edge in markedEdges:
            grid[vertex].remove(edge)
    
    return grid

def getPart01(input: list[str]) -> str:
    grid = generateLightGrid(input)
    while(len(grid) > 1):
        grid = removeOuterLayer(grid)
    return str(list(grid.keys())[0])

def getPart02(input: list[str]) -> str:
    return ""

def __main__():
    lines = readFile("e:\\code\\git-repos\\adventofcode2026\\input_day06.txt")
    print(f"Day 06 Part 01: {getPart01(lines)}")
    print(f"Day 06 Part 02: {getPart02(lines)}")

__main__()

