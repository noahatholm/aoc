import math

def readfile(filename: str) -> dict[str,str|int]:
    data = {}
    with open(filename) as f:
        for l in f:
            l_split = l.strip("\n").split(": ")
            data[l_split[0]] = l_split[1]
    return data


def task1(password: str,start: int ,length: int) -> str:
    l, r = 0,0
    i = 0
    while len(password) < start + length:
        password += password[l:r+1][::-1]
        l += 1
        r += 2

    return password[start-1:start+length-1]


#Solves for x
#For an index returns which step it was added in
def calc_step(start_len: int, index: int) -> int:
    if index < start_len:
        return 0

    a, b, c = 0.5, 0.5, start_len - 1
    disc = b*b - 4*a*(c - index)
    return math.ceil((-b + math.sqrt(disc)) / (2*a))

#Solves for y
def length_after_step(start_len: int, step:int) -> int:
    a,b,c = 0.5, 0.5, start_len- 1
    return a * step**2 + b * step + c

#Can't brute force anymore :/
def task2(password: str,start: int ,length: int) -> str:
    final = ""
    n = len(password)
    for i in range(length):
        index = start-1 + i
        while index >= n:
            step = calc_step(n, index)
            step_end = length_after_step(n,step)
            index = (step -1) + step_end - index

            #print(f"Index: {index} was added in step{step} which started at {step_start} and finished at {step_end}, Its position was {prev_index_pos}")

            step = calc_step(n, index)
        final += password[int(index)]
    return final

def main():
    from time import perf_counter

    t=perf_counter()
    data = readfile("day8.txt")
    parse_time = perf_counter() -t

    t=perf_counter()
    print(task1(data["Seed"],int(data["Password start"]), int(data["Password length"])))
    task1_t = perf_counter() -t

    t= perf_counter()
    task2(data["Seed"], int(data["Password start"]), int(data["Password length"]))
    task1_improved = perf_counter() -t

    t = perf_counter()
    print(task2(data["Seed"],100000000000000 + int(data["Password start"]), int(data["Password length"])))
    task2_t = perf_counter() -t

    #for the start size of task1 task1 and task2 run about the same however as start increases task2 method is much faster than task1
    print(f"File Parse Time: {parse_time:.6f}s Task1 Basic: {task1_t:.6f}s Task1 work backwards: {task1_improved:.6f}s Task2 work backwards: {task2_t:.6f}s")


if __name__ == "__main__":
    main()