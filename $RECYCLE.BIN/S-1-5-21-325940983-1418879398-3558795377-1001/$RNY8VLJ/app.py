


# Input ---> Function ---> Output 
   


# def main():
#     print('Hello world')

# main()


# def greet(name):   # parameter
#     print(f'Hello good morning {name}')


#  # argument is actual given to function 

# greet('Kyaw Kyaw')


# def add(x,y):
#     sum=x+y
#     return sum
#       #retun = use " break "  and it act like a key word that give the function value



# print(add(3,5))


# def greet(name='Kyaw Kyaw'):   # parameter
#     print(f'Hello good morning {name}')


#  # argument is actual given to function 

# greet()

# greet('Bo Bo')


# def average(*args):  #*args

#      total = sum(args)

#      result =total / len(args)
#      return result  #break

# print(average(10,20,30,40,70)


# def show_info(** kwargs):
#     # print(kwargs)
#     # print(type(kwargs))

#     for value in kwargs:
#        print(kwargs[value])

# show_info(name="kyaw kyaw",age=20,city='Mandalay')


users={'Mg Mg':'1234433',
       'kyaw kyaw':'rfdsf3',
       'Jhon':'12343',
       'Alice':'1234433',
       'Kelly':'1ljfs33'}  #dictionary

def check_password(username,password):

    for key in users:

        if username == key  and password == users[key]:

            return True

    return False

def login():
    while True:

        username=str(input("Enter username>> "))
        password=str(input("Enter password>> "))

        result= check_password(username,password)

        if result == True:
            print("login successful!")
            return 
        else:
            print("Incorrect username or password!")
            print("Please try again")

login()