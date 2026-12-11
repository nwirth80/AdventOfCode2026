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
# print("trees: " + str(trees))
print("part one squares: " + str(squares))
    