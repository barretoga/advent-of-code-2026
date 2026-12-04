import json

with open("./002/input.json", encoding="utf-8") as f:
  data = json.load(f)

input = data["input"].split()[0]

# total = 0
# robotPosition = 0
# waypoints = "roygbv"

# for letter in input:
#   targetPosition = waypoints.index(letter)
#   distance = (targetPosition - robotPosition) % 6
#   if distance == 0: distance = 6
#   robotPosition += distance
#   total += distance

# print(total)

## pt 02

counts = {}
waypoints = "roygbv"

def calcDistance(robotPosition, letter):
  targetPosition = waypoints.index(letter)
  distance = (targetPosition - robotPosition) % 6
  if distance == 0: distance = 6
  return distance

for letter in input:
  counts[letter] = counts.get(letter, 0) + 1

total = 0
robotPosition = 0

for step in range(len(input)):
  bestLetter = None
  bestDistance = 0

  for letter in counts:
    if counts[letter] > 0:
      d = calcDistance(robotPosition, letter)
      if d > bestDistance:
        bestLetter = letter
        bestDistance = d

  counts[bestLetter] -= 1
  robotPosition = (robotPosition + bestDistance) % 6
  total += bestDistance

print(total)
