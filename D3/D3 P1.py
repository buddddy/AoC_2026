from itertools import combinations

grid = []
counter = 0

""" Splits each character from each line and stores it in a list of lists
    - list(line.strip()) creates a list for each line in the file
    - strip() splits each line into characters """

with open('D3/D3 input.txt', 'r') as file:
    for line in file:
        if line.strip():
            grid.append(list(line.strip()))

    #List comprehension version.
    #grid = [list(line.strip()) for line in file]


for y, line in enumerate(grid):
    points = []

    for x, n in enumerate(line):
        if n == '#':
            points.append(x)

    if points:
        for pair in combinations(points, 2):
            first = pair[0]
            second = pair[1]
            difference = second - first
            if len(grid) - 1 >= y + difference:
                if grid[y][first] == '#' and grid[y][second] == '#' and grid[y + difference][first] == '#' and grid[y + difference][second] == '#':
                    counter += 1

print(counter)




#in a line find '#'. if a line has one, find the next one. When found, calculate distance and find the next tag, and then find the last corner the same distance away.

#

#x, y                       x2, y                   x3, y
#x, y2 = x2 - x             x2, y2 = x2 - x         x3, y2 = x3 - x OR x3 - x2

#0, 0            0, 4            x1, y1 - x2, y1 = d    if x1,y1 & x2, y2 &


