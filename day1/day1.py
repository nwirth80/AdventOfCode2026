thisdict = {}

with open("input.txt") as f:
    for l in f:
        num = str(int(l))
        if thisdict.get(num) == None:
            thisdict[num] = 1
        else:
            thisdict[num] += 1


firstMax = [-1, -1]
secondMax = [-2, -2]
thirdMax = [-3, -3]

def sortMax(id, newMax):
    global firstMax, secondMax, thirdMax
    if newMax > firstMax[1]:
        thirdMax = secondMax
        secondMax = firstMax
        firstMax = [id, newMax]
    elif newMax > secondMax[1]:
        thirdMax = secondMax
        secondMax = [id, newMax]
    else:
        thirdMax = [id, newMax]



for id, count in thisdict.items():  
    if count > thirdMax[1]:
        sortMax(id, count)

print(firstMax, secondMax, thirdMax)
print(int(firstMax[0]) * int(secondMax[0]) * int(thirdMax[0]))

firstMin = thirdMax
secondMin = secondMax
thirdMin = firstMax

def sortMin(id, newMin):
    global firstMin, secondMin, thirdMin
    if newMin < firstMin[1]:
        thirdMin = secondMin
        secondMin = firstMin
        firstMin = [id, newMin]
    elif newMin < secondMin[1]:
        thirdMin = secondMin
        secondMin = [id, newMin]
    else:
        thirdMin = [id, newMin]

for id, count in thisdict.items():  
    if count < thirdMin[1]:
        sortMin(id, count)

print(firstMin, secondMin, thirdMin)
print(int(firstMin[0]) * int(secondMin[0]) * int(thirdMin[0]))









