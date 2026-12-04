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
lower = 0
for key in repetition:
  if repetition[key] > higher:
    higher = repetition[key]
  if repetition[key] < lower:
    lower = repetition[key]

higherLimit = higher
lowerLimit = lower
higherRepeating = []
lowerRepeating = []

while len(higherRepeating) < 3 and higherLimit >=0:
  higherRepeating = []
  for key in repetition:
    if repetition[key] >= higherLimit:
      higherRepeating.append(key)
  higherLimit -= 1

while len(lowerRepeating) < 3 and lowerLimit >=0:
  lowerRepeating = []
  for key in repetition:
    if repetition[key] <= lowerLimit:
      lowerRepeating.append(key)
  lowerLimit += 1

print("The three higher values is: ", higherRepeating)
print("The response is: ", higherRepeating[0] * higherRepeating[1] * higherRepeating[2])

## pt 02
print("lower limit", lowerLimit)
print("The three lower values is: ", lowerRepeating)
print("The response is: ", lowerRepeating[0] * lowerRepeating[1] * lowerRepeating[2])
