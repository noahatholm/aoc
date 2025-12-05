
def readFile(filename):
    with open(filename, "r") as f:
        data = f.read()
    data = data.split('\n')
    return data




def task1(ranges, ingredients):
    return ranges


def main():
    ranges, ingredients = readFile("data.txt")



if __name__ == "__main__":
    main()