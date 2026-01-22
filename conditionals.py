x = int(input("What's x? "))
y = int(input("What's y? "))

if x < y or x > y:
    print("x is not equal to y")
else:
    print("x is equal to y")

score = int(input("Score: "))

if score >= 90 and score <= 100:
    print("Grade: A")