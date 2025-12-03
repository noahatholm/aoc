

def readFile(filename):
    with open(filename, "r") as f:
        data = f.read()
    data = data.split('\n') 
    return data


def task1(data):
    sum = 0
    for bank in data:
        b1 = 0
        b2 = 0
        for battery, joltage in enumerate(bank):
            joltage = int(joltage)
            if joltage > b1 and battery < len(bank) - 1:
                b1 = joltage
                b2 = 0
            elif joltage > b2:
                b2 = joltage

        #print(f"B1: {b1} B2 {b2}")
        sum += (10 * b1) + b2
    return sum

def task2recursive(string,length):
    if length == 0:
        return ""
    maximum= max(string[:len(string) - length + 1])
    position = string.index(maximum)
    return str(maximum) + task2recursive(string[position + 1:],length - 1) 

def task2(data):
    sum = 0
    for bank in data:
        intbank = [int(c) for c in bank]
        sum += int(task2recursive(intbank,12))
    return sum





def main():
    dataset = readFile("data.txt")
    #print(task1(dataset))
    print(task2(dataset)) #task 1 can also be done using the recursive function actually







if __name__ == "__main__":
    main()