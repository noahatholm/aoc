def readfile(filename: str) -> str:
    with open(filename) as f:
        return f.read().strip("\n")



def task1(brackets: str) -> int:
    count = 0 
    for b in brackets:
        if b == "(": count+=1
        else: count-=1

    return count


def task2(brackets: str) -> int|None:
    count = 0
    for i, b in enumerate(brackets):
        if b == "(": count+=1
        else: count-=1
        if count < 0: return i +1
    return None

def main():
    brackets = readfile("day1.txt")
    print(task1(brackets))
    print(task2(brackets))

if __name__ == "__main__": main()