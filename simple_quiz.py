print("welcome to the quiz")
score = 0
q1 = int(input("type 1"))
if q1 == 1:
    score += 1
q2 = int(input("type 1"))
if q2 == 1:
    score += 1
q3 = int(input("type 1"))
if q3 == 1:
    score += 1
q4 = int(input("type 1"))
if q4 == 1:
    score += 1
q5 = int(input("type 1"))
if q5 == 1:
    score += 1

print(f"you got {score}/10.")
if score == 0 or score == 1:
    print("you failed")
elif score == 3:
    print("you did ok")
else:
    print("you passed")