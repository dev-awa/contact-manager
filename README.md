# 📇 Contact Manager

> A simple and efficient command-line contact management system with persistent JSON storage

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![JSON](https://img.shields.io/badge/Storage-JSON-lightgrey.svg)](https://www.json.org/)

---

## 📖 About

**Contact Manager** is a lightweight command-line application for managing your contacts. It allows you to add, view, search, and delete contacts with ease. All data is automatically saved to a JSON file for persistent storage.

This project is perfect for learning:
- File I/O operations (JSON storage)
- Data validation techniques
- List and dictionary manipulation
- Clean code practices

---

## ✨ Features

- ✅ Add new contacts with validation (name, phone, email)
- 📋 View all contacts in a numbered list
- 🔍 Search contacts by name (case-insensitive)
- 🗑️ Delete contacts by name
- 💾 Automatic save to JSON file
- 🛡️ Input validation (phone: 10+ digits, email: contains @ and .)
- 🔄 Persistent data across sessions
- 🚀 Simple and intuitive menu interface

---

## 🛠️ Technologies

- **Python 3.x** – Core programming language
- **JSON** – Data storage format
- **OS module** – File existence checking
- **JSON module** – Reading/writing JSON data

---

## 🚀 How to Run

### Prerequisites
- Python 3.x installed on your system

### Installation & Usage

1. **Clone the repository:**

```bash
git clone https://github.com/dev-awa/contact-manager.git
cd contact-manager
```

1. Run the application:

```bash
python contact_manager.py
```

1. Follow the menu prompts:

```
--- Contact Manager ---
1. Add Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
```

Enter your choice (1-5) and follow the instructions.

---

📂 Project Structure

```
contact-manager/
├── contact_manager.py   # Main application logic
├── data.json            # Contact storage (auto-generated)
├── LICENSE              # MIT Licence
└── README.md            # This file
```

---

🔮 Future Improvements (Features to Add)

· 🔐 Contact editing/updating

· 📱 Phone number format validation (international)

· 🔄 Export/Import contacts (CSV, vCard)

· 📊 Contact categories (Work, Personal, Family)

· 🔎 Advanced search (by phone, email)

· 🧪 Unit tests for all functions

· 🗃️ Database integration (SQLite)

· 🌐 Web interface (Flask/Django)

· 📧 Email verification

· 🔔 Duplicate contact detection

---

📝 License

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.

---

👤 Developer

Milad Zadeh Soltani (dev-awa)

- [GitHub](https://github.com/dev-awa)

---

⭐ If you find this project useful, please [give it a Star](https://github.com/dev-awa/contact-manager)!