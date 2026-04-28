#step 1

# for i in range(5):
#     print("Hi")


# (for → start loop
# i → variable (changes every time)
# range(5) → numbers: 0,1,2,3,4
# : → start block
# indentation → inside loop)

# for i in range(3):  
#     print("Hello")


#step 2: Practice(for Loop)

# for i in range(3):
#     print(i)

# for i in range(1,6):
#     print(i)

# for i in range(0,10,2):
#     print(i)

# for i in range(10,0,-2):
#     print(i)


# Step 3(while Loop)

# count = 0
# while count<= 5:
#     print(count)
#     count += 1

#Exercise 1 — Print 0 to 4
# count= 0
# while count<5:
#      print(count)
#      count += 1


# Exercise 2 — Print 1 to 5
# count = 1
# while count<=5:
#     print (count)
#     count += 1

# Exercise 3 — Even numbers
# count = 0
# while count<10:
#     print(count)
#     count += 2

# Exercise 4 — Count backwards
# count = 5
# while count>= 1:
#     print(count)
#     count -=1


# Step 4 — Loop through list
# Exercise 1 — Print names

# names = ["Nipa", "Trishaan", "Rajib"]

# for name in names:
#     print(name)

#Exercise 2 — Add text
# names =["Nipa", "Trishaan", "Rajib"]
# for name in names:
#     print("Hi", name)


# Step 5 — Loop through string
# Exercise 1
# for letter in "Nipa":
#     print(letter)


# #Exercise 2
# word="hello"

# for letter in word:
#     print(letter)

#Step 6 break-> stop loop
# for i in range (10):
#     if i == 5:
#         break
#     print(i)

# Exercise — Stop at 7
# for i in range (10):
#     if i == 7:
#         break
#     print(i)

#continue → skip
# for i in range (10):
#     if i==5:
#         continue
#     print(i)

#Exercise — Skip even numbers
# for i in range(10):
#     if i%2 == 0:
#         continue
#     print (i)

#Exercise — Skip even numbers
# for i in range(10):
#     if i%2 != 0:
#         continue
#     print(i)

#Step 7 - Important patterns
# 1 — Sum numbers
# total = 0
# for i in range(5):
#     total += i

# print(total)

#2- count condition
count = 0

for i in range(10):
    if i % 2 == 0:
        count += 1

print(count)

#3 — Find something
found = False
for i in range(10):
    if i == 7:
        found = True
print(found)