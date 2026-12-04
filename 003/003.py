with open("./003/input.txt", encoding="utf-8") as f:
  input = f.read().splitlines()

height = len(input)
width = len(input[0])
squares = 0

for r in range(height):
  for c in range(width):
    if input[r][c] == "#":
      maior_d = min(height - 1 - r, width - 1 - c)
      for d in range(1, maior_d + 1):
        if input[r][c + d] == "#" and input[r + d][c] == "#" and input[r + d][c + d] == "#":
          squares += 1

print(squares)
