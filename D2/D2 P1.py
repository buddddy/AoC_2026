waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
distance = 0
program = []
previous = 'r'

with open('D2/D2 input.txt', 'r') as file:
    program = list(file.read().strip())

"""
Always starts at r.

Keeps track of previous waypoint.
 - if the waypoint in the program = where we were,
        then add the max distance
        : (len(waypoints))

 - if the waypoint in the program is ahead of where we were,
        then add the distance between them
        : (waypoints.index(p) - waypoints.index(previous))

 - if where we were is behind of the waypoint in the program,
        then add the difference between the max distance and the distance between the previous and current waypoint
        : (len(waypoints)) - (waypoints.index(previous) - waypoints.index(p))

Set the previous waypoint to the one we just calculated
"""

for p in program:
    if p == previous:
        distance += len(waypoints)

    if waypoints.index(previous) < waypoints.index(p):
        distance += (waypoints.index(p) - waypoints.index(previous))

    if waypoints.index(previous) > waypoints.index(p):
        distance += (len(waypoints)) - (waypoints.index(previous) - waypoints.index(p))

    previous = p

print(distance)