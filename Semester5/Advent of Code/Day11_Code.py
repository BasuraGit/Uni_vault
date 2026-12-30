import time

with open("Day11_Input.txt", "r", encoding="utf-8") as file:
    instructions = file.read().splitlines()

def do_sum(equation: str, acc: int):

    add1 = int(equation[0]) if equation[0] != "acc" else acc
    add2 = int(equation[2]) if equation[2] != "acc" else acc
    
    if equation[1] == "-":
        return add1 - add2
    return add1 + add2

def is_cond(condition: str, acc: int):

    cond1 = int(condition[0]) if condition[0] != "acc" else acc
    cond2 = int(condition[2]) if condition[2] != "acc" else acc

    if condition[1] == "<":
        return cond1 < cond2
    return cond1 > cond2

def execute_line(instruction: str, acc: int):
    
    _,instr = instruction.split("=")
    instr = instr.split("if")

    if len(instr) != 2: 
        [instr] = instr
        instr = instr.split()
        return do_sum(instr, acc)
    
    instr, cond = instr
    instr = instr.split()
    cond = cond.split()

    if is_cond(cond, acc):
        return do_sum(instr, acc)
    else:
        return acc

def Task1():

    acc = 2026
    for instruction in instructions:
        acc = execute_line(instruction, acc)
    print(acc)


def execute_reverse_line(instruction: str, acc: int):
    
    _,instr = instruction.split("=")
    instr = instr.split("if")
    predecessors = []

    if len(instr) != 2: 
        [instr] = instr
        instr = instr.split()
        return do_reverse_sum(instr, acc)
    
    instr, cond = instr
    instr = instr.split()
    cond = cond.split()

    return do_reverse_sum(instr, acc)

def do_reverse_sum(equation: str, acc: int):

    add1 = int(equation[0]) if equation[0] != "acc" else acc
    add2 = int(equation[2]) if equation[2] != "acc" else acc
    
    if equation[1] == "-":
        return add1 + add2
    return add1 - add2

def reverse_is_cond(condition: str, acc: int):

    cond1 = int(condition[0]) if condition[0] != "acc" else acc
    cond2 = int(condition[2]) if condition[2] != "acc" else acc

    if condition[1] == "<":
        return cond1 < cond2
    return cond1 > cond2

def Task2():

    acc = [2026]
    for instruction in instructions[::-1]:
        acc = execute_reverse_line(instruction, acc)
    print(acc)
