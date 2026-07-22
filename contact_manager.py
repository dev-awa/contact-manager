import json
import os

# File to store contacts data
DATA_FILE = "data.json"

def load_contacts():
    """
    Load contacts from JSON file.
    If file dosn't exist or is corrupted, return an empty list.
    """
    if not os.path.exists(DATA_FILE):
        return []
    
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        # If file is corrupted or empty, return empty list
        return []

def save_contacts(contacts):
    """
    Save contacts list to JSON file.
    Overwrites the file with current data.
    """
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=4, ensure_ascii=False)

def add_contact(contacts):
    """
    Prompt user for contact details and add to the contacts list.
    Auto-saves after adding.
    """
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }
    
    contacts.append(contact)
    save_contacts(contacts) # Save immediately after adding
    print("Contact added successfully!")

def view_contacts(contacts):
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

def search_contact(contacts):
    """
    Search for a contact by name (case-insensitive).
    Display full details if found, otherwise show an error message.
    """
    search_name = input("Enter name to search: ").strip().lower()

    # Loop through all contacts to find a match
    found = False
    for contact in contacts:
        if contact['name'].lower() == search_name:
            print(f"Found: Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
            found = True
            break  # Stop searching after first match (assuming unique names)

    if not found:
        print("Contact not found.")

def delete_contact(contacts):
    """
    Delete a contact by name (case-insensitive).
    If found, remove it from the list and confirm.
    If not found, show an error message.
    """
    delete_name = input("Enter name to delete: ").strip().lower()

    # Loop through contacts with index to know which one to delete
    for index, contact in enumerate(contacts):
        if contact['name'].lower() == delete_name:
            # Remove the contact using pop(index)
            removed = contacts.pop(index)
            save_contacts(contacts) # Save immidiately after deletion
            print(f"Contact '{removed['name']}' deleted successfully!")
            return  # Exit function after successful deletion

    # If loop finishes without finding a match
    print("Contact not found.")

def main():
    """
    Main program loop: display menu and handle user choices.
    """
    # Load existing contacts from file at startup
    contacts = load_contacts()
    
    while True:
        print("\n--- Contact Manager ---")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

# Standard Python boilerplate: run main only if this file is executed directly
if __name__ == "__main__":
    main()