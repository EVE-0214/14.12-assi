#list use []
#data in list can be changed even though after assigned that data in List.(List is Mutable.)

##student=["bo bo","kyaw kyaw","po po","ko ko"]
### in python,datas are counted from 0.
###Thus bo bo = 0, kyaw kyaw = 1,po po = 2,ko ko = 3.
###printing the datas in list
##print(student)

### repairing the data in list
##student=["bo bo","ko ko","po po","lo lo"]
##student[0]="ga ga"
##print(student)

###adding(appending) the data at end of the list, we use .append(data we want to add) .
##student=["bo bo","ko ko","lo lo","po po"]
##student.append("so so")
##print(student)

###adding(inserting) the data at the specific index(place), we use .insert(index position,data)
##student=["bo bo","po po","lo lo","ko ko"]
##student.insert(1,"su su")
##print(student)

###deleting(removing) the data from list, we use .remove(data)
##student=["bo bo","lo lo","po po","ko ko"]
##student.remove("lo lo")
##print(student)

###repairing, appending, inserting, removing the data in list
##student=["Aung Aung",21,170]
##student[0]="Zaw Zaw"
##student.append("Kyaw Kyaw")
##student.insert(1,"Hla Hla")
##student.remove(170)
##print(student)


###sorting the datas alphabeticall(if numbers,sort smaller to larger)
##student=["lo lo","bo bo","mo mo","ko ko"]
##name=sorted(student)
##print("sorted():",name)
##print(student,"\n")

###Note sorted return the list which is sorted. Sort() cannot return any list and sort the original list

##student=["bo bo","ko ko","aung aung","mg mg","co co"]
##name=student.sort()
##print("student.sort():",name)
##print(student)


###print data directly by using for loop
##student=["bo bo","lo lo","ko ko","po po"]
##for x in student:
##    print(x)


###print data by using index of that data in for loop
##
##student=["bo bo","lo lo","po po","ko ko"]
##for x in range(len(student)):
##    print(student[x])
##
###len(): Counts total items from 1.
###(e.g., 4 items -> bo bo is 1, lo lo is 2, po po is 3, ko ko is 4)
###range(): Generates index numbers starting from 0 up to the given count (0, 1, 2, 3) .
###​Why 4 instead of 3? Because len() counts 4 items total, and range(4) provides 4 index positions starting from 0 (0, 1, 2, 3)
### => (bo bo is 0, lo lo is 1, po po is 2, ko ko is 3)
### len(student) gives the total count of items (e.g., 4 items)
### range(4) generates index numbers starting from 0 up to 3 (0, 1, 2, 3) and access each data using its index position

###binary search algorithm
##numbers=[10,20,30,40,50,60,70,80,90,100]
##target=40
##beg=0
##end=len(numbers)-1
##while beg <= end:
##    mid=(beg+end)//2
##    print(f"Current begin:{beg},end:{end},mid:{mid},numbers[mid]:{numbers[mid]}")
##    if numbers[mid]==target:
##        print(f" Found! Index is {mid} and Target is {target}")
##        break
##    elif numbers[mid]<target:
##        beg=mid+1
##    else:
##          end=mid-1
##else:
##    print(target," is not found.")

#----------------------------------------------------------------------------------------------------------------------------------------------------

#tuple use ()
#Datas in tuple can be neither change nor delete.Thus Tuple is immutable.  
###Binary search in Tuple
##numbers=(10,20,30,40,50,60,70,80,90,100)
##target=80
##beg=0
##end=len(numbers)-1
##while beg <= end:
##    mid =(beg+end)//2
##    print(f"current begin:{beg},end:{end},mid:{mid},numbers[mid]:{numbers[mid]}")
##    if numbers[mid]== target:
##        print(f"Found! Index is {mid} and Taget is {target}")
##        break
##    elif numbers[mid] < target:
##        beg = mid + 1
##    else:
##        end = mid - 1
##else:
##    print("Not found!")


