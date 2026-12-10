import heapq
from collections import deque

"""
Finds the slice in region breaking it down into a simple maze e.g
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

|
V

#######  ####### #######
#@#...#  #@....# #@....#
#.#.#.#  #.###.# #.#####
#...#.#  #.#.#.# #.#...#
#.#####  #.#.#.# #.#.#.#
#....S#  #...#S# #...#S#
#######  ####### #######


"""



def slice_region(region: list[str]) -> list[list[str]]:
    slices_indices = []
    for x in range(len(region[0])):
        slice = True
        for y in range(len(region)):
            if region[y][x] != "#":
                slice = False
                break
        if slice: slices_indices.append(x)

    new_regions = []
    bounds = [-1] + slices_indices + [len(region[0])]
    for start, end in zip(bounds, bounds[1:]):
        if end - start > 1:
            new_regions.append([row[start:end+1] for row in region])

    return new_regions


def readfile(filename: str = "day10.txt") -> list[list[str]]:
    with open(filename) as f:
        regions = f.read().split("\n\n")
    return [r.split("\n") for r in regions]

def displayRegion(board: list[str]) -> None:
    print("")
    for l in board:
        print(l)
    print("")

#Finds char assumes only one in region
def find_char(region: list[str], char: str) -> tuple[int,int]:
    return next((y,x) for y, row in enumerate(region) for x,val in enumerate(row) if val == char)

def manhatten_distance(ax: int, ay: int, bx:int, by:int):
    return abs(ax - bx) + abs(ay - by)  

#A star with manhatten distance heuristic function Mr price would be proud
def astar(region: list[str], start_x: int, start_y: int, end_x:int, end_y:int): 
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    #[(Fscore, tie_breaker (x,y))]
    open_set: list[tuple[int,int,tuple[int,int]]] = []
    counter = 0
    heapq.heappush(open_set, (0,counter,(start_x,start_y)))

    came_from: dict[tuple[int,int], tuple[int,int]] = {}
    g_score: dict[tuple[int,int]] = {(start_x,start_y): 0}

    while(open_set):
        _, _, current = heapq.heappop(open_set)

        if current == (end_x, end_y):
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            return path[::-1]

        for dr, dc in directions:
            neighbour = (current[0] + dc, current[1] +  dr) #(x,y)

            if region[neighbour[1]][neighbour[0]] == "#": continue #Wall cant go this way

            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(neighbour, float("inf")):
                came_from[neighbour] = current
                g_score[neighbour] = tentative_g
                f_score = tentative_g + manhatten_distance(neighbour[0],neighbour[1], end_x,end_y)
                counter+=1
                heapq.heappush(open_set,(f_score,counter,neighbour))
    return None


def task1(regions: list[list[str]]) -> int:
    total = 1
    for region in regions:
        slices_regions = slice_region(region)
        region_total = 0
        for slice in slices_regions:
            shelter = find_char(slice, "S")
            robot = find_char(slice, "@")
            displayRegion(slice)
            print(f"Shelter {shelter}, robot {robot}")

            distance = astar(slice, robot[1], robot[0], shelter[1],shelter[0])
            region_total += len(distance) -1
        total *= region_total
    return total

Point = tuple[int,int]


def max_manhatten_distance(a: tuple[Point,...],b: tuple[Point,...]) -> int:
    return (max(manhatten_distance(p[0][0], p[1][0], p[0][1], p[1][1]) for p in zip(a,b)))


def bfs_distances(grid, start):  # start = shelter (x, y)
    dist = {start: 0}
    queue = deque([start])
    while queue:
        x, y = queue.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if grid[ny][nx] != "#" and (nx, ny) not in dist:
                dist[(nx, ny)] = dist[(x, y)] + 1
                queue.append((nx, ny))
    return dist




#A star where each position is a 
def multi_point_astar(regions: list[list[str]], start_points_list: list[Point], end_points_list: list[Point]): 
    if len(regions) != len(start_points_list) or len(regions) != len(end_points_list): raise RuntimeError("Inconsistent point lengths")

    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    #[(Fscore, tie_breaker, Gscore, ((x,y),(x,y) ..))]
    open_set: list[tuple[int,int,int,tuple[Point, ...]]] = []
    counter = 0
    start_points = tuple(start_points_list)
    end_points = tuple(end_points_list)
    dists = [bfs_distances(regions[i], end_points[i]) for i in range(len(regions))]

    heapq.heappush(open_set, (0, counter, 0, start_points))
    
    came_from: dict[tuple[Point, ...], tuple[Point,...]] = {}
    g_score: dict[tuple[Point, ...]] = {start_points: 0}

    while(open_set):
        _, _,g, current = heapq.heappop(open_set)

        if current == end_points:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            return path[::-1]

        if g > g_score[current]: continue
        
        for dr, dc in directions:
            can_move = False
            neighbours_list = []
            for i,point in enumerate(current):

                neighbour = (point[0] + dc, point[1] +  dr) #(x,y)
            

                if regions[i][neighbour[1]][neighbour[0]] == "#": neighbours_list.append(point) #If blocked we stay at current spot
                else:
                    can_move = True #Atleast one robot can move
                    neighbours_list.append(neighbour)


            if not can_move: continue #No point exploring this direction nobody can move
            neighbours = tuple(neighbours_list)

            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(neighbours, float("inf")):
                came_from[neighbours] = current
                g_score[neighbours] = tentative_g
                f_score = tentative_g + max(dists[i][p] for i, p in enumerate(neighbours))
                counter+=1
                heapq.heappush(open_set, (f_score, counter, tentative_g, neighbours))    
    return None


def task2(regions: list[list[str]]) -> int:
    total = 1
    for region in regions:
        slices_regions = slice_region(region)
        start_points = []
        end_points = []
        for slice in slices_regions:
            end_points.append(find_char(slice, "S"))
            start_points.append(find_char(slice, "@"))


        distance = multi_point_astar(slices_regions, start_points,end_points)
        total *= len(distance) -1
    return total


def task1_improved(regions: list[list[str]]) -> int:
    total = 1
    for region in regions:
        slices_regions = slice_region(region)
        region_total = 0

        for slice in slices_regions:
            shelter = find_char(slice, "S")
            robot = find_char(slice, "@")
            dists = bfs_distances(slice, shelter)
            region_total += dists[robot]

        total *= region_total
    return total

def main():
    from time import perf_counter

    t = perf_counter()
    data = readfile("day10.txt")
    parse_time = perf_counter() - t

    for d in data: displayRegion(d)

    t = perf_counter()
    print("Task 1:", task1(data))
    task1_t = perf_counter() - t

    t = perf_counter()
    print("Task 1 Improved:", task1_improved(data))
    task1_improved_t = perf_counter() - t

    t = perf_counter()
    print("Task 2:", task2(data))
    task2_t = perf_counter() - t

    #Bfs for task1 doesnt actually improve that much tbf
    print(f"File Parse Time: {parse_time:.4f}s Task1 A*: {task1_t:.4f}s Task1 BFS: {task1_improved_t:.4f}s Task2 multi-point A*: {task2_t:.6f}s")


if __name__ == "__main__":
    main()
