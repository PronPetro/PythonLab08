not_t_count = 0
d_count = 0
capital_count = 0

with open("poetry.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line == "":
            continue

        if not line.startswith("T"):
            not_t_count += 1

        if line.endswith("d"):
            d_count += 1

        for word in line.split():
            if word[0].isupper():
                capital_count += 1

print("Рядків, що не починаються з 'T':", not_t_count)
print("Рядків, що закінчуються на 'd':", d_count)
print("Слів, що починаються з великої літери:", capital_count)