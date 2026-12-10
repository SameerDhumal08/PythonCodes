#Question 1. Print numbers from 1 to 10.
for i in range(1,11):
    print(i)

#Question 2. Print only even numbers from 1 to 20.
for i in range(2,21,2):
    print(i)

#Question 3. Calculate the multiplication table of 5.
for i in range(1,11):
    print(5*i)

#Question 4. Find the sum of numbers from 1 to 100.
 total = 0 
for i in range(1,101):
    total=total+i
print(total)

#Even odd numbers 
for i in range(1, 11):

    if i % 2 == 0:
        print(i, "Even")

    else:
        print(i, "Odd")

#enumrator
names = ["Sameer", "Rahul", "Amit"]

for index, name in enumerate(names):

    print(index, name)

#Iterate over a List

fruits = ["Apple", "Banana", "Mango"]

for fruit in fruits:
    print(fruit)

#Iterate over a String
name = "SAMEER"

for char in name:
    print(char)

# Nested for loop
for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)
