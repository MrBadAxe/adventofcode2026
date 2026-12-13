def readFile(filename: str) -> list[str]:
    lines = []
    with open(filename) as f:
        for line in f:
            lines.append(line.strip())
    return lines

def neighbors(point: tuple[int,int], diagonals: bool = False) -> dict[tuple[int,int]]:
    z = {}
    z["w"] = tuple((point[0], point[1]-1))
    z["e"] = tuple((point[0], point[1]+1))
    z["n"] = tuple((point[0]-1, point[1]))
    z["s"] = tuple((point[0]+1, point[1]))
    if diagonals:
        z["nw"] = tuple((point[0]-1, point[1]-1))
        z["ne"] = tuple((point[0]-1, point[1]+1))
        z["sw"] = tuple((point[0]+1, point[1]-1))
        z["se"] = tuple((point[0]+1, point[1]+1))
    return z