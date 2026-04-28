#this is a simple program to print a sentence
print("Hello, world!")

#print type
name ="Nipa"
age = "30"
height = 1.72
is_student = True

print(type(name))
print(type(age))
print(type(height))
print(type(is_student))


#calculating price
price = 19.99
quantity = 3

total = price * quantity
print(f"total: {total}")

total = price + price + price + price
print(f"total: {total}")


#calculationg age
age = 30
birth_year = 2026 - age
print(f"Born in: {birth_year}")


#calculating minutues
minutes = 137
hours = minutes // 60
remaining = minutes % 60
print(f"{hours}h {remaining}min")



#string operation
first_word = "Hello"
second_word ="World"

print(first_word + second_word)
print(first_word + " " + second_word)
print(first_word+"something in the middle" +second_word)

print("ha" * 8)

print(len("python"))
print(len("AdibHasnayinChowdhury"))

#string Methods
name = "   Hasnayin  "

print(name.upper())
print(name.lower())
print(name.strip().capitalize())

greeting = "Hello, Adib!"
print(greeting)
print(greeting.replace("Adib", "Nipa"))

sentence = "I went to school today"
print(sentence)
print(sentence.replace("school today","work tomorrow"))


#input output
name = input("What is your name? ")
print("hello,",name)
print(type(name))

age =input("What is your age? ")
print(age)
print(type(age))

age_double = int(age) + int(age)
print(age_double)
print(type(age_double))

weight = int (input("what is your age? "))
print(f"Nipas weight went doubled is [weight +weight]")