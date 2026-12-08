from adventofcode import readFile

def generateDescriptionMap(input: list[str]) -> dict[str, list[str]]:
    descMap = {}

    for line in input:
        words = line.split(" ")
        k = words[0]
        v = words[2:]
        descMap[k] = v
    
    return descMap

def getCoords(descMap: dict[str, list[str]], target: str) -> tuple[int,int]:
    if target not in descMap:
        return None
    words = descMap[target]
    if words[0] == "at":
        xy = words[1].split(",")
        return tuple((int(xy[0]),int(xy[1])))
    if words[0] == "between":
        point1 = words[1]
        point2 = words[3]
        if point1 in descMap and point2 in descMap:
            xy1 = getCoords(descMap, point1)
            xy2 = getCoords(descMap, point2)
            xMid = (xy1[0] + xy2[0]) // 2
            yMid = (xy1[1] + xy2[1]) // 2
            return tuple((xMid, yMid))
    if words[1] == "from":
        offset = words[0].split(",")
        point = words[2]
        if point in descMap:
            xy = getCoords(descMap, point)
            xNew = xy[0] + int(offset[0])
            yNew = xy[1] + int(offset[1])
            return tuple((xNew, yNew))

    return None

def getPart01(input: list[str]) -> str:
    descMap = generateDescriptionMap(input)
    return getCoords(descMap, "SHOVEL")

def getPart02(input: list[str]) -> str:
    return ""

def __main__():
    lines = readFile("e:\\code\\git-repos\\adventofcode2026\\input_day07.txt")
    print(f"Day 07 Part 01: {getPart01(lines)}")
    print(f"Day 07 Part 02: {getPart02(lines)}")

__main__()

