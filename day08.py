from adventofcode import readFile

def getPart01(input: list[str]) -> str:
    seed = input[0].split(" ")[1]
    pwStart = int(input[1].split(" ")[2])
    pwLen = int(input[2].split(" ")[2])

    print(f"{seed},{pwStart},{pwLen}")

    pwField = seed
    step = 1
    while len(pwField) < (pwStart + pwLen):
        substring = pwField[(step - 1):((step * 2) - 1)]
        print(substring)
        for i in reversed(range(len(substring))):
            pwField += substring[i]
        print(pwField)
        step += 1
    
    return pwField[pwStart-1:(pwStart+pwLen)-1]

def getPart02(input: list[str]) -> str:
    return ""

def __main__():
    lines = readFile("e:\\code\\git-repos\\adventofcode2026\\input_day08.txt")
    print(f"Day 08 Part 01: {getPart01(lines)}")
    print(f"Day 08 Part 02: {getPart02(lines)}")

__main__()

