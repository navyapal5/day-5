# ******** Password Generator **********

import random

print("Welcome to the Py Password Generator!")
letters = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z","A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
symbols =['!','@','#','$','%','^','&','*','~']
numbers = ['0','1','2','3','4','5','6','7','8','9']

n_letter = int(input("How many letters would you like in password?\t"))
n_symbol = int(input("How many symbols would you like ?\t"))
n_number = int(input("How many numbers would you like?\t"))
total_char = n_letter+n_number+n_symbol
print(f"total char in password is {total_char}")

# *********Easy (in a sequence) **********

password = ""

for char in range(n_letter):
    letter = random.choice(letters)
    password += letter
    
for char in range(n_symbol):
    symbol = random.choice(symbols)
    password += symbol
    
for int in range (n_number):
    number = random.choice(numbers)
    password += number
    
print(f"your password is {password}")
    
#  ********medium(in random order)*********

password_random = []

for char in range(n_letter):
    password_random.append(random.choice(letters))
    
for char in range(n_symbol): 
    password_random.append(random.choice(symbols))
    
for int in range (n_number):
    password_random.append(random.choice(numbers))
print(password_random)

random.shuffle(password_random)
print(password_random)  

Password = ""
for char in password_random:
    Password+=char
print(f"your password is {Password}")    