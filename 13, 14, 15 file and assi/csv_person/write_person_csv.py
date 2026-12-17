import csv 
 
name=input(">>") 
age=input(">>") 
city=input(">>") 
 
with open("person.csv", "a", newline="", encoding="utf-8") as file: 
    writer = csv.writer(file) 
 
    writer.writerow([name,age,city]) 



#'''import csv
# csv ဆိုတာ Python ရဲ့ built-in module တစ်ခုပါ။
# CSV file တွေကို ဖတ်ဖို့၊ ရေးဖို့ အသုံးပြုတယ်။

# name=input(">>")
# age=input(">>")
# city=input(">>")

#with open("person.csv", "a", newline="", encoding="utf-8") as file:
# person.csv ဖွင့်မယ့် File နာမည်
# "a" Append mode (Data အသစ် ထပ်ထည့်ခြင်း)
# newline="" CSV ရေးတဲ့အခါ အပိုင်းခြားလိုင်းလွတ်တွေ မဖြစ်အောင်
# encoding="utf-8" မြန်မာစာအပါအဝင် Unicode စာတွေကို သိမ်းနိုင်အောင်
    
    #writer = csv.writer(file)
    # csv= "အပေါ်မှာ import csv လုပ်ထားတဲ့ CSV module ပါ။
    # .writer()= "CSV File ထဲကို Data ရေးဖို့ Writer Object တစ်ခု ဖန်တီးပေးတဲ့ Function ပါ။
    # (file)= "Dataသိမ်းရမဲ့ fileကိုသတ်မှတ်ပေးပြီး ဒီမှာတော့ အပေါ်က open() လုပ်ထားတဲ့ File ကို ရည်ညွှန်းတယ်။
    # writer= "Writer Object ကို သိမ်းထားတဲ့ Variable Name ပါ။
    # အဓိပ္ပာယ်ကတော့ csv.writer(file) ကနေ ရလာတဲ့ Writer Object ကို writer ထဲ သိမ်းလိုက်တာပါ။

    #writer.writerow(["name",age,city])
    # writer.writerow()= "အပေါ်မှာ ဖန်တီးထားတဲ့ Writer Object ကို အသုံးပြုပြီး CSV ထဲကို Row တစ်ကြောင်း ရေးပေးတာပါ။
    # writer= 'Writer Object
    # .writerow()= "CSV ထဲ Row တစ်ကြောင်း ရေးပေးတဲ့ Method
    # ([name,age,city])= "ရေးထည့်မယ့်  Dataကို List ပုံစံနဲ့ ပေးထားတာဖြစ်တယ်။
#'''


