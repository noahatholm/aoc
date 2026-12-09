from collections import deque
import sys
import time


def readfile(filename: str = "day9.txt") -> list[list[str]]:
    with open(filename) as f:
        board = []
        for line in f.readlines():
            board.append(list("#" + line.strip("\n")  + "#"))
        board.insert(0,["#"]* len(board[0]))
        board.append(["#"] * len(board[0]))
    return board


def displayBoard(board: list[list[str]]) -> None:
    print("")
    for l in board:
        for c in l:
            print(c, end="")
        print("")
    print("")

def printTime(board: list[list[str]]) -> None:
    costs = {"|": 2, "-":3, "F":5, "7":7, "L":11, "J":13}
    total_cost = 0

    for row_i in range(1,len(board[0]) -1):
        for col_i in range(1,len(board[row_i]) -1):
            if board[row_i][col_i] in costs:
                total_cost += costs[board[row_i][col_i]] * (1 + (row_i-1) + 1000 * (col_i-1))


    return total_cost


def deduce(l: str,r:str, a:str, b: str) -> str:
    above, below,left,right = None,None,None,None

    if a != ".": above = a in ("|", "F", "7")
    if b != ".": below = b in ("|", "L", "J")
    if l != ".": left = l in ("-", "F", "L")
    if r != ".": right = r in ("-", "7", "J")



    if above == True and below  == True or left   == False and right == False: return "|"
    elif left   == True and right == True or above == False and below  == False: return "-"
    elif below  == True and right == True or above == False and left   == False: return "F"
    elif below  == True and left   == True or above == False and right == False: return "7"
    elif above == True and right == True or below  == False and left   == False: return "L"
    elif above == True and left   == True or below  == False and right == False: return "J"
    return "."

def task1(board: list[list[str]]) -> list[list[str]]:
    queue = deque([(r, c) for r in range(1,len(board)-1) for c in range(1,len(board[r])-1)])

    while len(queue) > 0:
        coords = queue.popleft()
        row, col = coords
        c = board[row][col]
        if c != ".": continue

        l,r,a,b = board[row][col - 1],board[row][col + 1],board[row - 1][col],board[row + 1][col]
        new_c = deduce(l,r,a,b)
        if new_c != ".":
            board[coords[0]][coords[1]] = new_c

            #Add neighbours to the queue to check them
            if l == ".": queue.append((row,col-1))
            if r == ".": queue.append((row,col+1))
            if a == ".": queue.append((row -1, col))
            if b == ".": queue.append((row +1,col))


    #displayBoard(board)
    return board

def valid_guesses(l: str,r:str, a:str, b: str) -> list[str]:
    above, below,left,right = None,None,None,None

    if a != ".": above = a in ("|", "F", "7")
    if b != ".": below = b in ("|", "L", "J")
    if l != ".": left = l in ("-", "F", "L")
    if r != ".": right = r in ("-", "7", "J")


    valid_moves = ["|","-","7","J","F","L"]

    if above == False or below == False or left == True or right == True: valid_moves.remove("|")
    if above == True or below == True or left == False or right == False: valid_moves.remove("-")
    if above == True or below == False or left == True or right == False: valid_moves.remove("F")
    if above == True or below == False or left == False or right == True: valid_moves.remove("7")
    if above == False or below == True or left == True or right == False: valid_moves.remove("L")
    if above == False or below == True or left == False or right == True: valid_moves.remove("J")

    return valid_moves

def most_constrained_cell(board: list[list[str]]) -> tuple[tuple[int, int] | None, list[str]]:
    best_coords, best_moves = None, None
    for row in range(1, len(board) - 1):
        for col in range(1, len(board[row]) - 1):
            if board[row][col] != ".": continue

            l, r = board[row][col - 1], board[row][col + 1]
            a, b = board[row - 1][col], board[row + 1][col]
            moves = valid_guesses(l, r, a, b)

            if best_moves is None or len(moves) < len(best_moves):
                best_coords, best_moves = (row, col), moves
                if len(moves) <= 1: return best_coords, best_moves  # can't do better

    return best_coords, best_moves or []

def count_non_broken(board:list[list[str]]) -> int:
    count = 0
    for y in range(1,len(board) -1):
        for x in range(1,len(board[y]) -1):
            if board[y][x] != "#": count+=1

    return count

