import math
print("Вхідні дані:")
results = []
while True:
    try:
        figure = input()
    except EOFError:
        break
    if figure == "triangle":
        a, b, c = map(float, input().split())
        if a + b > c and a + c > b and b + c > a:
            p = (a + b + c) / 2
            area = math.sqrt(p * (p - a) * (p - b) * (p - c))
            results.append(f"{area:.2f}")
        else:
            results.append("triangle does not exist")
    elif figure == "circle":
        r = float(input())
        results.append(f"{math.pi * r * r:.2f}")
    elif figure == "rectangle":
        a, b = map(float, input().split())
        results.append(f"{a * b:.2f}")
print("Вихідні дані:")
for r in results:
    print(r)



