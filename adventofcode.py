def readFile(filename: str) -> list[str]:
    lines = []
    with open(filename) as f:
        for line in f:
            lines.append(line.strip())
    return lines