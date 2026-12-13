from __future__ import annotations
from CharGrid import CharGrid
from adventofcode import neighbors

class SoftServeMainboard(CharGrid):
    def __init__(self, x: int, y: int, init: str = "."):
        super().__init__(x,y,init)
    
    traces = ["|","-","F","7","L","J"]
    printTimes = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13
    }

    def timeToPrint(self) -> int:
        total = 0
        for row in range(self.getHeight()):
            for col in range(self.getWidth()):
                cell = self.get(row=row, col=col)
                if cell in self.printTimes.keys():
                    factor = ((col * 1000) + (row + 1))
                    cellPrintTime = (self.printTimes[cell] * factor)
                    #print(f"{cell}@{(row,col)}: {self.printTimes[cell]}*{factor}={cellPrintTime}")
                    total += cellPrintTime
        return total

    def findConnectingPiece(self, conn1: str, conn2: str)-> str:
        match (conn1 + conn2):
            case "ns" | "sn":
                return "|" 
            case "we" | "ew":
                return "-"
            case "nw" | "wn":
                return "J"
            case "ne" | "en":
                return "L"
            case "sw" | "ws":
                return "7"
            case "se" | "es":
                return "F"
            case _:
                return None

    def fillInAllTraces(self) -> SoftServeMainboard:
        if self == self.fillInTraces():
            return self
        else:
            return self.fillInTraces().fillInAllTraces()
    
    def fillInTraces(self) -> SoftServeMainboard:
        grid = self.copy()
        
        for row in range(self.getHeight()):
            for col in range(self.getWidth()):
                cell = self.get(point=(row,col))
                if cell == ".":
                    nsPoints = neighbors((row, col))
                    #print(f"{(row,col)} -> {nsPoints}")
                    nsCells = {}
                    for n in nsPoints.keys():
                        nsCells[n] = self.get(point=nsPoints[n])
                    #print(f"{(row,col)} -> {nsCells}")

                    opposites = {
                        "n":"s",
                        "s":"n",
                        "w":"e",
                        "e":"w"
                    }
                    connections = {
                        "n":["F","7","|"],
                        "s":["J","L","|"],
                        "w":["F","L","-"],
                        "e":["J","7","-"]
                    }
                    obstructions = {
                        "n":["J","L","#"],
                        "s":["7","F","#"],
                        "w":["7","J","#"],
                        "e":["F","L","#"]
                    }

                    potentialTraces = self.traces.copy()
                    for dir in nsCells.keys():
                        if nsCells[dir] is None or nsCells[dir] in obstructions[dir]:
                            for t in connections[opposites[dir]]:
                                if t in potentialTraces:
                                    potentialTraces.remove(t)

                    #print(f"potential traces: {potentialTraces}")
                    if len(potentialTraces) == 1:
                        grid.set(point=(row,col), c=potentialTraces[0])
                    else:
                        potentialConnections = []
                        for dir in nsCells.keys():
                            if nsCells[dir] in connections[dir]:
                                potentialConnections.append(dir)
                        
                        #print(f"potential connections: {potentialConnections}")
                                
                        if len(potentialConnections) == 2:
                            #potentialTraces = list(set(connections[opposites[potentialConnections[0]]]) & set(connections[opposites[potentialConnections[1]]]))
                            piece = self.findConnectingPiece(potentialConnections[0], potentialConnections[1])
                            grid.set(point=(row,col), c=piece)
                        else:
                            for dir in nsCells.keys():
                                if nsCells[dir] == ".":
                                    potentialConnections.append(dir)
                            #print(f"potential connections + spaces: {potentialConnections}")
                            if len(potentialConnections) == 2:
                                piece = self.findConnectingPiece(potentialConnections[0], potentialConnections[1])
                                grid.set(point=(row,col), c=piece)
        #print(grid)
        return grid