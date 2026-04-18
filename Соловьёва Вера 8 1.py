d = {"Беларусь": "Минск", "Франция": "Париж", "Германия": "Берлин"}
for i in d:
    print(i, "-", d[i])
a = input("Страна: ")
print(d.get(a, "Нет такой страны"))
for i in sorted(d):
    print(i, "-", d[i])
