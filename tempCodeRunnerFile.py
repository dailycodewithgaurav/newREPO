questions = [
    ["Which language was used to create Facebook?", "Python", "French", "PHP", "None", 3],
    ["Who created Python?", "Dennis Ritchie", "Guido van Rossum", "James Gosling", "Bjarne", 2],
    ["What does HTML stand for?", "Hyper Text Markup Language", "High Tech Modern Language", "High Time Markup Language", "None", 1],
    ["Which language was used to create Facebook?", "Python", "French", "PHP", "None", 3],
    ["Which language was used to create Facebook?", "Python", "French", "PHP", "None", 3],
    ["Which language was used to create Facebook?", "Python", "French", "PHP", "None", 3],
    ["Which language was used to create Facebook?", "Python", "French", "PHP", "None", 3]
]

levels = [1000, 2000, 3000, 5000, 10000, 20000, 30000]

money = 0

for i in range(len(questions)):
    question = questions[i]

    print(f"\nQuestion for Rs. {levels[i]}")
    print(question[0])
    print(f"1. {question[1]}")
    print(f"2. {question[2]}")
    print(f"3. {question[3]}")
    print(f"4. {question[4]}")

    reply = int(input("Enter your answer (1-4): "))

    if reply == question[-1]:
        money = levels[i]
        print(f"Correct answer! You have won Rs. {money}")

    else:
        print("Wrong answer!")
        break

print(f"\nYou won Rs. {money}")