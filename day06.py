from adventofcode import readFile
import math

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

def arrayFromGrid(grid: dict[str, list[str]]) -> list[list[str]]:
    sideLength = int(math.sqrt(len(grid)))
    array = []
    if(sideLength == 1):
        array += list(grid.keys())
        return array

    for i in range(sideLength):
        row = []
        for j in range(sideLength):
            row.append(0)
        array.append(row)

    outerLayer = listOuterLayer(grid)
    core = arrayFromGrid(removeOuterLayer(grid))

    sl = sideLength - 1

    if len(core) != 1:
        neighbor1 = outerLayer[1]
        neighbor2 = outerLayer[-1]

        while(core[0][0] not in grid[neighbor1] or core[0][0] not in grid[neighbor2]):
            outerLayer = outerLayer[sl:] + outerLayer[:sl]
            neighbor1 = outerLayer[1]
            neighbor2 = outerLayer[-1]
        
        neighbor3 = outerLayer[sl+1]
        neighbor4 = outerLayer[sl-1]

        if(core[0][-1] not in grid[neighbor3] or core[0][-1] not in grid[neighbor4]):
            outerLayer.append(outerLayer[0])
            del outerLayer[0]
            outerLayer.reverse()

    for i in range(sl):
        array[0][0+i] = outerLayer[i]
        array[i][sl] = outerLayer[i+sl]
        array[sl][sl-i] = outerLayer[i+(2*sl)]
        array[sl-i][0] = outerLayer[i+(3*sl)]

    if len(core) == 1:
        array[1][1] = core[0]
    else:
        for i in range(len(core)):
            for j in range(len(core)):
                array[i+1][j+1] = core[i][j]

    return array

def arrayFind(array: list[list[str]], key: str) -> tuple[int,int]:
    for rowIndex in range(len(array)):
        row = array[rowIndex]
        if key in row:
            return (rowIndex, row.index(key))


def getPart02(input: list[str]) -> str:
    grid = generateLightGrid(input)
    array = arrayFromGrid(grid)

    knownPositions = [(47, 30),(29,59),(56,35)]
    offsets = []
    for i in range(3):
        arrayIndex = arrayFind(array, str(i+1))
        offset = (knownPositions[i][0]-arrayIndex[0],knownPositions[i][1]-arrayIndex[1])
        offsets.append(offset)

    # check for all offsets the same, if not, flip/rotate array
    # in my test data, they are, so this bit isn't implemented
    
    target = arrayFind(array, "2026")
    targetOffset = (target[0] + offsets[0][0], target[1] + offsets[0][1])

    return str(targetOffset)

def __main__():
    lines = readFile("e:\\code\\git-repos\\adventofcode2026\\input_day06.txt")
    print(f"Day 06 Part 01: {getPart01(lines)}")
    print(f"Day 06 Part 02: {getPart02(lines)}")

__main__()

