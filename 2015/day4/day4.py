import hashlib



def readfile(filename: str = "day4.txt") -> str:
    with open(filename) as f:
        return f.read().strip("\n")


def task1(data: str) -> int:
    hash = "12345"
    i = 0
    while hash[0:5] != "00000":
        hash = hashlib.md5((data + str(i)).encode("utf-8")).hexdigest()
        i+=1
    return i-1

def task2(data):
    hash = "123456"
    i = 0
    while hash[0:6] != "000000":
        hash = hashlib.md5((data + str(i)).encode("utf-8")).hexdigest()
        i+=1
    return i-1


def main():
    data = readfile("day4.txt")
    print("Task 1:", task1(data))
    print("Task 2:", task2(data))


if __name__ == "__main__":
    main()
