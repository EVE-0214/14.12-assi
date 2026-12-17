#input -> Function -> Output

def main(): # Function Define
    print('Hello World\n')
main() #Function call


def greet(name): #name is parameter
    print(f"Hello Goodmorning {name}\n")
#argument ကို function ဆီသို့ ထည့်ပေးခြင်း
greet('Mg Mg') # Mg Mg is actual value in Function Call


def add(x, y): #------function Define
    return (x + y)
result = add(5, 3)  #------function Call
print(f'result = {result}\n')  #------Output


#Another way
def add(x, y):
    return (x+ y)
print(f'result = {add(5, 3)}')


  