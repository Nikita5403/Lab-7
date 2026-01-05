def insert_middle(s, sub):
    mid = len(s) // 2
    return s[:mid] + sub + s[mid:]
print("Вхідні дані:")
inputs = []
for _ in range(3):
    line = input()
    a, b = line.split()
    inputs.append((a, b))
print("Вихідні дані:")
for a, b in inputs:
    print(insert_middle(a, b))