moves = {
    "|": [(-1, 0), (1, 0)],   #up, down
    "-": [(0, -1), (0, 1)],   #left, right
    "F": [(1, 0), (0, 1)],    #down, right
    "7": [(1, 0), (0, -1)],   #down, left
    "L": [(-1, 0), (0, 1)],   #up, right
    "J": [(-1, 0), (0, -1)],  #up, left
}


def connects(board: list[list[str]], y: int, x:int, ty: int, tx: int):
    valid_moves = moves[board[y][x]]
    return (y + valid_moves[0][0], x + valid_moves[0][1]) == (ty,tx) or (y + valid_moves[1][0], x + valid_moves[1][1]) == (ty,tx)

#Checks every chain of pipes on the board.
#True: one closed loop covering all cells (solved). False: contradiction or a premature closed loop (prune). None: dk yet
def check_board(board: list[list[str]], length: int) -> bool|None:
    visited = set()

    for y in range(1,len(board) -1):
        for x in range(1,len(board[y]) -1):
            if board[y][x] in ("#",".") or (y,x) in visited: continue

            start = (y, x)
            start_neighbours = [(y + dy, x + dx) for dy, dx in moves[board[y][x]]]
            visited.add(start)
            steps = 1
            closed = False

            #Walk out from start in both directions until an open end ('.') or back to start
            for first in start_neighbours:
                prev, cur = start, first
                while True:
                    if cur == start:
                        if prev not in start_neighbours: return False  #start doesn't connect back
                        closed = True
                        break

                    c = board[cur[0]][cur[1]]
                    if c == ".": break           #open end, fine for now
                    if c == "#": return False    #pipe points into a wall

                    a, b = [(cur[0] + dy, cur[1] + dx) for dy, dx in moves[c]]
                    if prev not in (a, b): return False   #neighbour doesn't point back

                    visited.add(cur)
                    steps += 1
                    prev, cur = cur, (b if a == prev else a)

                if closed: break  #loop went all the way round, no need to walk the other way

            if closed:
                return steps == length  #full loop = solved, smaller loop = prune

    return None

def find_a_position(board: list[list[str]]) -> tuple[int|None,int|None]:
    for y in range(1,len(board) -1):
        for x in range(1,len(board[y]) -1):
            if board[y][x] == "-": return (y,x)

    return None,None

def task2(unsolved_board: list[list[str]]) -> int:
    #board = task1(board)
    length = count_non_broken(unsolved_board)

    #Progress tracking: cheap counter every call, clock checked only every 16 calls
    stats = {"nodes": 0, "max_depth": 0, "dead": 0}
    t_start = time.monotonic()
    t_last = [t_start]


    def task2_rec(board: list[list[str]], last_x: int, last_y: int, depth: int = 0):
        stats["nodes"] += 1
        if depth > stats["max_depth"]: stats["max_depth"] = depth

        #Deduce any positons for certain about board
        board = task1(board)

        #Check if I valid or cycle
        res = check_board(board, length)
        if  res == True: return board #Found solution
        if res == False:
            stats["dead"] += 1
            return None #Invalid
        #Else None we dk yet

        #Pick which to flip
        min_coords, min_list = most_constrained_cell(board)
        #print(min_list, min_coords)

        #Dead end
        if min_coords is None:
            return
        min_y, min_x = min_coords

        for c in min_list:
            new_board = [list(row) for row in board]
            new_board[min_y][min_x] = c
            result = task2_rec(new_board, min_x, min_y, depth + 1)
            if result is not None:
                return result
        return None

    #Find start point to start snake from
    start_y, start_x = find_a_position(unsolved_board)

    solved_board = task2_rec(unsolved_board,start_x,start_y)
    elapsed = time.monotonic() - t_start
    sys.stderr.write(f"\n[done in {elapsed:.1f}s] nodes={stats['nodes']:,} max_depth={stats['max_depth']} dead_ends={stats['dead']:,}\n")
    if solved_board is None:
        print("Error unable to find circuit")
        return 0


    displayBoard(solved_board)
    return printTime(solved_board)



def main():
    board = readfile("day9.txt")

    print(printTime(task1(board)))
    print(task2(board))



if __name__ == "__main__": main()