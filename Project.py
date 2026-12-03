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
