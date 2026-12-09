# name = input("Enter your name: ")
name = "Manikanta, is studying in, CSE3 class"
# print(f"Hello {name}!")

# String methods
name.lower()
name.upper()
items = name.split(",")
print(items)
"Welcome".lower()

score = 85
if score >=90:
    print("Excellent!")
elif score >=80:
    print("A-Good job!")
elif score >= 70:
    print("B-Nice try!")

# Wrong - changes list size during loop
numbers = [1, 2, 3, 4]
for num in numbers:
    if num == 2:
        numbers.remove(num)  # Dangerous!

# Right - use list comprehension
numbers = [num for num in numbers if num != 2]

print(numbers)
print(sum(numbers))

number = list(map(int,input("Enter the Number: ").split()))
max = min = number[0]
for num in number:
    if max < num:
        max = num
    elif num<min:
        min = num
print(max,min)

lis_of_numbers = list(map(int,input("Enter the numbers: ").split()))
# evn = []
# odd = []
# for num in lis_of_numbers:
#     if num %2 == 0:
#         evn.append(num)
#     else:
#         odd.append(num)
# print(f"The Even List is {evn} and Odd list is {odd}")

left = 0
right = len(lis_of_numbers) - 1
print(lis_of_numbers)
while left < right:
    lis_of_numbers[left],lis_of_numbers[right] = lis_of_numbers[right],lis_of_numbers[left]
    left +=1
    right -=1
print(lis_of_numbers)

lis1 = list(map(int,input("Enter the number in lis1: ").split()))
lis2 = list(map(int,input("Enter the numbers into lis2: ").split()))
print(lis1,lis2)
cmnList = []
init1 = 0
last1 = len(lis1)-1
init2 = 0
last2 = len(lis2) -1
while init1<last1 and init2<last2:
    if lis1[init1] == lis2[init2]:
        cmnList.append(lis1[init1])
    init1 +=1
    init2 +=1
print(cmnList)