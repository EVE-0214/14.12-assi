

# import re

# text="helloWorld"

# result= re.search(r"[A-Z]",text)
# print(result.group())  

#W


# import re

# text = "helloWorld"

# result = re.search(r"(?=.*[A-Z])", text)

# print(result.group())

# import re
# x= input("Enter password: ")
# pattern=  r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"

# result=re.search(pattern,x)
# if result:
#     print("Correct")
# else:
#     print("Incorrect try again!")
# '''
# Aa1!abcd  match correct
# Hello123!  incorrect
 
# '''


# Sub 

# import re

# text="my phone number is 097655454363"
# result=re.sub(r"[aeiou]","*",text) # *
# print(result)

import re

full_name=input("Enter your name: ")

firstName,lastName=re.split(r"\s+",full_name.strip(),maxsplit=1)

print(f"firstName:{firstName}")
print(f"lastName:{lastName}")
                          
