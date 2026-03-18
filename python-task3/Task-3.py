#Section 1: Loop Basics 
# 1.Print numbers from 1 to 50 using for loop

for i in range(1, 51):
    print(i)

#2 Print even numbers from 1 to 100

for i in range(2,101,2):
    print(i)

#3 Print odd numbers from 1 to 100

for i in range(1,101,2):
    print(i)

#4 Print multiplication table of 7

for i in range (1,11):
    print("7 x",i,"=",7*i)

#5Find sum of numbers from 1 to 100

total = 0
for i in range(1,101):
    total +=i
    print ("sum=",total)

#6 Print numbers in reverse from 50 to 1

for i in range (50,0,-1):
    print(i)

#7 Count how many numbers are divisible by 3 (1–100)

count = 0
for i in range(1, 101):
    if i % 3 == 0:
        count += 1
print("Count =", count)

#8 Print squares of numbers from 1 to 10

for i in range(1,11):
    print(i*i)


# 9 Print cube of first 10 numbers

for i in range(1,11):
    print(i*i*i)

#10 Take input n, print numbers from 1 to n

n = int(input("Enter a number: "))
for i in range(1, n + 1):
    print(i)

#Section 2: While Loop 
# 11 Print numbers from 1 to 20 using while

i = 1
while i <= 20:
    print(i)
    i += 1


# 12 Find factorial of a number using while

n = int(input("Enter a number: "))

fact = 1
i = 1

while i <= n:
    fact = fact * i
    i += 1

print("Factorial =", fact)

# 13 Reverse a number using while

n = int(input("Enter a number: "))

rev = 0

while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10

print("Reversed number =", rev)


# 14 Count digits in a number
n = int(input("Enter a number: "))

count = 0

while n > 0:
    n = n // 10
    count += 1

print("Number of digits =", count)

# 15 Keep asking input until user enters "stop"

while True:
    user_input = input("Enter something (type 'stop' to exit): ")
    
    if user_input == "stop":
        break


#16 print star pattern
for i in range(1, 5):
    for j in range(i):
        print("*", end="")
    print()

# 17 print number pattern

for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end="")
    print()

# 18 Print multiplication table (1 to 5) using nested loop

for i in range(1, 6):          # tables from 1 to 5
    print("Table of", i)
    
    for j in range(1, 11):     # multiply from 1 to 10
        print(i, "x", j, "=", i * j)
    
    print()  # empty line between tables

# 19 Print:ABC PATTERN

for i in range(3):              # rows
    for j in range(3):          # columns
        print(chr(65 + j), end=" ")
    print()


# 20  print numbers 1 to 9

num = 1
for i in range(3):          # rows
    for j in range(3):      # columns
        print(num, end=" ")
        num += 1
    print()

# Section 4: String Basics 
# 21 Count total characters in a string

text = input("Enter a string: ")
print("Total characters =", len(text))

# 22 Count vowels in a string

text = input("Enter a string: ")
count = 0
for ch in text:
    if ch.lower() in "aeiou":
        count += 1

print("Number of vowels =", count)

# 23 Count consonants in a string

text = input("Enter a string: ")
count = 0
for ch in text:
    if ch.isalpha() and ch.lower() not in "aeiou":
        count += 1

print("Number of consonants =", count)

# 24 Reverse a string using loop

text = input("Enter a string: ")
rev = ""
for ch in text:
    rev = ch + rev

print("Reversed string =", rev)

# 25 Check if string is palindrome

text = input("Enter a string: ")

rev = text[::-1]

if text == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

# Section 5: String Slicing 
# 26 Print first 5 characters of a string

text = input("Enter a string: ")
print(text[:5])

# 27 Print last 3 characters

text = input("Enter a string: ")
print(text[-3:])

# 28 Print string in reverse using slicing

text = input("Enter a string: ")
print(text[::-1])

# 29 Print every 2nd character

text = input("Enter a string: ")
print(text[::2])

# 30 Remove first and last character from string

text = input("Enter a string: ")
print(text[1:-1])

# Section 6: List Basics 
# 31Create a list of 5 numbers and print sum

nums = [10, 20, 30, 40, 50]
total = sum(nums)
print("Sum =", total)

# 32 Find maximum value in list

nums = [10, 45, 23, 67, 12]
print("Maximum value =", max(nums))

# 33 Find minimum value in list

nums = [10, 45, 23, 67, 12]
print("Minimum value =", min(nums))

# 34 Count total elements in list
 
nums = [10, 20, 30, 40, 50]
count = 0
for i in nums:
    count += 1
print("Total elements =", count)

#35 Check if element exists in list

nums = [10, 20, 30, 40, 50]
x = int(input("Enter element to check: "))
if x in nums:
    print("Element exists")
else:
    print("Element not found")

#Section 7: List Operations 
#Add 3 elements using append()

nums = []
nums.append(10)
nums.append(20)
nums.append(30)
print(nums)

# 37 Insert element at specific index

nums = [10, 20, 30, 40]
nums.insert(2, 25)   # insert 25 at index 2
print(nums)

# 38 Remove element using remove()

nums = [10, 20, 30, 40, 50]
nums.remove(30)
print(nums)

# 39 Reverse list without using .reverse()

nums = [10, 20, 30, 40, 50]
rev = nums[::-1]
print(rev)

# 40 Sort list without using .sort()
 
nums = [40, 10, 30, 20, 50]
n = len(nums)
for i in range(n):
    for j in range(0, n - i - 1):
        if nums[j] > nums[j + 1]:
            # swap
            nums[j], nums[j + 1] = nums[j + 1], nums[j]

print("Sorted list =", nums)