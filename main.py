#!/usr/bin/env python3
"""My try at a custom phone book."""

###functions & Classes

class Contact:
    def __init__(self, name, phone, mail = None, birthday = None):
        self.name = name
        self.phone = phone
        self.mail = mail
        self.birthday = birthday

def print_phonebook():
    print("Your phonebook:")
    for c in phonebook:
        print("Contact ID: " + str(phonebook.index(c)))
        print(c.name)
        print(c.phone)
        print(c.mail)
        print(c.birthday)
        print("---")
    main_menu()

def create_contact():
    print("Please enter the contact details:")
    name = str(input("Contact name:"))
    phone = str(input("Contact phone number:"))
    mail = str(input("Contact mail:"))
    birthday = str(input("Contact birthday:"))
    print(name, phone, mail, birthday, sep = ",")
    contact = Contact(name, phone, mail, birthday)
    phonebook.append(contact)
    sort_phonebook()
    save_file()
    main_menu()

def search_contact():
    print("Please enter the contact name to search for:")
    searchname = str(input("Contact name:"))
    foundcontacts = [c for c in phonebook if searchname.lower() in c.name.lower()]
    if len(foundcontacts) < 1:
        print("No contacts with name", searchname, "found!")
        main_menu()
    else:
        for c in foundcontacts:
            print("Contact ID: " + str(phonebook.index(c)) + " Contact Details: " + str(c.name), c.phone, c.mail, c.birthday, sep = ",")
    main_menu()

def del_contact():
    print("Please enter the ID of the contact you want to delete:")
    delid = int(input())
    print("Are you sure you want to delete this contact? y/n")
    confirmation = str(input()).lower()
    if confirmation == "y":
        try:
            print("Deleting contact: ", phonebook[delid].name, phonebook[delid].phone, phonebook[delid].mail, phonebook[delid].birthday)
        except:
            print("This user does not exist. Back to main menu.")
            main_menu()
        else:
            phonebook.pop(delid)
            sort_phonebook()
            save_file()
            main_menu()
    else:
        print("Deletion interrupted")
        main_menu()

def change_contact():
    print("Please enter the ID of the contact you want to modify:")
    changeid = int(input())
    print(f"Selected Contact: {phonebook[changeid].name}, {phonebook[changeid].phone}, {phonebook[changeid].mail}, {phonebook[changeid].birthday}")
    print("Please enter the new contact details. Press enter to leave unchanged:")
    name = str(input("Contact name:").strip() or phonebook[changeid].name)
    phone = str(input("Contact phone number:").strip() or phonebook[changeid].phone)
    mail = str(input("Contact mail:").strip() or phonebook[changeid].mail)
    birthday = str(input("Contact birthday:").strip() or phonebook[changeid].birthday)
    contact = Contact(name, phone, mail, birthday)
    phonebook[changeid] = contact
    sort_phonebook()
    save_file()
    main_menu()

menudict = {
    "1": print_phonebook,
    "2": create_contact,
    "3": search_contact,
    "4": del_contact,
    "5": change_contact
}

def main_menu():
    print("Main menu\n", "please enter which function you want to use:", sep = "\n")
    for i in menudict:
        print(f"[{i}] {menudict[i].__name__}")
    userinput = str(input())
    try:
        menudict.get(userinput)()
    except:
        main_menu()

def init_phonebook():
    try:
        file = open("phonebook.csv", "x")
        file.close()
    except:
        pass
    else:
        with open("phonebook.csv", "a") as file:
            file.write("Name;Phone;Mail;Birthday\nLinus Lastname;+49 123456789;linus@mail.com;28.12.1969") #Remove Linus later, standard file for testing.
    finally:
        global phonebook
        phonebook = []
        with open("phonebook.csv") as file:
            lines = file.readlines()
            for i in range(1, len(lines)):
                    line = lines[i]
                    x = line.split(";", 3)
                    contact = Contact(x[0].rstrip(), x[1].rstrip(), x[2].rstrip(), x[3].rstrip())
                    phonebook.append(contact)

def save_file():
    with open("phonebook.csv", "w") as file:
        file.write("Name;Phone;Mail;Birthday")
    with open("phonebook.csv", "a") as file:
        for c in phonebook:
            contact = f"\n{c.name};{c.phone};{c.mail};{c.birthday}"
            file.write(contact)

def sort_phonebook():
    phonebook.sort(key=lambda x: x.name.lower())

###Execute program

init_phonebook()

main_menu()