
def readFile(filename):
    with open(filename, "r") as f:
        data = f.read()
    data = data.split('\n\n')
    ranges = data[0]
    ranges = ranges.split("\n")
    ranges =  list(map(lambda x: x.split("-"),ranges))
    ranges = [[int(x) for x in row] for row in ranges]

    ingredients = data[1]
    ingredients = ingredients.split("\n")
    ingredients = list(map(int, ingredients))
    return (ranges,ingredients)




def task1(ranges, ingredients):
    sorted_range = sorted(ranges, key = lambda x: x[0])
    #print(sorted_range)
    sum = 0
    for ingredient in ingredients:
        i = 0
        ingredient = int(ingredient)
        for range_i in ranges:
            if range_i[0] <= ingredient <= range_i[1]:
                sum+=1
                break
            
    return sum

def task2(ranges):
    sum = 0
    pointer = 0
    sorted_range = sorted(ranges, key = lambda x: x[0])
    for range_i in sorted_range:
        if range_i[0] > pointer:
            sum += (range_i[1] - range_i[0]) + 1
        elif range_i[1] > pointer:
            sum += (range_i[1] - pointer) 
        pointer = max([range_i[1],pointer])
    return sum


def main():
    ranges, ingredients = readFile("data.txt")
    print(task1(ranges,ingredients))
    print(task2(ranges))



if __name__ == "__main__":
    main()