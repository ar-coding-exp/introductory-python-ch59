def my_function(): 
    print("This is my function") 

def other_function():
    print("This is my other function")

def print_full_name(fname, flast_name):
    print(f"The name is: {fname} {flast_name}")

def get_full_name(fname, flast_name):
    return f"{fname} {flast_name}"

full_name = get_full_name("Alex","Dedman")

print_full_name(fname="36",flast_name="Dedman")

my_function()
other_function()
print(full_name)