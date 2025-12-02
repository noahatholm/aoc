
def readFile(filename):
    with open(filename, "r") as f:
        data = f.read()
    data = data.replace('\n','')
    data = data.split(',') 
    data = list(map(lambda x: x.split("-"),data))
    return data






def validateID1(s):
    #String rotation
    length = len(s)
    midpoint = length // 2
    if length % 2 == 1: #can't be odd length
        return True
    #print(f"L: {s[0:midpoint]} R: {s[midpoint:length]}")
    if s[0:midpoint] == s[midpoint:length]:
        return False
    return True


def validateID2(s):
    length = len(s)
    seen = set()
    seen.add(s)
    for i in range(length // 2):
        s = s[-1] + s[:-1]
        if s in seen:
            return False
        seen.add(s)
    return True
        
    

       

def task1(data):
    sum = 0
    for ids in data:
        for i in range(int(ids[0]),int(ids[1]) + 1):
            if not validateID1(str(i)):
                sum += i
                #print(i)
    return sum


def task2(data):
    sum = 0
    for ids in data:
        for i in range(int(ids[0]),int(ids[1]) + 1):
            if not validateID2(str(i)):
                sum += i
                #print(i)
    return sum



def main():
    data = readFile("data.txt")
    print(task1(data))
    print(task2(data))



if __name__ == "__main__":
    main()