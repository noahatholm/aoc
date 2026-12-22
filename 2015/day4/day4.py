from _md5 import md5
import hashlib
import sys
from threading import Lock
from concurrent.futures import ThreadPoolExecutor

if sys._is_gil_enabled(): print("GIL enabled to benefit from system level threads run a python version without GIL: \nuv run --no-project --isolated --python 3.15t day4.py")

class ITC:
    def __init__(self):
        self.value: int | None = None
        self.mutex = Lock()

    def submit(self,iterations:int):
        with self.mutex:
            if self.value is None or iterations < self.value:
                self.value = iterations

def readfile(filename: str = "day4.txt") -> str:
    with open(filename) as f:
        return f.read().strip("\n")


def task1(data: str) -> int:
    hash = "12345"
    i = 0
    prefix = data.encode()

    while hash[0:5] != "00000":
        hash = md5(prefix + b"%d" % i).hexdigest()
        i+=1
    return i-1


def task2(data,*, start: int = 0, step: int = 1, iteration_counter: ITC = None) -> int:
    hash = "123456"
    i = 0
    current = start
    max_iterations = float("inf")
    prefix = data.encode()
    while hash[0:6] != "000000" and i < max_iterations:
        if iteration_counter is not None and iteration_counter.value is not None: max_iterations = iteration_counter.value

        hash = md5(prefix + b"%d" % current).hexdigest()
        current+=step
        i+=1
    if hash[0:6] == "000000": 
        if iteration_counter is not None: iteration_counter.submit(i)
        return current-step
    else: return float("inf")

def task2_concurrent(data: int,threads:int) -> int:
    with ThreadPoolExecutor(max_workers=threads) as pool:
        iteration_counter = ITC()
        futures = [
            pool.submit(task2, data, start=start, step=threads, iteration_counter=iteration_counter)
            for start in range(threads)
        ]
        results = [f.result() for f in futures]
        return min(results)



def main():
    threads = 16
    from time import perf_counter

    t = perf_counter()
    data = readfile("day4.txt")
    parse_time = perf_counter() - t

    t = perf_counter()
    print("Task 1:", task1(data))
    task1_t = perf_counter() - t

    t = perf_counter()
    print("Task 2:", task2(data))

    task2_t = perf_counter() - t

    t = perf_counter()
    print(f"Task 2 Concurrent {threads} Threads:", task2_concurrent(data,threads))
    task2_c_t = perf_counter() - t

    print(f"File Parse Time: {parse_time:.4f}s Task1: {task1_t:.4f}s Task2: {task2_t:.4f}s Task2 Concurrent (Threads={threads}): {task2_c_t:.4f}s")


if __name__ == "__main__":
    main()
