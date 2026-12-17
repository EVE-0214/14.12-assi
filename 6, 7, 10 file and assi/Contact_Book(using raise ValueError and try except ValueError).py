#creating contact book system by using Dictionary
contacts={"Ng Ng":"09111111111","Mg Mg":"09222222222","Ko Ko":"09333333333","Jo Jo":"09444444444","Bo Bo":"09555555555"}
#dictionary uses {}.
# Name(eg-Ng Ng)is key and phone number is value of key.

#1. Add Contact
def add_contact():
    while True:
        try:
            name =input("Enter contact name.").strip()
            if not name:
                raise ValueError("Name cannot be empty. ")
        except ValueError as e:
            print(e)
        else:
            break
    while True:
        try:
            phone=(input("Enter phone number.")).strip()
            if not phone.isdigit():
                raise ValueError("Please enter number only.")
        except ValueError as e:
        #if user input any character except integer, except valueError will work.
            print(e)
            # e store the reason for being error and print back that reason to user when there is print(e).
        else:
            break
    if name in contacts:
        print("Contact already exists")
    else:
        confirm=input("Are you sure to add this contact(y/n)?").strip()
        if confirm=="y" or confirm=="Y":
            contacts[name]=phone
            print("Contact is added successfully.")
        else:
            print("Cancel adding the contact.")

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
    while True:
        try:
            name=input("Enter contact name.").strip()
            #searching existing contact in contacts.
            if not name:
                raise ValueError("Name cannot be empty.")
        except ValueError as e:
            print(e)
        else:
            break
    if name in contacts:
        print(name,contacts[name])
        #contacts[name]=phone -> that means contacts[key]=value.
    else:
        print("Contact is not found.\n")
        choice=input("Do you want to try again(y/n)?").strip()
        if choice=="y" or choice=="Y":
            search_contact()
        else:
            print("Exit.")

#4. Update Contact
def update_contact():
    while True:
        try:
            name=input("Enter contact name.").strip()
            if not name:
                raise ValueError("Name cannnot be empty.")
        except ValueError as e:
            print(e)
        else:
            break
    if name in contacts:
        while True:
            try:
                new_phone=input("Enter new phone number.").strip()
                if not new_phone.isdigit():
                    raise ValueError("Please enter number only.")
            except ValueError as e:
                print(e)
            else:
                break
        confirm=input("Are you sure to update this contact(y/n)?").strip()
        if confirm=="y" or confirm=="Y":
            contacts[name]=new_phone
            #Update phone numcer of contact(value of key.)
            print("Contact is updated successfully.")
        else:
            print("Cancel updating the contact.")
    else:
        print("Contact is not found.\n")
        choice=input("Do you want to try again(y/n)?").strip()
        if choice=="y" or choice=="Y":
            update_contact()
        else:
            print("Exit.")

#5. Delete Contact
def delete_contact():
    while True:
        try:
            name=input("Enter contact name.").strip()
            if not name:
                raise ValueError("Name cannot be empty.")
        except ValueError as e:
            print(e)
        else:
            break
    if name in contacts:
        confirm=input("Are you sure to delete this contact(y/n)?").strip()
        if confirm=="y" or confirm=="Y":
            contacts.pop(name)
            #pop is used to delete the data.
            print("Contact is deleted successfully.")
        else:
            print("Cancel deleting the contact.")
    else:
        print("Contact is not found.\n")
        choice=input("Do you want to try again(y/n)?").strip()
        if choice=="y" or choice=="Y":
            delete_contact()
        else:
            print("Exit.")
        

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
    while True:
        try:
            choice=input("Enter your choice.")
            if not choice.isdigit():
                raise ValueError("Please enter number only.")
        except ValueError as e:
            print(e)
        else:
            break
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
        print("Invalid choice.\n")
        again=input("Do you want to choose the menu(y/n)?").strip()
        if again=="y" or again=="Y":
            continue
        else:
            print("Exit.")
            break










      
