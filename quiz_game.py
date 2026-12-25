questions = {"Capital of India?": "delhi","98 x 67 = ": "6566", "What is 5**7 ? =": "78125","Largest planet?": "jupiter","H2O is? = ": "water"}
score = 0
for q, ans in questions.items():
    user = input(q + " ").lower()
    if user == ans:
        print("Correct")
        score += 1
    else:
        print("Wrong, answer is", ans)
print("Your Score:", score, "/", len(questions))
