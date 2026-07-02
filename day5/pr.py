print("Welcome to password generator ")
import random

letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
symbols = ['~','!','@','#','$','%','^','&','*','?','<','>','/',';',':']
numbers = ['0','1','2','3','4','5','6','7','8','9']

n_letters = int(input("how many letters you want in your password?\t"))
n_symbols = int(input("how many symbols you want in your password?\t"))
n_numbers = int(input("how many numbers you want in your password?\t"))
total_char = n_letters + n_numbers + n_symbols

# ********* simple ************

password =""
for char in range(n_letters):
    password += random.choice(letters)
    
for char in range(n_symbols):
    password += random.choice(symbols)
    
for char in range(n_numbers):
    password += random.choice(numbers)
    
print(password)

# *********** hard **********

password_random = []

for char in range(n_letters):
    password_random += random.choice(letters)
    
for char in range(n_symbols):
    password_random += random.choice(symbols)
    
for char in range(n_numbers):
    password_random += random.choice(numbers)
    
print(password_random)

random_password = ""
random.shuffle(password_random)

for char in password_random:
    random_password += char
print(random_password)