questions = [
    ("What is the capital of India?", "A) Mumbai", "B) Delhi", "C) Chennai", "D) Kolkata", "B"),
    ("Which language is used for Data Analysis?", "A) Python", "B) HTML", "C) CSS", "D) PHP", "A"),
    ("Which keyword is used to create a function?", "A) func", "B) define", "C) def", "D) function", "C"),
    ("Which data type is immutable?", "A) List", "B) Dictionary", "C) Set", "D) Tuple", "D"),
    ("What does lambda create?", "A) Loop", "B) Function", "C) Class", "D) Module", "B")
]

scores = {}  

def run_quize(username): 
    score = 0 
    print("\n Quize Started!\n")  

    for q in questions: 
        print(q[0])
        print(q[1])
        print(q[2])
        print(q[3])
        print(q[4])

        answer = input("Your anwer (A/B/C/D): ").upper() 
        if answer == q[5]:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer is {q[5]}\n")
    scores[username] = score  
    return score  

def save_result(username, score):
    with open("quiz_result.txt", "a") as file:
        file.write(f"{username}:{score}/{len(questions)}\n")  

print("Welcome to Quize Game")
name = input("Enter your name:")
final_score = run_quize(name)
print(f"Quiz Finished! Your Score:{final_score}/{len(questions)}")  
save_result(name, final_score)
ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True) 
print("\n🏆Ranking:")
for i, (user, score) in enumerate(ranked, start=1):
    print(f"{i}.{user}-{score}")