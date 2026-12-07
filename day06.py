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
            if edge not in grid[vertex]:
                grid[vertex].append(edge)
            if vertex not in grid[edge]:
                grid[edge].append(vertex)
    return grid

def removeOuterLayer(grid: dict[str, list[str]]) -> dict[str, list[str]]:
    subgrid = grid.copy()
    markedVertices = []
    for vertex in subgrid.keys():
        if len(subgrid[vertex]) < 4:
            markedVertices.append(vertex)
    for vertex in markedVertices:
        del subgrid[vertex]

    for vertex in subgrid.keys():
        markedEdges = []
        for edge in subgrid[vertex]:
            if edge not in subgrid:
                markedEdges.append(edge)
        for edge in markedEdges:
            subgrid[vertex].remove(edge)
    
    return subgrid

def listOuterLayer(grid: dict[str, list[str]]) -> list[str]:
    markedVertices = []
    for vertex in grid.keys():
        if len(grid[vertex]) < 4:
            markedVertices.append(vertex)
    
    corners = []
    for vertex in markedVertices:
        if len(grid[vertex]) == 2:
            corners.append(vertex)
    
    outerLayer = []
    outerLayer.append(corners[0])
    markedVertices.remove(corners[0])

    while len(markedVertices) > 0:
        for vertex in markedVertices:
            if outerLayer[-1] in grid[vertex]:
                outerLayer.append(vertex)
                break
        markedVertices.remove(outerLayer[-1])

    return outerLayer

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

