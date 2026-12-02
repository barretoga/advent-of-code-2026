import json

with open("./002/input.json", encoding="utf-8") as f:
  data = json.load(f)

input = data["input"].split()[0]

total = 0
robotPosition = 0
waypoints = "roygbv"

for letter in input:
  targetPosition = waypoints.index(letter)
  distance = (targetPosition - robotPosition) % 6
  if distance == 0: distance = 6
  robotPosition += distance
  total += distance

print(total)
