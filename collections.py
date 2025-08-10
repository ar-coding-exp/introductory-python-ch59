
empty_list = []
fruits_list = ["apple","banana","cherry","orange","banana"]
print(type(empty_list))
print(fruits_list[1])

print(f"""Empty List: {empty_list} """)
print(f"""List: {fruits_list}""")
print(f"""Retrieving a value: {fruits_list[0]}""")
print(f"""List length: {len(fruits_list)}""")
print(f"""Accessing Elements by negative indexing: {fruits_list[-1]}""")
print(f"""Accessing elements by range [n:n]: {fruits_list[0:3]}""")
print(f"""Accessing elements by range [:n]: {fruits_list[:2]}""")
print(f"""Accessing elements by range [n:]: {fruits_list[1:]}""")

fruits_list.append("watermelon")
print(f"""Adding elements: {fruits_list}""")

fruits_list.pop()
print(f"""Popping elements: {fruits_list}""")

fruits_list.remove("banana")
print(f"""Removing elements: {fruits_list}""")

fruits_list.insert(3,"banana")
print(f"""Inserting elements: {fruits_list}""")

fruits_list[2] = "blueberry" 
print(f"""Changing elements: {fruits_list}""")

my_dictionary = {
    "brand":"Ford",
    "model":"Mustang",
    "year":"1999",
    "colors":["red","white","blue"]
}

print(f"""Dictionary: {my_dictionary} | Type: {type(my_dictionary)}""")
print(f"""Accessing items using keys" {my_dictionary['year']}""")
print(f"""Only print the keys: {my_dictionary.keys()}""")
print(f"""Only print the values: {my_dictionary.values()}""")

my_dictionary.update({"year":1955})
print(f"""Modifying the dictionary: {my_dictionary}""")
my_dictionary.pop("colors")
print(f"""Deleting elements: {my_dictionary}""")

my_tuple = ("apple","banana","cherry")
print(f"""Tuple: {my_tuple} | Data tyle: {type(my_tuple)}""")