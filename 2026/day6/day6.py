from math import sqrt
from collections import defaultdict
from operator import pos,neg

def readfile(filename: str = "day6.txt") -> dict[str, set[str]]:
    lights = defaultdict(set)
    with open(filename) as f:
        for l in f:
            split = l.strip("\n").split("-")
            n1 = split[0]
            nodes = split[1].split(",")
            lights[n1].update(nodes)

            #Add the reverse direction
            for node in nodes:
                lights[node].add(n1)

    return lights


def construct_grid(lights: dict[str,set[str]]) -> tuple[list[list[str]], dict[str,tuple[int,int]]]:
    w = int(sqrt(len(lights)))
    
    for corner ,v in lights.items():
        if len(v) == 2: break

    #print(f"Width {w}, Corners: {corner}, Midpoint in arr = {w//2}")

    #print(sorted(lights.keys()))
    grid = [[None] * (w) for _ in range(w)]
    grid[0][0] = corner
    visited = dict() #(y,x)
    visited[corner] = (0,0)

    #Fill in top row
    next_node = corner
    for i in range(1,w):
        ks = lights[next_node]
        unvisited = []
        for k in ks:
            if k not in visited:
                unvisited.append(k)
        next_node = min(unvisited,key=lambda n: len(lights[n]))
        
        grid[0][i] = next_node
        visited[next_node] = (0,i)


    #Now top row is filled in just go row by row filling in rest
    for y in range(1,w):
        for x in range(w):
            ks = lights[grid[y-1][x]]
            #there should only be one unvisited from each node now
            for k in ks: 
                if k not in visited: break
            grid[y][x] = k
            visited[k] = (y,x)



    return (grid,visited)

def task1(lights: dict[str,set[str]]) -> int:
    grid = construct_grid(lights)[0]
    mid = len(grid) // 2
    return grid[mid][mid]

#Cheeky python genrator trick
def get_transformations():
    for op_y, op_x in [(pos, pos), (neg, pos), (pos, neg), (neg, neg)]:
        # Yield normal axes
        yield lambda x, y, ox=op_x, oy=op_y: (ox(x), oy(y))
        
        # Yield swapped axes
        yield lambda x, y, ox=op_x, oy=op_y: (ox(y), oy(x))

def task2(lights: dict[str,set[str]]) -> tuple[int,int]:
    grid,positions = construct_grid(lights)

    # for g in grid:
    #     print (g)

    y_1, x_1 = positions["1"]
    y_2, x_2 = positions["2"]
    y_3, x_3 = positions["3"]

    for transform in get_transformations():
        t1_x, t1_y = transform(x_1,y_1)
        offset_x = 47 - t1_x
        offset_y = 30 - t1_y

        #Now we know offset if we apply same transformation to 2 and 3 + the offset and they match the coordinates they said we found right orientation
        t2_x, t2_y = transform(x_2,y_2)
        if t2_y + offset_y == 59 and t2_x + offset_x == 29:
            t3_x, t3_y = transform(x_3,y_3)
            if t3_y + offset_y == 35 and t3_x + offset_x == 56:
                #print("found right one whoop")
                answer_y, answer_x = positions["2026"]
                t_answer_x, t_answer_y = transform(answer_x,answer_y)
                t_a_x_offset = t_answer_x + offset_x
                t_a_y_offset = t_answer_y + offset_y
                #print(f"Coordinates of 2026 in this system are ({t_a_x_offset},{t_a_y_offset})")
                return t_a_x_offset,t_a_y_offset



        

def main():
    data = readfile("day6.txt")
    print(task1(data))
    print(task2(data))

if __name__ == "__main__":
    main()