count = 0

with open("mbox-short.txt", "r", encoding="utf-8") as f:
    for line in f:
        if "@" in line:
            print(line.rstrip())
            count += 1

print("Кількість рядків із '@':", count)