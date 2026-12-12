from __future__ import annotations

class CharGrid:
    def __init__(self, x: int, y: int, init: str):
        self.__height = x
        self.__width = y
        self.__grid = []
        for row in range(self.__height):
            nextRow = []
            for col in range(self.__width):
                nextRow.append(init[0])
            self.__grid.append(nextRow)
    
    def getHeight(self) -> int:
        return self.__height
    
    def getWidth(self) -> int:
        return self.__width

    def get(self, row: int = -1, col: int = -1, point: tuple(int,int) = (-1,-1)) -> str:
        if (point[0] >= 0 and point[0] < self.getHeight() and point[1] >= 0 and point[1] < self.getWidth()):
            return self.__grid[point[0]][point[1]]
        elif (row >= 0) and (row < self.getHeight()) and (col >= 0) and (col < self.getWidth()):
            return self.__grid[row][col]
        else: 
            return None
    
    def set(self, row: int = -1, col: int = -1, point: tuple(int,int) = (-1,-1), c: str = ".") -> None:
        if (point[0] >= 0 and point[0] < self.getHeight() and point[1] >= 0 and point[1] < self.getWidth()):
            self.__grid[point[0]][point[1]] = c[0]
        elif (row >= 0 and row < self.getHeight() and col >= 0 and col < self.getWidth()):
            self.__grid[row][col] = c[0]
        else: 
            pass

    def __str__(self) -> str:
        z = ""
        for row in range(self.__height):
            z += ("".join(self.__grid[row]) + "\n")
        return z
    
    def clone(self) -> CharGrid:
        other = CharGrid(self.__height, self.__width, ".")
        for row in range(self.__height):
            for col in range(self.__width):
                other.set(row,col,self.get(row,col))
        return other
    
    def transpose(self) -> CharGrid:
        other = CharGrid(self.__width, self.__height, ".")
        for row in range(self.__height):
            for col in range(self.__width):
                other.set(col,row,self.get(row,col))
        return other

    def __contains__(self, other) -> bool:
        match other:
            case tuple():
                return (other[0] >= 0 and other[0] < self.__height and other[1] >= 0 and other[1] < self.__width)
            case str():
                return reduce(lambda x,y: x or y, [reduce(lambda x,y: x or y, self.__grid[n]) for n in range(self.__height)])
            case _:
                return False