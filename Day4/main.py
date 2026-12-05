import numpy as np

file = open("Day4/input", "r")

data = []
data2 = []
for line in file:
    data.append(list(line.strip()))
    data2 += list(line.strip())
file.close()


def CompareSubstrings(data):
    for i in range(len(data)):
        substring = data[0:i+1]
        for j in range(len(data)):
            if (data[j] != substring[j % len(substring)]):
                if substring[j % len(substring)] == "?":
                    substring[j % len(substring)] = data[j]
                else:
                    if data[j] != "?":
                        break
            if j == len(data)-1:
                return len(substring)

    return len(substring)


def pt1(data):
    operation = 0
    for i in data:
        operation += CompareSubstrings(i)
    print(operation)


def pt2(data):
    print(CompareSubstrings(data))

pt1(data)
pt2(data2)
