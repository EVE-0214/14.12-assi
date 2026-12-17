import csv  
import os  
 
person={ 
    "name":"Jhon", 
    "age": 22, 
    "address":"POL" 
} 
 
def main(): 
    if not os.path.exists("person.csv"): 
        print("not found") 
        return
 
    with open("person.csv",'a',newline='') as file: 
        writer=csv.DictWriter(file, 
        fieldnames=["name","age","address"]) 
        writer.writerow(person)
main()


# import csv 
# import os 
# Module နှစ်ခုကို ခေါ်ထားတယ်။
# csv → CSV File ထဲ Data ရေးဖို့၊ ဖတ်ဖို့။
# os → File နဲ့ Folder တွေကို စစ်ဆေး၊ စီမံဖို့

#Dictionary ဖန်တီးခြင်း
# person={
#     "name":"Jhon",
#     "age": 22,
#     "address":"POL"}
#ဒီperson Dictionary ထဲက Data တွေကို နောက်ပိုင်း CSV File ထဲ ထည့်မှာပါ။

#def main(): 
#main ဆိုတဲ့ Function တစ်ခု ဖန်တီးထားတာပါ။
# သတိထားရမှာက Function ဖန်တီးထားရုံနဲ့ အထဲက Code တွေ အလုပ်မလုပ်သေးဘူး။
# ဒါကြောင့် နောက်ဆုံးမှာ main() လို့ ခေါ်ပေးရတယ်။
    
    #File ရှိ၊ မရှိ စစ်ဆေးခြင်း
    #if not os.path.exists("person.csv"):
    # os.path.exists("person.csv") ဒါက person.csv ဆိုတဲ့ File ရှိ၊ မရှိ စစ်ပေးတာပါ။
    # File ရှိရင် True ပြန်ပေးတယ်။
    # File မရှိရင် False ပြန်ပေးတယ်။
        
        #return print("not found")
        # print() က Message ပြတယ်။
        # return က လက်ရှိ Function ကို ရပ်လိုက်တယ်။
        # ဒါကြောင့် File မရှိရင် not found လို့ ပြပြီး Function ထဲက ထွက်သွားမယ်။

    #File ဖွင့်ခြင်း
    #with open("person.csv",'a',newline='') as file:
        #open() File ဖွင့်ပေးတယ်
        # "person.csv" ဖွင့်မယ့် File နာမည်
        # "a" Data အသစ် ထပ်ထည့်မယ်
        # newline="" CSV ရေးတဲ့အခါ အပိုလိုင်းလွတ်တွေ မဖြစ်အောင်
        # as file ကတော့ ဖွင့်ထားတဲ့ File ကို file ဆိုတဲ့ Variable Name နဲ့ အသုံးပြုနိုင်အောင် လုပ်ပေးတာပါ
        
        #writer=csv.DictWriter(file,
        #fieldnames=["name","age","address"])
        #csv.DictWriter() ဆိုတာ Dictionary ထဲက Data တွေကို CSV File ထဲ ရေးနိုင်အောင် လုပ်ပေးတဲ့ Function ပါ။
        #တစ်ခုချင်း ခွဲကြည့်မယ်။
        # (a) csv= "အပေါ်မှာ Import လုပ်ထားတဲ့ CSV Module ပါ။
        # (b) DictWriter()= "Dictionary Data တွေကို CSV ထဲ ရေးဖို့ အသုံးပြုတဲ့ Function ပါ။
        # (c) file= " Dataသိမ်းရမဲ့ fileကိုသတ်မှတ်ပေးပြီး ဒီမှာတော့ person.csv ကို ရည်ညွှန်းတယ်။
        # (d) fieldnames[] က CSV File ထဲမှာ ဘယ် Column တွေ ထားမလဲ၊ ဘယ်အစီအစဉ်နဲ့ ထားမလဲဆိုတာ သတ်မှတ်ပေးတာပါ။
        
        # writer.writerow(person)
        # CSV File ထဲကို Row တစ်ကြောင်း ရေးပေးတဲ့ Method ပါ။
        # (c) (person)
        # ရေးထည့်မယ့် Data ကို ပေးထားတာပါ။
        # အပေါ်မှာ ဖန်တီးထားတဲ့ Dictionary -> person = {"name": "Jhon",
        #                                            "age": 22,
        #                                            "address": "POL"}ကို writer.writerow(person) ထဲ ပေးလိုက်တာပါ။
        # ဒါကြောင့် Dictionary ထဲက Value တွေကို သက်ဆိုင်ရာ Key တွေနဲ့ ကိုက်ညီတဲ့ Column တွေထဲ ထည့်ပေးတယ်။

