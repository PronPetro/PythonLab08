total = 0
positive = 0
negative = 0

with open("feedback.txt", "r", encoding="utf-8") as f_in, \
     open("positive.txt", "w", encoding="utf-8") as f_pos, \
     open("negative.txt", "w", encoding="utf-8") as f_neg:
    for line in f_in:
        line = line.strip()
        if line == "":
            continue

        total += 1
        if line.startswith("Positive"):
            f_pos.write(line + "\n")
            positive += 1
        elif line.startswith("Negative"):
            f_neg.write(line + "\n")
            negative += 1

with open("feedback_analysis.txt", "w", encoding="utf-8") as f:
    f.write("Total feedbacks: " + str(total) + "\n")
    f.write("Count of positive feedbacks: " + str(positive) + "\n")
    f.write("Count of negative feedbacks: " + str(negative) + "\n")

print("Результат записано у файл feedback_analysis.txt")