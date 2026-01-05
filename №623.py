def min_max(numbers):
    return (min(numbers), max(numbers))
print("Вхідні дані:")
numbers = list(map(int, input().split()))

print("Вихідні дані:")
print(min_max(numbers))
