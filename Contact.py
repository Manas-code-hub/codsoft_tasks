contacts = []

while True:
    print("\n" + "=" * 40)
    print("      CONTACT MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    # Add Contact
    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        address = input("Enter Address: ")

        contact = {
            "Name": name,
            "Phone": phone,
            "Email": email,
            "Address": address
        }

        contacts.append(contact)
        print("\nContact Added Successfully!")

    # View Contacts
    elif choice == "2":
        if len(contacts) == 0:
            print("\nNo contacts found!")
        else:
            print("\n------ Contact List ------")
            for i, contact in enumerate(contacts, start=1):
                print(f"\nContact {i}")
                print("Name    :", contact["Name"])
                print("Phone   :", contact["Phone"])
                print("Email   :", contact["Email"])
                print("Address :", contact["Address"])

    # Search Contact
    elif choice == "3":
        search = input("Enter Name or Phone Number: ")

        found = False
        for contact in contacts:
            if search.lower() == contact["Name"].lower() or search == contact["Phone"]:
                print("\nContact Found")
                print("Name    :", contact["Name"])
                print("Phone   :", contact["Phone"])
                print("Email   :", contact["Email"])
                print("Address :", contact["Address"])
                found = True
                break

        if not found:
            print("\nContact Not Found!")

    # Update Contact
    elif choice == "4":
        search = input("Enter Name of Contact to Update: ")

        found = False
        for contact in contacts:
            if search.lower() == contact["Name"].lower():
                print("\nEnter New Details")

                contact["Name"] = input("New Name: ")
                contact["Phone"] = input("New Phone: ")
                contact["Email"] = input("New Email: ")
                contact["Address"] = input("New Address: ")

                print("\nContact Updated Successfully!")
                found = True
                break

        if not found:
            print("\nContact Not Found!")

    # Delete Contact
    elif choice == "5":
        search = input("Enter Name of Contact to Delete: ")

        found = False
        for contact in contacts:
            if search.lower() == contact["Name"].lower():
                contacts.remove(contact)
                print("\nContact Deleted Successfully!")
                found = True
                break

        if not found:
            print("\nContact Not Found!")

    # Exit
    elif choice == "6":
        print("\nThank you for using Contact Management System!")
        break

    else:
        print("\nInvalid Choice! Please Try Again.")