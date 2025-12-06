import re


def read_task1(filename):
    with open(filename, "r") as f:
        data = f.read()
    data = data.split("\n")
    for i in range(len(data)):
        data[i] = data[i].split(" ")
    data = [[x for x in row if x != ""] for row in data]
    operators = data[-1]
    data = list(map(list, zip(*data[:-1])))
    if len(operators)!= len(data):
        print("Ts should not have happened")
    return (data, operators)






def read_task2(filename):
    with open(filename, "r") as f:
        data = f.read()
    
    data = data.split("\n")
    operators = data[-1]
    operators = re.findall(r"[+\-*/]\s*", operators)
    #print(operators)
    data = data[:-1]

    split_data = []
    for d in data:
        inner = []
        pointer = 0
        for i in range(len(operators) -1):
            inner.append(d[pointer:pointer + (len(operators[i]) -1)])
            pointer += len(operators[i])
        inner.append(d[pointer:])
        split_data.append(inner)

    
    
    #print(split_data)

    
    rotated_data = list(map(list, zip(*split_data)))



    #print(rotated_data)

    


    rotated = []
    for i in range(len(rotated_data)):
        rotated_inner = []
        for j in range(len(rotated_data[i][0])-1,-1,-1): #all should be same length:
            number = ""
            for k in range(len(rotated_data[i])):
                number += rotated_data[i][k][j]
            rotated_inner.append(number)
        rotated.append(rotated_inner)

    #print(rotated)

    return rotated,operators
    


          


    

    #return (data, operators)

def evaluate(data,operators):
    sum = 0
    for i in range(len(data)):
        equation = ""
        for j in range(len(data[i]) -1 ):
            equation += data[i][j]
            equation += " " + operators[i] + " "
        equation += data[i][-1]
        #print(equation)
        #print(eval(equation))
        sum += eval(equation)
    return sum







def main():
    #values , operators = read_task1("data.txt")
    #print(values)
    #print(operators)
    #print(evaluate(values,operators))
    values, operators = (read_task2("data.txt"))
    print(evaluate(values,operators))



if __name__ == "__main__":
    main()