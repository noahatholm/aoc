def readfile(filename: str = "day5.txt"):
    with open(filename) as f:
        return f.read().split("\n")

vowels = {"a","e","i","o","u"}
banned = {"ab", "cd", "pq", "xy"}

def task1(data: list[str]) -> int:
    count = 0
    for word in data:
        double = False
        naughty = False
        vowel_count = 1 if word[0] in vowels else 0
        for i in range(1,len(word)):
            if word[i] in vowels: vowel_count +=1 
            if word[i] == word[i-1]: double = True
            if word[i-1] + word[i] in banned: naughty = True
        if vowel_count >= 3 and double and not naughty: count += 1 

    return count


def task2(data: list[str]) -> int:
    count = 0
    for word in data:
        seen = set()
        dupe_pair = False
        palindrome_triple = False
        for i in range(2,len(word)):
            if word[i-1] + word[i] in seen: dupe_pair = True
            if word[i-2] == word[i]: palindrome_triple = True
            seen.add(word[i-2]+word[i-1])
        if dupe_pair and palindrome_triple: count+=1
    return count

def main():
    data = readfile("day5.txt")
    print("Task 1:", task1(data))
    print("Task 2:", task2(data))


if __name__ == "__main__":
    main()
