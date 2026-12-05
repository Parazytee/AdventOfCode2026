# [0->2] [bksp] [4] [oct] [1->9] [/2] [*8] [*5] [9]
# im not making a parser for 9 elements, idc
import sys

sys.setrecursionlimit(6000)


memory = []

operators = [["none"], ["convert", 0, 2], ["back"], ["addDigit", 4], ["oct"], [
    "convert", 1, 9], ["divide", 2], ["multiply", 8], ["multiply", 5], ["addDigit", 9]]

# manual pruning pcq petit set d'opérations
startingOperators = [["convert", 0, 2], ["addDigit", 4], ["addDigit", 9]]
middleOperators = [["none"], ["addDigit", 4], ["oct"], [
    "divide", 2], ["multiply", 8], ["multiply", 5], ["addDigit", 9]]


def ApplyOperation(total, operation, a=None, b=None):
    match operation:
        case "addDigit":
            assert (a != None), "No digits to be added"
            return int(str(total) + str(a))
        case "multiply":
            assert (a != None), "multiplication needs a value"
            return total*a
        case "divide":
            assert (a != None), "division needs a value"
            return int(total/a)
        case "convert":
            assert (a != None and b != None), "convert needs two values"
            return int(str(total).replace(str(a), str(b)))
        case "oct":
            return (int(oct(total).replace("0o", "")))
        case "back":
            if len(str(total)) == 1:
                return 0
            return int(str(total)[:-1])
        case _:
            return total


def ApplyOpWithCap(total, cap, operation, a=None, b=None):
    preTotal = total
    newTotal = ApplyOperation(total, operation, a, b)
    if cap < newTotal:
        return preTotal
    return newTotal


def RecursiveSearch(total, cap, operators):
    if total in memory:
        return
    memory.append(total)
    for i in operators:
        RecursiveSearch(ApplyOpWithCap(total, cap, *i), cap, operators)


def pt1(startingOperators, middleOperators, operators):
    answer = []
    for step1 in startingOperators:
        for step2 in middleOperators:
            for step3 in operators:
                total = 0
                total = ApplyOperation(total, *step1)
                total = ApplyOperation(total, *step2)
                total = ApplyOperation(total, *step3)
                if total not in answer:
                    answer.append(total)

    return sum(answer)


def pt2(operators, cap):
    RecursiveSearch(0, cap, operators)
    return sum(memory)


print(pt2(operators, 9999))
