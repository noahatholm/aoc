

class Box: 
    def __init__(self,x,y,z):
        self.x = x
        self.y = y
        self.z = z

    def __str__(self):
        return f"({self.x},{self.y},{self.z})"

    def distance(self, b):
        return ((self.x - b.x)**2 + (self.y - b.y)**2 + (self.z - b.z)**2) ** 0.5



def readfile(filename):
    with open(filename, "r") as f:
        data = f.read()
    data = data.split("\n")
    boxes = []
    for d in data:
        coordinates = d.split(",")
        boxes.append(Box(int(coordinates[0]),int(coordinates[1]),int(coordinates[2])))
    return boxes


def find_edges(boxes):
    length = len(boxes)
    pairs = []
    for i in range(length):
        for j in range(i+1, length):
            pairs.append((boxes[i], boxes[j]))
    return sorted(pairs, key=lambda e: e[0].distance(e[1]))





def task1(boxes):
    def get_connected(edge):
        if edge in seen: return []
        seen.append(edge)

        connected = set([*edge])

        for c in connections:
            b1, b2 = c[0], c[1]
            if b1 in connected or b2 in connected: 
                connected.update(get_connected(c))

        return connected
    connections = find_edges(boxes)[:1000]
    seen = []
    circuits = sorted([len(get_connected(c)) for c in connections])[-3:]
    return circuits[0] * circuits[1] * circuits[2]


def task2(boxes):
    connections = find_edges(boxes)
    unvisited = set(boxes)
    i = 0
    while(len(unvisited) > 0):
        if connections[i][0] in unvisited:
            unvisited.remove(connections[i][0])
        if connections[i][1] in unvisited:
            unvisited.remove(connections[i][1])
        i+=1
    return connections[i-1][0].x * connections[i-1][1].x


def main():
    circuit_boxes = readfile("data.txt")
    #print(Box.distance(circuit_boxes[0],circuit_boxes[1]))
    print(task1(circuit_boxes))
    print(task2(circuit_boxes))



if __name__ == "__main__":
    main()