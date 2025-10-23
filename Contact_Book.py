contacts = []

while True:
    print("\n==== Contact Book ====")
    print("1. Add Contacts")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Update Contact")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            name = input("Enter Name: ")
            phone = input("Eneter Phone Number: ")

            contact = {"name": name, "phone": phone}
            contacts.append(contact)

            print(f"contact '{name}' added succesfully!")

        case 2:
            if not contacts:
                print("No contacts found.")
            else:
                print("\n---- Contact List ----")
                for contact in contacts:
                    print(f"Name: {contact['name']}")
                    print(f"Phone: {contact['phone']}")
                    print("--------------------")

        case 3:
            search_name = input("Enter the Name to search: ")
            found = False

            for contact in contacts:
                if contact['name'].lower() == search_name.lower():
                    print("\nContact Found")
                    print(f"Name: {contact['name']}")
                    print(f"Phone: {contact['phone']}")
                    found = True
                    break

            if not found:
                print("Contact not found.")

        case 4:
            delete_name = input("Enter the name to Delete: ")
            found = False

            for contact in contacts:
                if contact['name'].lower() == delete_name.lower():
                    contacts.remove(contact)
                    print(f"Contact '{delete_name}' deleted successfully!")
                    found = True
                    break

            if not found:
                print("Contact not found.")

        case 5:
            update_name = input("Enter the name to Update: ")
            found = False

            for contact in contacts:
                if contact['name'].lower() == update_name.lower():
                    print("What do you want to update?")
                    print("1. Name")
                    print("2. Phone Number")
                    choice2 = int(input("Enter your choice: "))

                    if choice2 == 1:
                        new_name = input("Enter New Name: ")
                        contact['name'] = new_name
                        print("Name updated successfully!")
                    elif choice2 == 2:
                        new_phone = input("Enter New Phone Number: ")
                        contact['phone'] = new_phone
                        print("Phone Number updated successfully!")
                    else:
                        print("Inavalid Option.")

                    found = True
                    break
            
            if not found:
                print("Contact not found.")

        case 6:
            print("Exiting Contact Book. Goodbye!")
            print("Thank you for using it.")
            break