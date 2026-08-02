import random
import string

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + "@#$%&"

password = ""

for i in range(length):
    password += random.choice(characters)

print("\nGenerated Password:", password)

score = 0

if any(c.isupper() for c in password):
    score += 1
if any(c.islower() for c in password):
    score += 1
if any(c.isdigit() for c in password):
    score += 1
if any(c in "@#$%&" for c in password):
    score += 1

if score == 4:
    print("Password Strength: Strong")
elif score == 3:
    print("Password Strength: Medium")
else:
    print("Password Strength: Weak")