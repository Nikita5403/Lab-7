def capitalize_words(text):
    words = text.split()
    result = []
    for w in words:
        result.append(w.capitalize())
    return " ".join(result)
print("Вхідні дані:")
s = input()
print("Вихідні дані:")
print(capitalize_words(s))
