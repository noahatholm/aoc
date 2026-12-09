from itertools import accumulate



def readfile(filename: str = "day3.txt") -> str:
    with open(filename) as f:
        return f.read().strip("\n")


def task1(instructions: str) -> int:
    x,y = 0,0
    visited = set()
    visited.add((x,y))
 
    for i in instructions:
        match i:
            case ">": x+=1
            case "<": x-=1
            case "^": y+=1
            case "v": y-=1

        visited.add((x,y))

    return (len(visited))


def transformation(i: str) -> tuple[int,int]:
    match i:
        case ">": return (1,0)
        case "<": return (-1,0)
        case "^": return (0,1)
        case "v": return (0,-1)

#Shout out the guy in the discord who mentioned using complex numbers to store coordinates
def task1_evil(instructions: str) -> int:
    evil_transformations = {">": 1, "<": -1, "^":1j, "v":-1j}
    return len(set(accumulate([evil_transformations[c] for c in instructions],initial=0)))

def task2(instructions: str) -> int:
    x,y = 0,0
    rx,ry = 0,0
    visited = set()
    visited.add((x,y))
 
    for i in range(0,len(instructions),2):
        santa = transformation(instructions[i])
        robo = transformation(instructions[i+1])
        x,y = x + santa[0],y + santa[1]
        rx,ry = rx + robo[0], ry + robo[1]

        visited.add((x,y))
        visited.add((rx,ry))

    return (len(visited))

def task2_evil(instructions: str) -> int:
    evil_transformations = {">": 1, "<": -1, "^":1j, "v":-1j}
    return len(set(accumulate([evil_transformations[c] for c in instructions[::2]],initial=0)) |  set(accumulate([evil_transformations[c] for c in instructions[1::2]],initial=0)))

def main():
    data = readfile("day3.txt")
    print("Task 1:", task1(data))
    print("Task 1 Evil:", task1_evil(data))

    print("Task 2:", task2(data))
    print("Task 2 Evil:", task2_evil(data))



if __name__ == "__main__":
    main()
