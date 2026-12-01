
def readFile(filename):
    with open(filename, "r") as f:
        data = f.read()
    data = data.split('\n')
    return data


def checkroll(x, y,data,threshhold):
    directions = [(-1,1),(0,1),(1,1), (-1,0), (1,0), (-1,-1), (0,-1), (1,-1)]
    height = len(data)
    width = len(data[0])
    count = 0
    for direction in directions:
        newx = direction[0] + x
        newy = direction[1] + y
        if newx >= 0 and newx < width and newy >= 0 and newy < height:
            if data[newx][newy] == "@":
                count += 1
        if count >= threshhold:
            return False
    return True


def task1(data):
    sum = 0
    for y in range(len(data)):
        for x in range(len(data[y])):
            if data[x][y] == "@": 
                if checkroll(x,y,data,4):
                    sum += 1


    return sum

def task2(data):
    sum = 0
    removed = True
    newdata = data
    while removed:
        removed = False
        for y in range(len(data)):
            for x in range(len(data[y])):
                if data[x][y] == "@": 
                    if checkroll(x,y,data,4):
                        sum += 1
                        newdata[x] = newdata[x][:y] + "." + newdata[x][y + 1:]
                        removed = True
        data = newdata


    return sum




def main():
    dataset = readFile("data.txt")
    print(task1(dataset))
    print(task2(dataset))




if __name__ == "__main__":
    main()