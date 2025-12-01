
def readFile(filename):
    with open(filename, "r") as f:
        data = f.read()
    data = data.split('\n') 
    return data


def task1(data):
    position = 50
    zero_count = 0
    for movement in data:
        direction = movement[0]
        amount = int(movement[1:])
        if direction == "L":
            amount = amount * -1 
        position = (position + amount) % 100
        #print(position)
        if position == 0:
            zero_count += 1

    return zero_count

def task2(data):
    position = 50
    zero_count = 0
    for movement in data:
        direction = movement[0]
        amount = int(movement[1:])
        #print(amount)
        if direction == "L":
            amount = amount * -1
        
        new_pos = (position + amount)
        if new_pos > 0:
            zero_count += new_pos // 100
        elif new_pos == 0:
            zero_count += 1
        else:
            zero_count += ((100 - position) % 100 + abs(amount)) // 100
        position = new_pos % 100



        

    return zero_count



def main():
    data = readFile("data.txt")
    print(task1(data))
    print(task2(data))

if __name__ == "__main__":
    main()