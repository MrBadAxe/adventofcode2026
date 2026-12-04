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

    def get(self, row: int, col: int) -> int:
        return self.__grid[row][col]

    def get(self, point: tuple(int, int)) -> int:
        return self.__grid[point[0]][point[1]]
    
    def set(self, row: int, col: int, c: str) -> None:
        self.__grid[row][col] = c[0]

    def set(self, point: tuple(int, int), c: str) -> None:
        self.__grid[point[0]][point[1]] = c[0]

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