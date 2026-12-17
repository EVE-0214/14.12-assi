#creating contact book system
contacts={"Ng Ng":"09111111111","Mg Mg":"09222222222","Ko Ko":"09333333333","Jo Jo":"09444444444","Bo Bo":"09555555555"}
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
 #items is used to get bot name and phone.
         print(name,phone)
     print("Total Contacts:",len(contacts))
    #len is used to count the number of contacts.

#3. Search Contact
def search_contact():
 name=input("Enter contact name.").strip()
 #searching existing contact in contacts.
 if name in contacts:
    print(name,contacts[name])
    #contacts[name]=phone -> that means contacts[key]=value.
 else:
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
    contacts.pop(name)
    #pop is used to delete the data.
    print("Contact is deleted successfully.")
 else:
    print("Contact is not found.")

#6. Count Contacts
def count_contacts():
    print("Total Contacts:",len(contacts))

#7. Menu
while True:
#Creating Menu to chose topic.
    print("\n=====CONTACT BOOK=====")
    print("1. Add Contact.")
    print("2. View All Contacts.")
    print("3. Search Contact.")
    print("4. Update Contact.")
    print("5. Delete Contact.")
    print("6. Count Total Contacts.")
    print("7. Exit.")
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
        print("Exit.")
        break
        #break is used to stop the looping after true once.
    else:
        print("Invalid choice.")
    










      
