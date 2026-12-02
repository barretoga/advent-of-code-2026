import json

with open("./001/input.json", encoding="utf-8") as f:
  data = json.load(f)

list = data["input"]

repetition = {}

for item in list:
  if item in repetition:
    repetition[item] += 1
  else:
    repetition[item] = 1

higher = 0
for key in repetition:
  if repetition[key] > higher:
    higher = repetition[key]

limit = higher
repeating = []

while len(repeating) < 3 and limit >=0:
  repeating = []
  for key in repetition:
    if repetition[key] >= limit:
      repeating.append(key)
  limit -= 1

print("The three higher values is: ", repeating)
print("The response is: ", repeating[0] * repeating[1] * repeating[2])
