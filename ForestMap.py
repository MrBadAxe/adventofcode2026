from CharGrid import CharGrid

class ForestMap(CharGrid):
    def __init__(self, x: int, y: int, init: str):
        super().__init__(x,y,init)

    def findSquares(self) -> list[list[int]]:
        squares = []
        for x1 in range(self.getHeight()):
            for y1 in range(self.getWidth()):
                if self.get(x1,y1) == "#":
                    size = 1
                    while (x1 + size < self.getHeight()) and (y1 + size < self.getWidth()):
                        if(self.get(x1+size, y1) == "#" and self.get(x1, y1+size) == "#" and self.get(x1+size, y1+size) == "#"):
                            newSquare = []
                            newSquare.append(x1)
                            newSquare.append(y1)
                            newSquare.append(x1+size)
                            newSquare.append(y1+size)
                            squares.append(newSquare)
                        size += 1

        return squares
    
    def findSquaresSkewed(self) -> list[list[tuple[int,int]]]:
        squares = []
        for x1 in range(self.getHeight()):
            for y1 in range(self.getWidth()):
                size = 1
                while (x1 + size < self.getHeight()) and (y1 + size < self.getWidth()):
                    for skew in range(size):
                        #top left
                        corner1 = tuple((x1, (y1 + skew)))

                        #top right                      
                        corner2 = tuple(((x1 + skew), (y1 + size)))

                        #bottom right
                        corner3 = tuple(((x1 + size), ((y1 + size) - skew)))

                        #bottom left
                        corner4 = tuple((((x1 + size) - skew), y1))

                        if (self.get(point=corner1) == "#" and self.get(point=corner2) == "#" and self.get(point=corner3) == "#" and self.get(point=corner4) == "#"):
                            newSquare = [corner1, corner2, corner3, corner4]
                            squares.append(newSquare)
                    size += 1

        return squares
