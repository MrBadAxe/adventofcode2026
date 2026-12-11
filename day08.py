from adventofcode import readFile
import math

def getPart01(input: list[str]) -> str:
    seed = input[0].split(" ")[1]
    pwStart = int(input[1].split(" ")[2])
    pwLen = int(input[2].split(" ")[2])

    pwField = seed
    step = 1
    while len(pwField) < (pwStart + pwLen):
        substring = pwField[(step - 1):((step * 2) - 1)]
        for i in reversed(range(len(substring))):
            pwField += substring[i]
        step += 1
    
    return pwField[pwStart-1:(pwStart+pwLen)-1]

def tri(n: int) -> int:
    return (n * (n+1))//2

def calcPasswordFieldLength(seed: str, extensions: int) -> int:
    return len(seed) + tri(extensions)

def howManyExtensions(seed: str, fieldLength: int) -> int:
    lb = 0
    ub = int(2 * math.ceil(math.sqrt(fieldLength)))
    while (ub - lb > 1):
        mp = (ub + lb) // 2
        #print(f"{lb} < {mp} < {ub} : {calcPasswordFieldLength(seed, lb)} < {calcPasswordFieldLength(seed, mp)} < {calcPasswordFieldLength(seed, ub)}")
        #print(calcPasswordFieldLength(seed, mp))
        if calcPasswordFieldLength(seed, mp) >= fieldLength:
            #print("new upper bound")
            ub = mp
        elif calcPasswordFieldLength(seed, mp) < fieldLength:
            #print("new lower bound")
            lb = mp
    #print(f"{lb},{ub}")

    #if calcPasswordFieldLength(seed, mp) < fieldLength:
    #    return lb
    return ub

def getPart02(input: list[str]) -> str:
    seed = input[0].split(" ")[1]
    #pwStart = int(input[1].split(" ")[2])
    pwStart = int(input[1].split(" ")[2]) + int(1e14)
    pwLen = int(input[2].split(" ")[2])
    #print(f"{seed},{pwStart},{pwLen}")

    reqFieldLen = pwStart + pwLen
    positions = [x-1 for x in range(pwStart, pwStart+pwLen)]
    #print(positions)
    for i in range(len(positions)):
        while positions[i] >= len(seed):
            extensions = howManyExtensions(seed, positions[i]+1)
            #print(f"{positions[i]}th char is in {extensions}th extension which spans {calcPasswordFieldLength(seed, extensions-1)}-{calcPasswordFieldLength(seed, extensions)-1}")
            total = (calcPasswordFieldLength(seed, extensions - 1) + ((extensions - 1) * 2))
            #print(f"{positions[i]}th char maps to {total - positions[i]}th char")
            positions[i] = total - positions[i]
        #print("")
    #print(positions)

    password = ""
    for i in range(len(positions)):
        password += seed[positions[i]]
    return password

def __main__():
    lines = readFile("e:\\code\\git-repos\\adventofcode2026\\input_day08.txt")
    print(f"Day 08 Part 01: {getPart01(lines)}")
    print(f"Day 08 Part 02: {getPart02(lines)}")

__main__()

