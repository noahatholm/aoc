from collections import Counter

def readfile(filename: str)-> str:
    with open(filename) as f:
        return f.read().strip("\n")

#This can be replaced with a single modulus expression tbf but this is better optimised if the constraints change like different costs associated
def construct_postion_map(repeating_phrase: str = "roygbv") -> dict[tuple[str,str],int]:
    shifted_phrase = repeating_phrase[1:] + repeating_phrase[0]
    
    map: dict[tuple[str,str],int] = {}

    for c in repeating_phrase:
        for j, g in enumerate(shifted_phrase):
            map[(c,g)] = j + 1
        shifted_phrase = shifted_phrase[1:] + shifted_phrase[0]
    print(len(map))

    return map
            

#O(n)
def task1(program: str, repeated_phrase: str = "roygbv") -> int:
    transitions = construct_postion_map(repeated_phrase)
    total_distance=0
    last = "r"

    for c in program:
        total_distance += transitions[(last,c)]
        last = c
    
    return total_distance



#O(n log n)
def task2(program: str,repeated_phrase: str = "roygbv") -> str:
    shifted_phrase = repeated_phrase[1:] + repeated_phrase[0]
    rank = {char: i for i, char in enumerate(shifted_phrase)}
    return "".join((sorted(list(program), key=lambda c: rank[c],reverse=True)))

#O(n)
#Yes i know u could actually compute the distance here and prob halves the time but its still O(n)
def task2_improved(program:str, repeated_phrase: str = "roygbv") -> str:
    new_prog = ""
    count = Counter(program)

    for c in (repeated_phrase[1:] + repeated_phrase[0])[::-1]:
        new_prog += count[c] * c

    return new_prog



def main():
    program = readfile("day2.txt")
    print(task1(program))

    print(task1(task2(program)))
    print(task1(task2_improved(program)))


if __name__ == "__main__":
    main()