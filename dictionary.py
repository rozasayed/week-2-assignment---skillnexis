contacts = {}

while True:
    print("\n1.Add Content")
    print("2.Search Content")
    print("3.Update Content")
    print("4.Delete Content")
    print("5.Display Content")
    print("6.Exit")


    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        contacts[name] = phone
        print("contact added successfully!")

    elif choice == "2":
        name = input("Enter name to search: ")
        if name in contacts:
            print("phone number:", contacts[name])
        else:
            print("contact not found!")

    elif choice == "3":
        name = input("Enter name to update: ")
        if name in contacts:
            contacts[name] = input("Enter new phone number: ")
            print("contact updated successfully!")
        else:
            print("contact not found!")

    elif choice == "4":
                name = input("Enter name to delete: ")
                if name in contacts:
                    del contacts[name]
                    print("contact deleted successfully!")

    elif choice == "5":
        print("\ncontact list")
        for name,phone in contacts.items():
            print(name,":", phone)

    elif choice == "6":
        break

    else:
        print("invalid choice")