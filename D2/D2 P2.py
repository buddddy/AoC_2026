#Counter counts each element in a given list
from collections import Counter
waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
distance = 0
program = []

with open('D2/D2 input.txt', 'r') as file:
    program = list(file.read().strip())

counted = Counter(program)


passes = (len(counted) - 1) * 5 - (len(waypoints) - len(counted))
duplicates = ((counted[waypoints[0]] + counted[waypoints[5]] + counted[waypoints[4]] + counted[waypoints[3]] + counted[waypoints[2]] + counted[waypoints[1]]) - (len(counted) - 1)) * 6
distance = passes + duplicates

print(distance)


"""
Always starts at r

 - change to next waypoint = +5
 - the same waypoint = +6

r v g yyy oooo

6 + 5 + 4 + 5 + 6 + 6 + 5 + 6 + 6 + 6 = 55

((1 + 1 + 0 + 1 + 3 + 4) - (length of waypoints - 1)) * 6

v b g yyy oooo

5 + 5 + 5 + 5 + 6 + 6 + 5 + 6 + 6 + 6 = 55


Every pass between the waypoints = 5, therefore max index of count * 5.
However, some waypoints could be missing.

The smaller the length of the count the less passes there are. For every length of count - 1 the total decreases by 6.


((length of count - 1) * 5) - (waypoints length(6) - length of count)

r o y g b v     len=6
5 + 5 + 5 + 5 + 5 = 25

r v g y o       len=5
5 + 4 + 5 + 5 = 19

r v y o         len=4
5 + 3 + 5 = 13

Doesn't matter if program contains r because we always start at r, no matter the combination, the sum of the passes
    will be the same.

r v g y o       len=5
5 + 4 + 5 + 5 = 19

v b g y o       len=5
5 + 4 + 5 + 5 = 19

"""
