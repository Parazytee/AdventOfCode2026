
def TravelToWaypoint(symbol, currentPosition):
    newPosition = 0
    match symbol:
        case "r":
            newPosition = 0
        case "o":
            newPosition = 1
        case "y":
            newPosition = 2
        case "g":
            newPosition = 3
        case "b":
            newPosition = 4
        case "v":
            newPosition = 5

    deplacement = (newPosition - currentPosition) % 6
    if deplacement == 0:
        deplacement = 6

    return [newPosition, deplacement]


def pt1(data):

    distance = 0
    position = 0
    while data:
        out = TravelToWaypoint(data.pop(0), position)
        position = out[0]
        distance += out[1]
    return (distance)


def pt2(data):
    return 6*(len(data))-5


file = open("Day2/input.txt", "r")
data = list(file.read())
data.pop(-1)  # laisse un /n a la fin sinon
print(pt2(data))
