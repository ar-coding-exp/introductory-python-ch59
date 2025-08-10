print("Hello World from Python!")
name = "Alex"
age = 36
middle_name = "Ravel"
last_name = "Dedman"
home_state = "California"
home_town = "Northridge"
birth_town = "Burbank"
found = False

full_name = name + " " + middle_name + " " + last_name

print(full_name)
print("My name is: " + name + " and I'm " + str(age))
print("I was born in " + birth_town + ", " + home_state + " but I am from " + home_town + ", " + home_state + ".")
print("Did he show up to class? " + str(found))

print(type(name))
print(type(age))
print(type(True))

print(20+int("20"))
print(20+float("2.333"))

print(type(input("Enter your name here: ")))

new_age = int(input("Enter a new age: "))
print(age + new_age)

x = int(input("Enter an x value: "))
y = int(input("Enter a y value: "))

def subtract():
    print(x - y)
def add():
    print(x + y)

subtract()
add()