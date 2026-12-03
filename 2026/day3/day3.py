def readfile(filename: str):
    data = []
    with open(filename) as f:
        for l in f:
            data.append(list(l.strip("\n")))
        
    return data

def hash_pos(data: list[list[str]]) -> list[tuple[int,int]]:
    hashes = []
    for y in range(len(data)):
        for x in range(len(data[y])):
            if data[y][x] == "#":
                hashes.append((x,y)) 
                
    return hashes     

def print_grid(data,x1,x2,y1,y2):
    for i in range(y1,y2+1):
        for j in range(x1,x2 +1):
            print(data[i][j], end="")
        print("")
    print("")

def task1(data) -> int:
    def task1_rec(data: list[list[str]],x1: int, x2: int, y1: int, y2: int) -> int: 
        if x2 - x1 <= 0 or y2 - y1 <= 0 or (x1,x2,y1,y2) in visited: return 0
        #print_grid(data,x1,x2,y1,y2)

        visited.add((x1,x2,y1,y2))
        
        square = 0
        if data[y1][x1] == "#" and data[y1][x2] == "#" and data[y2][x1] == "#" and data[y2][x2] == "#": square = 1
        
        return square + task1_rec(data,x1,x2-1,y1,y2-1) + task1_rec(data,x1+1, x2, y1, y2-1) + task1_rec(data,x1,x2-1,y1+1, y2) + task1_rec(data,x1+1,x2,y1+1,y2) 

    visited = set()
    y = len(data[0]) -1
    return task1_rec(data,0,y,0,y)


#After figuring out task2 going to apply same logic to task1 to improve efficiency
def task1_improved(data):
    hash_positions = hash_pos(data)
    hash_positions_hashed = set(hash_positions) 

    squares = 0
    #pair up corners
    for i, p1, in enumerate(hash_positions):
        for j, p2 in enumerate(hash_positions[i+1:]):
            #Only look for diagonal pairs
            if p1[0] == p2[0] or p1[1] == p2[1]: continue
            p1_p2_vec = ((p2[0] - p1[0]),p2[1] - p1[1])
            if p1_p2_vec[0] != p1_p2_vec[1]: continue #must be a square
            
            p3 = (p1[0] + p1_p2_vec[0], p1[1])
            p4 = (p1[0], p1_p2_vec[1] + p1[1])
            
            
            if p3 in hash_positions_hashed and p4 in hash_positions_hashed:
                squares +=1 
    return squares 


def task2(data) -> int:
    hash_positons = hash_pos(data)
    hash_positions_hashed = set(hash_positons) 
    squares = 0
    #pair up corners 
    for i, p1 in enumerate(hash_positons):
        for j, p2 in enumerate(hash_positons[i+1:]):
            #Now we have a pair of two hashes we compute the other two positons needed to make a square
            p1_p2_vec = ((p2[0] - p1[0]),p2[1] - p1[1])
            p1_p2_rotated = (-p1_p2_vec[1],p1_p2_vec[0])
            
            p3 = (p1[0] + p1_p2_rotated[0], p1[1] + p1_p2_rotated[1])
            p4 = (p2[0] + p1_p2_rotated[0], p2[1] + p1_p2_rotated[1])
            
            if p3 in hash_positions_hashed and p4 in hash_positions_hashed: squares+=1
            
            #print(f"p1: {p1} p2: {p2}  Vector from p1 -> p2 {p1_p2_vec} after rotating 90o {p1_p2_rotated}")
            #print(f"Points found by rotating vector is p1: {p1} p2: {p2} p3: {p3} p4{p4}")
    
    return squares//2 #Divide by two because calculate the square from both sets of points

def main():
    from time import perf_counter

    t = perf_counter()
    grid = readfile("day3.txt")
    file_parse = perf_counter() - t

    t = perf_counter()
    print(task1(grid))
    task1_time = perf_counter() - t

    t = perf_counter()
    print(task1_improved(grid))
    task1_improved_time = perf_counter() - t

    t = perf_counter()
    print(task2(grid))
    task2_time = perf_counter() - t

    print(f"Timings: \n Data Load: {file_parse:.4f}s \n Task1: {task1_time:.4f}s \n Task1 Improved: {task1_improved_time:.4f}s \n Task2: {task2_time:.4f}s")
    

    
    
if __name__ == "__main__":
    main()