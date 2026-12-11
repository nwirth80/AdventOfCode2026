from collections import Counter


colors = {"r" : 6,
       "o" : 5,
       "y" : 4,
       "g" : 3,
       "b" : 2,
       "v" : 1}

with open('2i.txt') as f:
    currWay = "r"
    # print("initial " + currWay)
    count = 0
    while nextWay := f.read(1):
        
        add = colors[currWay] - colors[nextWay] 
        if add > 0:
            count += add
            # print("distance " + str(add) + " to next " + nextWay)
        else:
            count += 6 + add
            # print("distance " + str(6 + add) + " to next " + nextWay)

        
        currWay = nextWay
    print("Initial Distance: " + str(count))

with open('2i.txt') as file:
    order = ['r', 'v', 'b', 'g', 'y', 'o']
    currWay = "r"
    total = 0
    instructions = file.read()
    counts = Counter(instructions)
    print(counts)
    for letter in order:
        while counts[letter] > 0:
            total += 6
            print("jumping 6 to " + letter + " total: " + str(total))
            counts[letter] -= 1
        print("done with " + letter + " total: " + str(total) + "\n")
        
        if +counts:
            print(counts)
            total -= 1
        else:
            break        
    print(total)
        
   

        



        