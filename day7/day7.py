def readfile(filename):
    with open(filename, "r") as f:
        data = f.read()
    data = data.split("\n")
    return data




def task1(data):
    beams = [0] * len(data[0])
    beams[data[0].index("S")] = 1
    sum = 0
    for line in data[1:]:
        new_beams = beams
        for i, c in enumerate(line):
            if c == "^" and beams[i] == 1:
                new_beams[i-1] = 1
                new_beams[i] = 0
                new_beams[i + 1] = 1
                sum += 1
        beams = new_beams
    return sum
        

def task2(data):
    possible_beams = [0] * len(data[0])
    possible_beams[data[0].index("S")] = 1
    for line in data[1:]:
        new_beams = [0] * len(data[0])
        for i, c in enumerate(line):
            if c == "^":
                new_beams[i-1] += possible_beams[i]
                new_beams[i+1] += possible_beams[i]
            else:
                new_beams[i] += possible_beams[i]
        possible_beams=new_beams.copy()
    print(possible_beams)
    return sum(possible_beams)





def main():
    dataset = readfile("data.txt")
    print(task1(dataset))
    print(task2(dataset))




if __name__ == "__main__":
    main()
