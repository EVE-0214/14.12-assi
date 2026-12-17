import re #(Regular expression)
#Checking ph.no, name, email

text = "0934300242"

result = re.findall(r"^09\d{1,9}$", text)

print(result)

import re

phnumber=input("Enter phone number>> ")
is_phonenumber=re.fullmatch(r"^09\d{,9}$",phnumber)
if is_phonenumber:
    print("valid phone number")
else:
    print("Try again! your phone number must be start with 09 and" \
    "must contain 8 or 9 number")


import re

email=input("Enter your email: ")
pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'   

if re.fullmatch(pattern,email):
    print("valid email")
else:
    print("Invalid email, try again!")

import re

# dateInput=input("Enter date: ")
date="2026-11-21"

pattern=r"(\d{4})-(\d{2})-(\d{2})"
result=re.search(pattern,date)
if result:
    print("year:",result.group(1))
    print("month:",result.group(2))
    print("day:",result.group(3)) 