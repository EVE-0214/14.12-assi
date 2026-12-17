



#valueError
# try {
#    }
# expect



# choice=int(input("Enter your choice."))
  
# # except ValueError:
# #     print('Invalid number, we only accept number not string')  #catch e

# # else:
# print(choice)


# number=10
# result= number / 0
# print(result)  #runtime error index error keyError

# try:
#     number=int(input("Enter your age: "))
#     print(number)

#     result= number /0
# except ValueError:
#     print("please Enter integer")


# try:
#     number=int(input("Enter your age: "))
#     result= number /0
# except ValueError:
#     print("please Enter integer")
# else:
#       print(number)

# while True: 
#     try:
#         x=int(input("First number: "))
#         y=int(input("Second number: "))
#     except ValueError:
#         print("Invalid input")

#     else:
#         result= x + y
#         print(result)
#         break
#     finally:
#         print("program finished")

# while True:
#     print("Hello")

# raise 

password = input("Enter your password>> ")

if len(password) < 8:
    raise ValueError("Password must be less than 8")

print("password is valid")

'''
if user enter password more than 8, like this  "1234567893" or "fjdslffsllfs" 
   raise will catch error  and will print("Password must be less than 8")
'''