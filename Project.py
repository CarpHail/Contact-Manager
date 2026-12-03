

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
