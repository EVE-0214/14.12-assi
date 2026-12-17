import csv 
#Pythonမှာ ကိုယ့် Program ထဲမှာ Library / Module တွေကို အသုံးပြုချင်ရင် import နဲ့ ခေါ်သုံးရတယ်။
#C++မှာ cmath,  iostreamတို့ကို ခေါ်သုံးတာနဲ့တူ
#CSV = Comma-Separated Values => Data တွေကို Comma (,) နဲ့ ခွဲခြားသိမ်းဆည်းထားတဲ့ File Format တစ်မျိုးပါ။
  
with open("student.csv", "r") as file: 
    reader = csv.DictReader(file) 
 
    for row in reader: 
        if int(row['age']) > 18: 
           print(row['name'])