
def readfile(filename:str = "day5.txt") -> list[tuple[str,str|int]]:
    with open(filename) as f:
        return [format_button(b) for b in f.read().strip().split(" ")]

def format_button(button: str) -> tuple: #Kinad redundant but helps make my task1 code cleaner
    if button[1] == "*": return ("*", int(button[2:-1]))  #Format *
    elif button[1] == "/": return ("/", int(button[2:-1])) #Format /
    elif button[2:4] == "->": return ("->", button[1], button[4])
    elif button[1:-1] == "bksp" or button[1:-1] == "oct": return (button[1:-1],0)
    return ("+",(button[1:-1])) #Doesn't need to int

def apply_opp(value: str, b: tuple[str,int|str]) -> str:
    if b[0] == "+":
        if value == "0": value = str(b[1]) #Len of value should never be 0
        else: value+= b[1]
    elif b[0] == "*":
        value= str(int(value) * b[1])
    elif b[0] == "/":
        value= str(int(value) // b[1])
    elif b[0] == "->":
        value = value.replace(b[1],b[2])
    elif b[0] == "oct":
        value = oct(int(value))[2:] #I love python
    elif b[0] == "bksp":
        if len(value) == 1 or value == "0": value="0"
        else: value = value[:-1]
    else:
        print("Parsing error")
    return value


#Naive Approach
#Can optimise with same method as two but got house christmas dinner so not today
def task1(buttons: list[tuple[str,str|int]]) -> int:
    unique = set()
    for b1 in buttons:
        for b2 in buttons:
            for b3 in buttons:
                p = [b1,b2,b3]
                value = "0"
                for b in p:
                    value = apply_opp(value,b)
                    unique.add(int(value))


    return sum(unique)



#Realised problem can be treated like a graph from 0
def task2(buttons: list[tuple[str,str|int]]) -> int:
    def task2_rec(value: str) -> None:
        for o in buttons:
            new_val = (apply_opp(value,o))
            if len(new_val) > 4:
                continue
            if int(new_val) not in visited:
                visited.add(int(new_val))
                task2_rec(new_val)


    visited = set()

    task2_rec("0")
    


    print(sum(visited))

        

        

        




def main():
    import sys
    sys.setrecursionlimit(10000)
    buttons = readfile("day5.txt")
    print(task1(buttons))
    print(task2(buttons))


if __name__ == "__main__":
    main()