from adventofcode import readFile

def parseButton(button: str):
    inner = button.replace("[","").replace("]","")

    if inner == "oct":
        return lambda n : int(oct(n)[2:])

    if inner == "bksp":
        return lambda n: 0 if n < 10 else int((str(n)[:-1]))
    
    if inner[0] == "*":
        return lambda n: n * (int(str(inner)[1:]))
    
    if inner[0] == "/":
        return lambda n: n // (int(str(inner)[1:]))
    
    if inner[1:3] == "->":
        return lambda n: int(str(n).replace(inner[0], inner[3]))
    
    if inner[0] in "0123456789":
        return lambda n: int(inner[0]) if n == 0 else int(str(n)+inner[0])

    return None

def getPart01(input: list[str]) -> str:
    buttons = input[0].split(" ")
    buttonFunctions = {}

    for button in buttons:
        buttonFunctions[button] = parseButton(button)
        
    values = [(0,0)]
    results = set()
    while len(values) > 0:
        current = values.pop()
        if current[1] == 3:
            results.add(current[0])
        else:
            for k in buttonFunctions.keys():
                values.append(tuple((buttonFunctions[k](current[0]),current[1]+1)))

    sum = 0
    for i in results:
        sum += i
    return str(sum)

def getPart02(input: list[str]) -> str:
    buttons = input[0].split(" ")
    buttonFunctions = {}

    for button in buttons:
        buttonFunctions[button] = parseButton(button)

    values = [0]
    results = set()
    while len(values) > 0:
        current = values.pop()
        if current not in results:
            results.add(current)
            for k in buttonFunctions.keys():
                newValue = buttonFunctions[k](current)
                if(newValue <= 9999):
                    values.append(buttonFunctions[k](current))

    sum = 0
    for i in results:
        sum += i
    return str(sum)

def __main__():
    lines = readFile("e:\\code\\git-repos\\adventofcode2026\\input_day05.txt")
    print(f"Day 05 Part 01: {getPart01(lines)}")
    print(f"Day 05 Part 02: {getPart02(lines)}")

__main__()

