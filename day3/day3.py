# 
grid = []
with open("3i.txt") as file:
    for line in file:
        grid.append(line.strip())
trees = 0
squares = 0
def print_coord(text, x, y):
    print(text + "(" + str(x) + "," + str(y) + ")")

for row in range(len(grid)):
    for col in range(len(grid[row])):
        if grid[row][col] == '#':
            # print_coord("tree at ", col, row)
            trees += 1
            right = col + 1 # col
            bottom = row + 1 # row
            while (right < len(grid[row])) and (bottom < len(grid)):
                if (grid[bottom][col] == '#') and (grid[row][right] == '#') and (grid[bottom][right] == '#'):
                    squares += 1
                    # newgrid = grid
                    # newgrid[row][col] = 'X'
                    # newgrid[row][bottom] = 'X'
                    # newgrid[right][col] = 'X'
                    # newgrid[right][bottom] = 'X'
                    # print(newgrid)
                # else:
                    # print_coord("no tree ", right, bottom)
                
                
                right += 1
                bottom += 1
            # print("")
        # print(grid[row][col] + str(row) + "," + str(col))
print("part one trees: " + str(trees))
print("part one squares: " + str(squares))

trees = 0
squares = 0

for y0 in range(len(grid)): # row
    for x0 in range(len(grid[y0])): # col
        if grid[y0][x0] == '#':
            trees += 1
            y1 = y0 
            x1 = x0 + 1
            while (y1 < len(grid)):  
                x1 = 0
                while(x1 < len(grid[y1])):
                    # print_coord("new col: ", x1, y1)
                    if grid[y1][x1] == '#':
                        print("another tree found")
                        print_coord("0: ", x0, y0)
                        print_coord("1: ", x1, y1)
                        
                        rx = x1 - x0
                        ry = y1 - y0
                        print_coord("transformation: ", rx, ry)
                        if x0 > x1:
                            x3 = x1 + ry
                            y3 = y1 - rx
                            x2 = x0 + ry
                            y2 = y0 - rx
                        elif x0 < x1:
                            x3 = x1 - ry
                            y3 = y1 + rx
                            x2 = x0 - ry                            
                            y2 = y0 + rx
                        else:
                            x1 += 1
                            print("x0 = x1")
                            continue
                        print_coord("2: ", x2, y2)
                        print_coord("3: ", x3, y3)
                        if  x2 < 0 or y2 < 0 or x3 < 0 or y2 < 0:
                            x1 += 1
                            continue
                        maxX = len(grid[y0])
                        maxY = len(grid)
                        if  x2 > maxX or y2 > maxY or x3 > maxX or y2 > maxY:
                            x1 += 1
                            continue
                        if grid[y2][x2] == '#' and grid[y3][x3] == '#':
                            squares += 1

                    x1 += 1
                y1 += 1

print("\npart two trees: " + str(trees))
print("part two squares: " + str(squares))