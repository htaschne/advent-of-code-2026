#!/usr/bin/env python3

from collections import deque
from sys import argv

with open(argv[1]) as file:
    program = file.read().strip()

waypoints = "roygbv"

dist = 0
for waypoint in program:
    walk = 1
    while waypoints[(dist + walk) % len(waypoints)] != waypoint:
        walk += 1
    dist += walk

print(dist)


waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
valid = deque([x for x in "roygbv" if x in program])

acc = 0
curr, prev = "r", "r"

while program:
    delta = 6 if curr == "r" else (waypoints[curr] - waypoints[prev]) % 6

    acc += delta + 6 * (program.count(curr) - 1)
    program = program.replace(curr, "")

    prev = curr
    curr = valid.pop()

print(acc)
