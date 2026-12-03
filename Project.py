def commandmenu():
    print("COMMAND MENU")
    print("list - Display all contacts")
    print("view - View a contact")
    print("add - Add a contact")
    print("del - Delete a contact")
    print("exit - Exit program")
    print()

def showlist(contact_list):
    print()
    for i, contact in enumerate(contact_list, start=1):
        print(f"{i}. {contact[0]}")
    print()


def view(contact_list):
    while True:
        number = int(input("Number: "))
        if number < 1 or number > len(contact_list):
            print("Invalid contact number.")
            print()
        else:
            print(F"Name: {contact_list[number - 1][0]}")
            print(F"Email: {contact_list[number - 1][1]}")
            print(F"Phone: {contact_list[number - 1][2]}")
            print()
            break

def add(contact_list):
    new_name = input("Name: ")
    new_email = input("Email: ")
    new_phone = input("Phone: ")
    new_contact = [new_name, new_email, new_phone]
    contact_list.append(new_contact)
    print(f"{new_name} was added.")

def delete(contact_list):
    while True:
        number = int(input("Number: "))
        if number < 1 or number > len(contact_list):
            print("Invalid contact number.")
            print()
        else:
            removed_contact = contact_list.pop(number-1)
            print(f"{removed_contact[0]} was deleted.")
            break

def main():
    contact_list = [["Contact One", "Contact1@email.ca", "709-123-4567"],
                ["Contact Two", "Contact2@email.ca", "709-234-5678"]]

    print("Contact Manager")
    print()

    commandmenu()

    while True:
        command = input("Command: ")

        if command == "list":
            showlist(contact_list)
        elif command == "view":
            view(contact_list)
        elif command == "add":
            add(contact_list)
        elif command == "del":
            delete(contact_list)
        elif command == "exit":
            break

if __name__ == "__main__":
    main()
