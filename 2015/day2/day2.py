def readfile(filename: str = "day2.txt") -> list[tuple[int,int,int]]:
    with open(filename) as f:
        return [ tuple(int(n) for n in line.strip("\n").split("x")) for line in f.readlines()]


def calc_paper(l:int,w:int,h:int) -> int:
    sides = [l*w, w*h, h*l]
    return sum([2 * n for n in sides]) + min(sides)


def task1(measurements: list[tuple[int,int,int]]):
    total = 0 
    for m in measurements:
        total += calc_paper(*m)

    return total

def calc_ribbon(l: int, w:int, h:int) -> int:
    return l * w * h + 2 * sum(sorted([l,w,h])[:2])


def task2(measurements: list[tuple[int,int,int]]):
    total = 0
    for m in measurements:
        total += calc_ribbon(*m)

    return total


def task2_evil(measurements: list[tuple[int,int,int]]):
    return sum(l * w * h + 2 * (l + w + h - max(l, w, h))for l, w, h in measurements)

def main():
    values = readfile()
    print(task1(values))
    print(task2(values))
    print(task2_evil(values))



if __name__ == "__main__": main()