lines = []

line = input("Введіть рядок (порожній рядок - кінець введення): ")
while line != "":
    lines.append(line)
    line = input("Введіть рядок (порожній рядок - кінець введення): ")

with open("task2.txt", "w", encoding="utf-8") as f:
    for line in lines:
        f.write(line + "\n")

lines_count = 0
chars_count = 0

with open("task2.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.rstrip("\n")
        lines_count += 1
        chars_count += len(line)

print("Кількість ліній:", lines_count)
print("Кількість символів:", chars_count)