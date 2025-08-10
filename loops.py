
fruits_list = ["apple","banana","cherry","orange","banana"]

index = 0
for fruit in fruits_list:
    print(index)
    print(fruit)
    index = index + 1

for x in "this is a string":
    if x == "a":
        break
    else:
        print(x)

for number in range(0,len(fruits_list,),2):
    print(fruits_list[number])

#Mini Challenge 4 

product_cart = [100,200,300,400,500]

def get_total(flist):
    total=0
    for item in product_cart:
     total = total + item
    return total

def get_average(ftotal,flength):
    return ftotal/flength

total = get_total(product_cart)
avg = get_average(total, len(product_cart))

print(get_total(product_cart))
print(total)
print(avg)