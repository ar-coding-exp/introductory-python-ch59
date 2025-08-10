
age = 12

if age < 100:
    if age < 21:
        print("You're a minor without access!")
    elif age == 100:
        print("Congratulations, you got to live a century!")
    else:
        print("You're younger than a 100-year-old!")
else:
    print("You're older than someone with 100 years!")

#Mini Challenge 3

def validation(x,y):
    if x < 0 or y < 0:
        print("No negative numbers")
    else:
        if x == y:
            print("They are the same value")
        else:
            print("They are different values")

x = int(input("Enter a value for x: "))
y = int(input("Enter a value for y: "))

validation(x,y)