#creating contact book system
contacts={"Mg Myo":"09111111111","Mg Ma":"09222222222","Mg Aou":"09333333333","Ko To":"09444444444","Ko Lo":"09555555555","Po Po":"09666666666","Oo Po":"09777777777"}
#dictionary uses {}.
# Name(eg-Ng Ng)is key and phone number is value of key.

#1. Add Contact
def add_contact():
 name =input("Enter contact name.").strip()
 phone=input("Enter phone number.")
 if name in contacts:
    print("Contact already exists")
 else:
    contacts[name]=phone
    print("Contact is added successfully.")

#2. View All Contacts
def view_contacts():
 if not contacts:
 # if there is no data in contacts , (if not) function will work.
    print(" No contact.")
 else:
     for name,phone in contacts.items():
 #for loop is used to read each contact.
 #items is used to get both name and phone.
         print(name,phone)
     print("Total Contacts:",len(contacts))
    #len is used to count the number of contacts.
    #the first one is counted as 1.

#3. Search Contact
def search_contact():
 keyname=input("Enter contact name.").strip().lower()
 #searching existing contact in contacts.
 found=False
 for name,phone in contacts.items():
     if keyname in name.lower():
         print(name,contacts[name])
         #contacts[name]=phone -> that means contacts[key]=value.
         found=True
     if not found:
        print("Contact is not found.")

#4. Update Contact
def update_contact():
 name=input("Enter contact name.").strip()
 if name in contacts:
    new_phone=input("Enter new phone number.")
    contacts[name]=new_phone
    #Update phone numcer of contact(value of key).
    print("Contact is update successfully.")
 else:
    print("Contact is not found.")

#5. Delete Contact
def delete_contact():
 name=input("Enter contact name.").strip()
 if name in contacts:
    confirm=input("Are you sure?(yes/no)").strip().lower()
    if confirm=="yes":
        contacts.pop(name)
        #pop is used to delete the data.
        print("Contact is deleted successfully.")
    else:
        print("Cancel deleting.")
 else:
    print("Contact is not found.")


#6. Count Contacts
def count_contacts():
    print("Total Contacts:",len(contacts))

#7. Display Contacts Alphabetically
def sort_contacts():
    if not contacts:
        print("Contact is not found.")
    for name,phone in sorted(contacts.items()):
        print(name,phone)

#8. Menu
while True:
#Creating Menu to chose topic.
    print("\n=====CONTACT BOOK=====")
    print("1. Add Contact.")
    print("2. View All Contacts.")
    print("3. Search Contact.")
    print("4. Update Contact.")
    print("5. Delete Contact.")
    print("6. Count Total Contacts.")
    print("7. Display Contacts Alphabetically") 
    print("8. Exit.")
    choice=input("Enter your choice.")
    if choice=="1":
       add_contact()
    elif choice=="2":
       view_contacts()
    elif choice=="3":
       search_contact()
    elif choice=="4":
        update_contact()
    elif choice=="5":
        delete_contact()
    elif choice=="6":
        count_contacts()
    elif choice=="7":
        sort_contacts()
    elif choice=="8":
        print("Exit.")
        break
        #break is used to stop the looping after true once.
    else:
        print("Invalid choice.")
    










      
