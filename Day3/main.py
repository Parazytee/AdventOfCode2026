import numpy as np

file = open("Day3/input", "r")

data = []
for line in file:
    data.append(list(line.strip()))
file.close()
data1 = np.array(data)


def pt1(data):
    nbCarre = 0
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            if data[i][j] == "#":
                for k in range(1, min(data.shape[0] - i, data.shape[1]-j)):
                    if data[i+k][j] == "#" and data[i][j+k] == "#" and data[i+k][j+k] == "#":
                        nbCarre += 1
    return (nbCarre)


def pt2(data):
    nbCarre = 0
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            if data[i][j] == "#":
                for x in range(i+1, data.shape[0]):
                    for y in range(j, data.shape[1]):
                        if data[x][y] == "#":
                            a = x-i
                            b = y-j
                            if (i-b >= 0) and (j+a < data.shape[1]) and (i+a-b < data.shape[0]) and (j+a+b < data.shape[1]):
                                if (data[i-b][j+a] == "#" and data[i+a-b][j+a+b] == "#"):
                                    nbCarre += 1

    return nbCarre


print(pt1(data1))
print(pt2(data1))
