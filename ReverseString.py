
# Using for loop to reverse a string
str = "Hello Sameer"

rev = ""

for i in str:
    rev = i + rev

print(rev)


#Using a for loop with range() to reverse a string
str = "Hello Sameer"
rev = ""
for i in range(len(str) - 1, -1, -1):
    rev = rev + str[i]
print(rev)


#Using while loop to reverse a string
str = "Hello Sameer"

rev = ""
i = len(str) - 1

while i >= 0:
    rev = rev + str[i]
    i = i - 1

print(rev)

#Using slicing to reverse a string
str = "Hello Sameer"    
rev = str[::-1]
print(rev)

#Using stack to reverse a string
str = "Hello Sameer"
stack = []

for i in str:
    stack.append(i)

rev = ""
while stack:
    rev = rev + stack.pop()

print(rev)

#Using join() and reversed() to reverse a string
str = "Hello Sameer"
rev = ''.join(reversed(str))
print(rev)

#Using a while loop with a counter to reverse a string
str = "Hello Sameer"
rev = ""
i = 0
while i < len(str):
    rev = str[i] + rev
    i += 1
print(rev)

#Using a list to reverse a string
str = "Hello Sameer"
rev = list(str)
rev.reverse()
print(''.join(rev))

