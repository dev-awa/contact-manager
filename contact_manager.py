# List to store all contacts (each contact is a dictionary) 
contacts = []

def add_contact():
    """
    Prompt user for contact details and add to the contacts list.
    """
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")

    # Create a dictionary for the new contact
    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }
    
    # Append the new contact to the global list
    contacts.append(contact)
    print("Contact added successfully!")

def view_contacts():
    """
    Display all contacts in a numbered list.
    If no contacts exist, show a message.
    """
    # Check if the list is empty
    if not contacts:
        print("No contacts found.")
        return
    
    # Enumerate through contacts starting from index 1 for user readability
    for index, contact in enumerate(contacts, start=1):
        print(f"{index}. Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")

def main():
    """
    Main program loop: display menu and handle user choices.
    """
    while True:
        print("\n--- Contact Manager ---")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            print("Add Contact - Coming soon!")
        elif choice == "2":
            print("View Contacts - Coming soon!")
        elif choice == "3":
            print("Search Contact - Coming soon!")
        elif choice == "4":
            print("Delete Contact - Coming soon!")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

# Standard Python boilerplate: run main only if this file is executed directly
if __name__ == "__main__":
    main()