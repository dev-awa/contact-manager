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
        print("Warning: Data file was corrupted. Starting fresh.")
        return []

def save_contacts(contacts):
    """
    Save contacts list to JSON file.
    Overwrites the file with current data.
    """
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=4, ensure_ascii=False)

def validate_phone(phone):
    """
    Validate phone number: must be numeric and at least 10 digits.
    Returns True if valid, False otherwise.
    """
    return phone.isdigit() and len(phone) >= 10

def validate_email(email):
    """
    Validate email: must contain '@' and '.' (simple check).
    Returns True if valid, False otherwise.
    """
    return "@" in email and '.' in email

def get_valid_phone():
    """
    Keep asking user for a phone number until a valid one is entered.
    """
    while True:
        phone = input("Enter phone (at least 10 digits): ").strip()
        if validate_phone(phone):
            return phone
        print("Invalid phone number. Please enter at least 10 digits (numbers only).")

def get_valid_email():
    """
    Keep asking user for an email until a valid one is entered.
    """
    while True:
        email = input("Enter email (must contain @ and .): ").strip()
        if validate_email(email):
            return email
        print("Invalid email format. Please enter a valid email (e.g, name@domin.com).")

def add_contact(contacts):
    """
    Prompt user for contact details with validation.
    Auto-saves after adding.
    """
    name = input("Enter name: ").strip()
    # Prevent empty names
    while not name:
        print("Name cannot be empty.")
        name = input("Enter name: ").strip()

    phone = get_valid_phone()
    email = get_valid_email()

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }
    
    contacts.append(contact)
    save_contacts(contacts) # Save immediately after adding
    print(f"Contact '{name}' added successfully!")

def view_contacts(contacts):
    """
    Display all contacts in a numbered list.
    If no contacts exist, show a message.
    """
    # Check if the list is empty
    if not contacts:
        print("No contacts found.")
        return

    print("\nContact List:")    
    # Enumerate through contacts starting from index 1 for user readability
    for index, contact in enumerate(contacts, start=1):
        print(f"{index}. Name: {contact['name']} | Phone: {contact['phone']} | Email: {contact['email']}")

def search_contact(contacts):
    """
    Search for a contact by name (case-insensitive).
    Display full details if found, otherwise show an error message.
    """
    search_name = input("Enter name to search: ").strip().lower()

    if not search_name:
        print("Search term cannot be empty.")
        return
    
    # Loop through all contacts to find a match
    found = False
    for contact in contacts:
        if contact['name'].lower() == search_name:
            print(f"Found: Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
            found = True
            break  # Stop searching after first match (assuming unique names)

    if not found:
        print(f"Contact '{search_name}' not found.")

def delete_contact(contacts):
    """
    Delete a contact by name (case-insensitive).
    If found, remove it from the list and auto-save.
    If not found, show an error message.
    """
    delete_name = input("Enter name to delete: ").strip().lower()

    if not delete_name:
        print("Deletion term cannot be empty.")
        return
    
    # Loop through contacts with index to know which one to delete
    for index, contact in enumerate(contacts):
        if contact['name'].lower() == delete_name:
            # Remove the contact using pop(index)
            removed = contacts.pop(index)
            save_contacts(contacts) # Save immidiately after deletion
            print(f"Contact '{removed['name']}' deleted successfully!")
            return  # Exit function after successful deletion

    # If loop finishes without finding a match
    print(f"Contact '{delete_name}' not found.")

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

        # Enhanced menu validation
        if choice not in ["1", "2", "3", "4", "5"]:
            print("Invalid choice. Please enter a number between 1 and 5.")
            continue # Go back to the beginning of the loop
        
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

# Standard Python boilerplate: run main only if this file is executed directly
if __name__ == "__main__":
    main()