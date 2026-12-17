#file CURD
#creat-C
#update-U
#read-R
#delete-D



# with open('name.txt','w')as file:
#     file.write('Aung Aung, Hla Hla\n')
#    # w - overwrite all data ->'w' နဲ့ ဖွင့်လိုက်ရင် အရင်ရှိပြီးသား Data တွေကို အစားထိုးတယ်
#    #open() က File ကို ဖွင့်ပေးတယ်။
#    #'name.txt' က ဖွင့်မယ့် File နာမည်။
#    #'w' က Write Mode
#    #as file က ဖွင့်ထားတဲ့ name.txt File ကို file ဆိုတဲ့ နာမည်နဲ့ အသုံးပြုမယ်လို့ သတ်မှတ်တာ။
#    #file.write() က File  ထဲကို Data ရေးတယ်။
#    #\n က New Line ဖြစ်တယ်။ နောက်တစ်ကြောင်းဆင်းစေတယ်။
   
   
# #ဒီအပိုင်းက အပေါ်မှာ ရေးထားတဲ့ Data တွေကို ပြန်ဖတ်တာပါ။
# #'name.txt' က ဖတ်မယ့် File။
# #'r' က Read Mode။
# #as file က File ကို file ဆိုတဲ့ နာမည်နဲ့ ခေါ်သုံးတာ။
# with open('name.txt','r')as file:
#     for name in file.readlines():
#         #readlines() ဆိုတာ File ထဲက စာကြောင်းအားလုံးကို ဖတ်ပြီး List အနေနဲ့ ပြန်ပေးတာပါ။
#         print(name)

# #append list - adding at the end of the list

# members=['kk','mm','nn']
# members.append("")
# #append() ဆိုတာ List ရဲ့ အဆုံးမှာ Data အသစ်တစ်ခု ထည့်တာပါ။
# #"" က Empty String ဖြစ်တဲ့အတွက် ဘာစာသားမှမပါတဲ့ Data တစ်ခုထပ်ထည့်လိုက်တာ
# # thus  change to ['kk', 'mm', 'nn', '']
# try:
#     with open('name.txt','r')as file:
#         for name in file.readlines():
#             #file.readlines() က name.txt ထဲက စာကြောင်းအားလုံးကို ဖတ်ပြီး List ပုံစံနဲ့  nameထဲ ထည့်ပေ:တယ်။
#             print(name.strip())
# except FileNotFoundError:
#     print('file not found input again!')

def add_task():
    try:
        task=str(input("Enter a name task:"))
    except ValueError:
        print('Try again')
    else:
        with open('todolist.txt','a')as file:
            file.write(f"{task}\n")
            print("Task add successfully.")

def view_tasks():
    try:
        with open('todolist.txt','r')as file:
            tasks=file.readlines()
    except FileNotFoundError:
        print('File not found')
    else:
        if not tasks:
            print('No Tasks')
        else:
            for task in tasks:
                print(task.strip())
while True:
    print('\n=====Menu=====     ')
    print('\n1:add task')
    print('2:view task')
    print('3:Exit')
    try:
        choice=int(input('No.'))
    except ValueError as e:
        print('Enter only valid numbers')
        continue
    if choice==1:
        add_task()
    elif choice==2:
        view_tasks()
    elif choice==3:
        break
    else:
        print('Invalid input')
    