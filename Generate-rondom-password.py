import string
import random

strval = string.ascii_letters + string.punctuation + string.digits

user = 7

password=""

for i in range(user):
    password += random.choice(strval)

print(f"the password is: {password}")






