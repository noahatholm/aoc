
def read_file(filename: str = "day4.txt") -> list[str]:
    with open(filename) as f:
        return f.read().split("\n")



def is_repeating_pattern(s: str, n: int) -> bool:
    # Store the resolved pattern characters (None means still a wildcard)
    pattern = [None] * n

    for i, char in enumerate(s):
        if char == "?":
            continue

        pattern_index = i % n

        #First non-wildcard seen at this position sets the expected character
        if pattern[pattern_index] is None:
            pattern[pattern_index] = char
        #Additional repitions must match the set character
        elif char != pattern[pattern_index]:
            return False

    return True


def task1(barcodes: list[str]) -> int:
    total = 0

    for barcode in barcodes:
        for i in range(1,len(barcode) + 1):
            if is_repeating_pattern(barcode,i):
                total+= i
                break

    return total


def task2(barcodes: list[str]) -> str:
    s = ""
    for b in barcodes:
        s+= b

    return s

def main():
    data = read_file()
    print(task1(data))
    print(task1([task2(data)]))



if __name__ == "__main__":
    main()