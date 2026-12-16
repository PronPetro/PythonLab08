longest = ""
line_number = 0

with open("mbox-short.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.rstrip("\n")
        line_number += 1
        print("Рядок", line_number, "- символів:", len(line))

        for word in line.split():
            if len(word) > len(longest):
                longest = word

print("Найдовше слово:", longest)