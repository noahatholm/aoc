import numpy as np
from typing import Literal

OpName = Literal["on", "toggle", "off"]

def readfile(filename: str = "day6.txt"):
    with open(filename) as f:
        return [tuple([split[i],tuple(int(j) for j in (split[i + 1].split(","))), tuple(int(j) for j in (split[i + 3].split(",")))])  for x in f.read().splitlines() for split in (x.split(" "),) for i in (0 if len(split) == 4 else 1,)] #Why do i do this to myself

class LightGrid:
    def __init__(self, w: int =  1000, h: int = 1000):
        self.grid = np.zeros((h,w), dtype=bool)


    def apply_mask(self,bitwise_opp: OpName, x1: int,y1:int, x2: int, y2: int) -> None:

        if bitwise_opp == "on": self.grid[y1:y2+1, x1:x2+1]  = True
        elif bitwise_opp == "off": self.grid[y1:y2+1, x1:x2+1] = False
        elif bitwise_opp == "toggle": self.grid[y1:y2+1, x1:x2+1] ^= True

    def count_true(self) -> int:
        return self.grid.sum()

def task1(data: list[tuple[str,tuple[int,int],tuple[int,int]]]) -> int:
    grid = LightGrid(1000,1000)
    for i in data:
        grid.apply_mask(i[0], *i[1], *i[2])



    return grid.count_true()

class LightGrid_2:
    def __init__(self, w: int =  1000, h: int = 1000):
        self.grid = np.zeros((h,w), dtype=np.uint8)


    def safe_add(self, x1, y1, x2, y2, b):
        region = self.grid[y1:y2+1, x1:x2+1]
        if np.any(region > np.iinfo(self.grid.dtype).max - b):
            raise RuntimeError("Integer Overflow increase size of array datatype")
        region += b

    def apply_mask(self, op, x1, y1, x2, y2):
        region = self.grid[y1:y2+1, x1:x2+1]
        if op == "on": self.safe_add(x1, y1, x2, y2, 1)
        elif op == "toggle": self.safe_add(x1, y1, x2, y2, 2)
        elif op == "off": np.subtract(region, 1, out=region, where=region > 0)

    def count_brightness(self) -> int:
        return int(self.grid.sum())

def task2(data:  list[tuple[str,tuple[int,int],tuple[int,int]]]) -> int:
    grid = LightGrid_2(1000,1000)
    for i in data:
        grid.apply_mask(i[0], *i[1], *i[2])
    return grid.count_brightness()

def main():
    data = readfile("day6.txt")
    print("Task 1:", task1(data))
    print("Task 2:", task2(data))


if __name__ == "__main__":
    main()