###Indexing:Accessing datas by their index position by count left to right, starting at 0
##fruit=("mango","apple","banana","orange")
#
###Using poditive index from first to last data
##print(fruit[0])
##print(fruit[1])
##print(fruit[2])
##print(fruit[3],"\n")
#
###Using negative index from right to left,starting with -1
##print(fruit[-1])# index(-1) alwat=ys represents the very LAST data
##print(fruit[-2])# index(-2) always represents the SECOND to last data
##print(fruit[-3])# index(-3) always represents the THIRD to LAST data
##print(fruit[-4])# index(-3) always represents the FOURTH to LAST data


#Slicing:Extracting a portion of the tuple
# numbers=(10,20,30,40,50)
# print(numbers[1:4]) #1 is start and 4 is end.Output only from start no. to second(to the end no.)

#---------------------------------------------------------------------------------------------------------------------

#Dictionary
#person={key:value}
# student={'email':['gigi@gmail.com'],'age':[19]}
# print(student['email'])
# print(student['age'])

#Nested Dictionary
# members=[
# {'name':'U Mya','age':30,'phone':'09111111111'},
# {'name':'Bo Bo','age':21,'phone':'09222222222'},
# {'name':'Vi Vi','age':'15','phone':'09333333333'}
# {'name':'Ma Ma','age':'23','phone':'09444444444'}}
# ]
# for m in members:
#     print(f"{m['name']},{m['age']},{m['phone']}")

#Dictionary with zip()function
# members = {
#     'name': ['U Mya', 'Bo Bo', 'Vi Vi', 'Ma Ma'],
#     'age': [30, 21, 16, 23],
#     'phone': ['0911111111', '0922222222', '0933333333', '0944444444']
# }
# # zip ကိုသုံးပြီး နာမည်၊ အသက်နဲ့ ဖုန်းတို့ကို တစ်ကြောင်းချင်းစီ တွဲထုတ်ခြင်း
# for name, age, phone in zip(members['name'], members['age'], members['phone']):
#     print(f"{name}, {age}, {phone}")

# ၁။ Dictionary ဖန်တီးခြင်း (Name ၃ ခု၊ Age ၃ ခု စသည်ဖြင့် ထည့်ထားသည်)
students = {
    'names': ['Kyaw Kyaw', 'Bo Bo', 'Thun Thun'],
    'ages': [20, 19, 23],
    'emails': ['kyaw12@gmail.com', 'bobo@gmail.com', 'thun@gmail.com']
}
print("Original  Dictionary:", students,'\n')
# ၂။ Index ဖြင့် တန်ဖိုးများကို သီးသန့်ခေါ်ထုတ်ခြင်း (ဥပမာ- names ထဲက ပထမလူ)
print("--- Output Using Index ---")
print("First person's name:", students['names'][0])
print("First person's age:", students['ages'][0])
print("First person's email:", students['emails'][0],'\n')


# ၃။ Loop ပတ်ပြီး Key နှင့် Value အားလုံးကို ထုတ်ခြင်း
print("--- Output Using  Looping ---")
for key, value in students.items():
    print(f"{key} : {value}\n")

# ၄။ pop() ဖြင့် Key တစ်ခုကို ဖယ်ရှားပြီး ၎င်း၏တန်ဖိုးကို ပြန်ထုတ်ယူခြင်း
ages_result = students.pop('ages')
print(f"Remaining Age list after poping() : {ages_result}")
print("Remaining Dictionary after poping():", students)

# ၅။ del ဖြင့် Key တစ်ခုကို လုံးဝဖျက်ပစ်ခြင်း
del students['emails']
print("Remaining Dictionary after deleting():", students,'\n')

# ၆။ clear() ဖြင့် ကျန်ရှိနေသော အချက်အလက်အားလုံးကို ရှင်းလင်းပစ်ခြင်း
students.clear()
print("Remaining Dictionary after clearing():", students)




