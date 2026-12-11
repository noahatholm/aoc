from dataclasses import dataclass
from operator import add, sub, lt, gt
from collections.abc import Callable
from z3 import Solver, Int, If, sat

opp_str = {add: "+", sub: "-", lt: "<", gt: ">"}
str_opp = {"+": add, "-": sub, "<": lt, ">": gt}
opposite_opp: dict[Callable[[int,int],int], Callable[[int,int],int]] = {add:sub, sub:add}

@dataclass
class Instruction:
    opperation: Callable[[int, int], int] #Add|Sub
    arg1: int|str
    arg2: int|str
    condition: Callable[[int, int], bool] | None # lt | gt | None
    condition_arg: int | None

    

    def __str__(self) -> str:
        return f"acc = {self.arg1} {opp_str[self.opperation]} {self.arg2}" + (f" if acc {opp_str[self.condition]} {self.condition_arg}" if self.condition is not None else "")

    def __init__(self, line:str):
        splitted = line.split(" ")
        self.arg1 = int(splitted[2]) if splitted[2] != "acc" else splitted[2]
        self.arg2 = int(splitted[4]) if splitted[4] != "acc" else splitted[4]
        self.opperation = str_opp[splitted[3]]

        if len(splitted) == 9:
            self.condition = str_opp[splitted[7]]
            self.condition_arg = int(splitted[8])
        else:
            self.condition, self.condition_arg = None,None

    def process(self, acc:int) -> int:
        arg1_sub = acc if self.arg1 == "acc" else self.arg1
        arg2_sub = acc if self.arg2 == "acc" else self.arg2

        new_val = self.opperation(arg1_sub,arg2_sub)
        return new_val if self.condition is not None and self.condition(acc, self.condition_arg) or self.condition is None else acc



def readfile(filename: str = "day11.txt") -> list[Instruction]:
    with open(filename) as f:
        return [Instruction(i) for i in f.read().strip("\n").splitlines()]


def task1(instructions: list[Instruction]) -> int:
    acc = 2026
    for i in instructions:
        acc = i.process(acc)
    return acc
    
#I tried but the number of answers is too large gonna need to count intervals
def task2_z3(instructions: list[Instruction]) -> int:
    s = Solver()
    start_acc = Int('start_acc')
    acc = start_acc

    for i,instruction in enumerate(instructions):
        acc_next = Int("acc_"+str(i))
        arg1_sub = acc if instruction.arg1 == "acc" else instruction.arg1
        arg2_sub = acc if instruction.arg2 == "acc" else instruction.arg2

        if instruction.condition is None:
            s.add(acc_next == instruction.opperation(arg1_sub,arg2_sub))
        else:
            s.add(acc_next == If(instruction.condition(acc,instruction.condition_arg),instruction.opperation(arg1_sub,arg2_sub), acc))

        acc = acc_next

    #Add final state
    s.add(acc == 2026)

    #collect answers
    answers = []
    while s.check() == sat:
        model = s.model()
        ans = model[start_acc].as_long()
        answers.append(ans)

        #Make sure it can pick same answer next time
        s.add(start_acc != ans)
        print(f"Answers collected: {len(answers)}")

    return len(answers)

Interval = tuple[int,int]

def merge(intervals: list[Interval]) -> list[Interval]:
    if not intervals:return []

    intervals.sort()
    merged = [intervals[0]]
    for l, h in intervals[1:]:
        if l <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1],h))
        else: merged.append((l,h))
    return merged


def task2(instructions: list[Instruction]) -> int:
    target = 2026
    intervals: list[Interval] = [(2026,2026)]

    for instruction in instructions[::-1]:
        next_intervals: list[Interval] = []
        for i, (l,h) in enumerate(intervals):
            if instruction.opperation == add:
                c = instruction.arg1 if instruction.arg2 == "acc" else instruction.arg2
                inv_l, inv_h = l - c, h - c
            elif instruction.arg1 == "acc":
                inv_l, inv_h = l + instruction.arg2, h + instruction.arg2
            elif instruction.arg2 == "acc":
                inv_l, inv_h = instruction.arg1 - h, instruction.arg1 - l
            else:
                raise RuntimeError("this should never happen")

            #Apply clipping if conditional, otherwise just keep the inverted interval
            if instruction.condition is None:
                next_intervals.append((inv_l, inv_h))
            else:
                T = instruction.condition_arg
                if instruction.condition == lt:
                    taken = (inv_l, min(inv_h, T - 1))
                    skipped = (max(l, T), h)
                elif instruction.condition == gt:
                    taken = (max(inv_l, T + 1), inv_h)
                    skipped = (l, min(h, T))
                else:
                    raise RuntimeError(f"unexpected condition opp")

                if taken[0] <= taken[1]:
                    next_intervals.append(taken)
                if skipped[0] <= skipped[1]:
                    next_intervals.append(skipped)
        intervals = merge(next_intervals)
    return sum(h - l + 1 for l, h in intervals)

def main():
    data = readfile("day11.txt")
    print("Task 1:", task1(data))
    print("Task 2:", task2(data))


if __name__ == "__main__":
    main()
