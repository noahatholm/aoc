from collections import deque
from z3 import Real, Solver, sat

def readfile(filename: str = "day7.txt")-> tuple[list[tuple[str,int,int]],list[tuple[str,str,str,int,int]|tuple[str,str,str,str]]]:
    with open(filename) as f:
        return parse_locations(f.read().split("\n"))


def parse_locations(locations: list[str]) -> tuple[list[tuple[str,int,int]],list[tuple[str,str,str,int,int]|tuple[str,str,str,str]]]:
    hardcoded = [] #Coordinates we know
    relative = [] ##Coordinates based on other coordinates can be offset or between

    for l in locations:
        l_split = l.split(" ")
        if l_split[1] == "is" and l_split[2] == "at": #Hardcoded
            coords = l_split[3].split(",")
            hardcoded.append((l_split[0],int(coords[0]),int(coords[1])))
        elif l_split[1] == "is" and l_split[3] == "from":
            offset = l_split[2].split(",")
            relative.append(("OFFSET",l_split[0], l_split[4], int(offset[0]), int(offset[1])))
        elif l_split[1] == "is" and l_split[2] == "between":
            relative.append(("BETWEEN", l_split[0], l_split[3], l_split[5]))
        else:
            raise RuntimeError("Error Parsing Locations")

    return hardcoded,relative



def readfile_v2(filename: str = "day7.txt"):
    with open(filename) as f:
        return lin(f.read().split("\n"))

def task1(hardcoded: list[tuple[str,int,int]],relative: list[tuple[str,str,str,int,int]|tuple[str,str,str,str]]) -> tuple[int,int]:
    locations = {}
    queue = deque(relative)

    #Add hardcoded first
    for l in hardcoded:
        locations[l[0]] = (l[1],l[2])

    print(f"Initial Queue Length {len(queue)}")
    #Use a queue keeping adding till all are parsed
    while(len(queue) > 0):
        if "SHOVEL" in locations: break
        item = queue.popleft()
        if item[0] == "OFFSET" :
            if item[2] in locations:
                x,y = locations[item[2]]
                locations[item[1]] = (x + item[3], y + item[4])
                continue
            if item[1] in locations: #Can also work backwards to find target
                x,y = locations[item[1]]
                locations[item[2]] = (x - item[3], -y - item[4])
                continue
        if item[0] == "BETWEEN":
            if item[2] in locations and item[3] in locations:
                x1,y1 = locations[item[2]]
                x2,y2 = locations[item[3]]
                x3, y3 = (x1 + x2) // 2, (y1 + y2) // 2
                locations[item[1]] = x3,y3
                continue
            if item[1] in locations and item[2] in locations:
                mid_x, mid_y = locations[item[1]]
                x,y = locations[item[2]]
                locations[item[3]] = (2 * mid_x) - x, (2*mid_y) - y
                continue
            if item[1] in locations and item[3] in locations:
                mid_x, mid_y = locations[item[1]]
                x,y = locations[item[3]]
                locations[item[2]] = (2 * mid_x) - x, (2*mid_y) - y
                continue





        queue.append(item)

    print(f"Final Queue Length {len(queue)}")

    return locations["SHOVEL"]

#Math pill is so brutal lol
def task2(hardcoded: list[tuple[str,int,int]],relative: list[tuple[str,str,str,int,int]|tuple[str,str,str,str]], location: str) -> tuple[int|None,int|None]: 
    #Need to turn all these tuples into linear equations then solve for X
    s = Solver()

    for h in hardcoded:
        s.add(Real(h[0] + "_x") == h[1])
        s.add(Real(h[0] + "_y") == h[2])

    for item in relative:
        if item[0] == "OFFSET":
            s.add(Real(item[1] + "_x") == Real(item[2] + "_x") + item[3])
            s.add(Real(item[1] + "_y") == Real(item[2] + "_y") + item[4])
        elif item[0] == "BETWEEN":
            s.add(Real(item[1] + "_x") == (Real(item[2] + "_x") + Real(item[3] + "_x")) / 2)
            s.add(Real(item[1] + "_y") == (Real(item[2] + "_y") + Real(item[3] + "_y")) / 2)



    #Solve
    if s.check() == sat:
        model = s.model()
        return model[Real(location + "_x")] , model[Real(location + "_y")] 
    return None, None

def main():
    from time import perf_counter
    t = perf_counter()
    hardcoded,relative = readfile("day7.txt")
    file_parse = perf_counter() - t

    t = perf_counter()
    print(task1(hardcoded,relative))
    t1_naive = perf_counter() - t

    t = perf_counter()
    task2(hardcoded,relative, "SHOVEL")
    t1_smt = perf_counter() - t

    t=perf_counter()
    print(task2(hardcoded,relative, "X"))
    t2_smt = perf_counter() - t

    #Atleast my task1 solution was better
    print(f"File Parse Time: {file_parse:.4f}s Task1 Naive: {t1_naive:.4f}s Task1 SMT Solver: {t1_smt:.4f}s Task2 SMT Solver: {t2_smt:.4f}s")

if __name__ == "__main__":
    main()