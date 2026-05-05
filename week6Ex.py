# #ex 1:
# def say_hello(name):
#     print("Hello, "+name+"!"+" Welcome to ReDI School!")

# say_hello("Sara")
# say_hello("Ahmed")
# say_hello("Maria")

# #ex 2:
# def square(n):
#     return n*n
# print(square(3))
# print(square(5))
# print(square(10))

# # ex 3:
# def is_even(number):
#     return number % 2 == 0
# print(is_even(4))
# print(is_even(7))
# print(is_even(0))

# # ex 4:
# def describe_weather(temp_celsius):
#     if temp_celsius < 10:
#        return "Cold"
#     elif  10 < temp_celsius <20:
#        return "Mild"
#     else:
#        return "Warm"

# print(describe_weather(5))
# print(describe_weather(15))
# print(describe_weather(28))

# ex 5: 
# def greet(name, language ="English"):
#       if language == "English" :
#             print("Hello, "+ name + "!")
#       elif language == "German":
#             print("Hallo, "+ name +"!")
#       elif language == "Arabic" :
#             print("Marhaba, "+ name + "!")
#       else:
#             print("Hello, "+ name + "!")

# greet("Sara")
# greet("Ahmed", "Arabic")
# greet("Munich", "German")

# ex 6:
# def times_table(n):
#     for i in range (1,11):
#         print(f"{n} x {i} = {n*i}")
# times_table(3)

# ex 6:(difficult)
# def celsius_to_fahrenheit(celsius):
#     return (celsius * 9/5) + 32
# print(celsius_to_fahrenheit(0))
# print(celsius_to_fahrenheit(100))
# print(celsius_to_fahrenheit(20))

# ex 7:
# def ticket_price(age, has_student_card= False):
#     if age< 18:
#         return 1.5
#     elif has_student_card:
#         return 2.0
#     else:
#         return 3.5

# print(ticket_price(15))
# print(ticket_price(22, True))
# print(ticket_price(35))

# ex 8:
# def count_down(n):
#     for i in range(n, 0, -1):
#         print(i)
#     print("Go! 🚀")

# count_down(5)

# ex 9:
def print_item(item, price, quantity):
    total = price * quantity
    print(item + " x" + str(quantity) + " = €" + str(total))

print_item("Bread", 1.5, 2)
print_item("Coffee", 2.0, 3)
print_item("Apples", 0.5, 6)

# ex 10:
def repeat_word(word, times):
    for i in range(1, times + 1):
        print(str(i) + ": " + word)

repeat_word("Python", 4)

# ex 11:
def sum_range(start, end):
    total = 0
    for i in range(start, end + 1):
        total += i
    return total

print(sum_range(1, 5))
print(sum_range(1, 10))
print(sum_range(5, 8))

# ex 11:(Difficult)
def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 50:
        return "C"
    else:
        return "F"

def print_result(name, score):
    grade = get_grade(score)
    print(name + " scored " + str(score) + " — Grade: " + grade)

print_result("Sara", 92)
print_result("Ahmed", 67)
print_result("Maria", 45)

# Exercise 12
def fizzbuzz(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)

for i in range(1, 21):
    print(fizzbuzz(i))

# Exercise 13
def count_vowels(word):
    count = 0
    for letter in word:
        if letter.lower() in "aeiou":
            count += 1
    return count

print(count_vowels("hello"))
print(count_vowels("python"))
print(count_vowels("redi school"))

# Exercise 14
def final_price(price, discount_percent=0):
    return price - (price * discount_percent / 100)

def print_deal(item, price, discount=0):
    new_price = final_price(price, discount)
    print(item + ": €" + str(price) + " → after " + str(discount) + "% off: €" + str(new_price))

print_deal("Coffee", 16.0, 10)
print_deal("Bread", 3.0)

# Exercise 15
def print_stars(n):
    for i in range(1, n + 1):
        print("* " * i)

print_stars(4)

# Exercise 16
def count_evens(n):
    count = 0
    for i in range(1, n + 1):
        if i % 2 == 0:
            count += 1
    return count

print(count_evens(10))
print(count_evens(6))
print(count_evens(1))