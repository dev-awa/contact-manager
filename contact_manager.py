def main():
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

if __name__ == "__main__":
    main()