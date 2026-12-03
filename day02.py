from adventofcode import readFile

pattern = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}

def followProgram(program: str) -> int:
    position = 0
    for step in program:
        if position % 6 == pattern[step]:
            position += 6
        else:
            while position % 6 != pattern[step]:
                position += 1
    return position

def getPart01(input: list[str]) -> str:
    robotProgram = input[0]
    position = followProgram(robotProgram)
    return str(position)

def getWaypointCounts(program: str) -> dict[str, int]:
    waypointCounts = {}
    for waypoint in pattern.keys():
        if waypoint in program:
            waypointCounts[waypoint] = program.count(waypoint)
    return waypointCounts

def getPart02(input: list[str]) -> str:
    robotProgram = input[0]

    waypointCounts = getWaypointCounts(robotProgram)

    reordered = ""
    for k in ["r","v","b","g","y","o"]:
        if k in waypointCounts:
            reordered += (k * waypointCounts[k])

    position = followProgram(reordered)         
    return str(position)

def __main__():
    lines = readFile("e:\\code\\git-repos\\adventofcode2026\\input_day02.txt")
    print(f"Day 02 Part 01: {getPart01(lines)}")
    print(f"Day 02 Part 02: {getPart02(lines)}")

__main__()

