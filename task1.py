name = input("Введіть своє ім'я та прізвище: ")

with open("name.txt", "w", encoding="utf-8") as f:
    f.write(name)

print("Дані записано у файл name.txt")