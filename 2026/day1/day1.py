from collections import defaultdict,Counter
from math import prod


def readfile(filename: str) -> list[int]:
    with open(filename) as f:
        return [int(line) for line in f.read().split("\n")]



def task(data: list[int], task2: bool = False) -> int:
    #Forgot about Counter until after I had done so used it in the one line version 
    count: defaultdict[int, int] = defaultdict(int)
    
    for d in data:
        count[d]+=1
    
    
    top_3 = sorted(count.items(), key= lambda i: i[1],reverse=not task2)[:3]

    v = 1
    
    for n in top_3:
        v *= n[0]
        
    return v

def task_oneliner(data: list[int], task2: bool = False) -> int:
    return(prod(k for k, _ in (Counter(data).most_common()[-3 if task2 else 0: None if task2 else 3]))) #One char shorter
    #return(prod(k for k, _ in sorted(Counter(data).items(), key= lambda i: i[1],reverse=not task2)[:3]))



 


def main():
    data = readfile("day1.txt")
    
    print(task(data))
    print(task(data,True))
    
    
    print(task_oneliner(data))
    print(task_oneliner(data,True))
    
    

    

if __name__=="__main__":
    main()