#Find all index positions where a specific value appears in a list.

numbers = [5, 2, 8, 2, 9, 2, 1, 2]
target = 2
index = 0
value = 0
specific_value = []
for index, value in enumerate(numbers) :
    if value == target :
        specific_value.append(index)
print("Value 2 found at positions : ", specific_value)

'''
#RGB Color Creator
red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)

print("Red :", red)
print("Green :", green)
print("Blue :", blue)
'''

'''
#is it Tuple ? and print type
lucky_number = (7,)
print(lucky_number)
print(type(lucky_number))
'''

'''
# Maximun value and it's index
numbers = [45, 23, 67, 89, 12, 56]
max_value = numbers[0]
max_index = 0

for index,value in enumerate(numbers) :
    if value > max_value :
        max_value = value
        max_index = index
print(f"Maximum value: {max_value}")
print(f"Position: {max_index}")
'''

'''
# count the name start with a,e,i,o,u
names = ["Alice", "Bob", "Emily", "David", "Oliver", "Sarah"]
vowels = ("A","E","I","O","U")
count = 0
for name in names :
    if name.startswith(vowels) :
        count += 1
print(f"names starting with vowels : {count}")
'''

'''
# avg calculation of list
score = [85, 92, 78, 95, 88]
avg = sum(score)/len(score)
print(avg)
'''