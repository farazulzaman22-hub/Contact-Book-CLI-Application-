import json
import re
from tabulate import tabulate

DATA_FILE = "contacts.json"


def load_contacts():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_contacts(contacts):
    with open(DATA_FILE, "w") as f:
        json.dump(contacts, f, indent=4)


def add_contact(contacts):
    print("\n--- Add New Contact ---")
    name = input("Enter name: ")

    # Phone validation loop
    while True:
        phone = input("Enter phone (11 digits, e.g. 03001234567): ")
        if re.match(r"^\d{11}$", phone):
            break
        else:
            print("Invalid phone number! Must be 11 digits.")

    # Email validation loop
    while True:
        email = input("Enter email: ")
        if re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
            break
        else:
            print("Invalid email format!")

    # Category selection
    while True:
        category = input("Enter category (Friend/Work/Family): ").capitalize()
        if category in ["Friend", "Work", "Family"]:
            break
        else:
            print("Invalid category! Choose Friend, Work, or Family.")

    new_contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "category": category
    }

    contacts.append(new_contact)
    print(f"\nContact '{name}' added successfully!")


def view_contacts(contacts):
    print("\n--- All Contacts ---")

    if not contacts:
        print("No contacts found!")
        return

    table_data = []
    for contact in contacts:
        row = [contact["name"], contact["phone"], contact["email"], contact["category"]]
        table_data.append(row)

    headers = ["Name", "Phone", "Email", "Category"]
    print(tabulate(table_data, headers=headers, tablefmt="grid", colalign=("left", "left", "left", "left")))


def search_contact(contacts):
    print("\n--- Search Contact ---")

    if not contacts:
        print("No contacts found!")
        return

    keyword = input("Enter name or phone to search: ").lower()

    results = []
    for contact in contacts:
        if keyword in contact["name"].lower() or keyword in contact["phone"]:
            results.append(contact)

    if not results:
        print("No matching contact found!")
        return

    table_data = []
    for contact in results:
        row = [contact["name"], contact["phone"], contact["email"], contact["category"]]
        table_data.append(row)

    headers = ["Name", "Phone", "Email", "Category"]
    print(tabulate(table_data, headers=headers, tablefmt="grid", colalign=("left", "left", "left", "left")))


def edit_contact(contacts):
    print("\n--- Edit Contact ---")

    if not contacts:
        print("No contacts found!")
        return

    keyword = input("Enter name or phone of contact to edit: ").lower()

    found_contact = None
    for contact in contacts:
        if keyword in contact["name"].lower() or keyword in contact["phone"]:
            found_contact = contact
            break

    if found_contact is None:
        print("No matching contact found!")
        return

    print(f"\nEditing contact: {found_contact['name']}")
    print("(Press Enter to keep current value)")

    new_name = input(f"Name [{found_contact['name']}]: ")
    if new_name != "":
        found_contact["name"] = new_name

    while True:
        new_phone = input(f"Phone [{found_contact['phone']}]: ")
        if new_phone == "":
            break
        if re.match(r"^\d{11}$", new_phone):
            found_contact["phone"] = new_phone
            break
        else:
            print("Invalid phone number! Must be 11 digits.")

    while True:
        new_email = input(f"Email [{found_contact['email']}]: ")
        if new_email == "":
            break
        if re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", new_email):
            found_contact["email"] = new_email
            break
        else:
            print("Invalid email format!")

    while True:
        new_category = input(f"Category [{found_contact['category']}]: ").strip()
        if new_category == "":
            break
        new_category = new_category.capitalize()
        if new_category in ["Friend", "Work", "Family"]:
            found_contact["category"] = new_category
            break
        else:
            print("Invalid category! Choose Friend, Work, or Family.")

    print("\nContact updated successfully!")


def delete_contact(contacts):
    print("\n--- Delete Contact ---")

    if not contacts:
        print("No contacts found!")
        return

    keyword = input("Enter name or phone of contact to delete: ").lower()

    found_contact = None
    for contact in contacts:
        if keyword in contact["name"].lower() or keyword in contact["phone"]:
            found_contact = contact
            break

    if found_contact is None:
        print("No matching contact found!")
        return

    print(f"\nFound contact: {found_contact['name']} - {found_contact['phone']} - {found_contact['category']}")
    confirm = input("Are you sure you want to delete this contact? (yes/no): ").lower()

    if confirm == "yes":
        contacts.remove(found_contact)
        print("Contact deleted successfully!")
    else:
        print("Deletion cancelled.")


def filter_by_category(contacts):
    print("\n--- Filter by Category ---")

    if not contacts:
        print("No contacts found!")
        return

    # Count contacts per category
    counts = {"Friend": 0, "Work": 0, "Family": 0}
    for contact in contacts:
        cat = contact["category"]
        counts[cat] += 1

    print("\nContact count per category:")
    for cat, count in counts.items():
        print(f"  {cat}: {count}")

    # Ask which category to view
    while True:
        category = input("\nEnter category to view (Friend/Work/Family): ").capitalize()
        if category in ["Friend", "Work", "Family"]:
            break
        else:
            print("Invalid category! Choose Friend, Work, or Family.")

    filtered = []
    for contact in contacts:
        if contact["category"] == category:
            filtered.append(contact)

    if not filtered:
        print(f"\nNo contacts found in category '{category}'.")
        return

    table_data = []
    for contact in filtered:
        row = [contact["name"], contact["phone"], contact["email"], contact["category"]]
        table_data.append(row)

    headers = ["Name", "Phone", "Email", "Category"]
    print(f"\nContacts in category '{category}':")
    print(tabulate(table_data, headers=headers, tablefmt="grid", colalign=("left", "left", "left", "left")))


def main():
    contacts = load_contacts()
    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Edit Contact")
        print("5. Delete Contact")
        print("6. Filter by Category")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            edit_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            filter_by_category(contacts)
        elif choice == "7":
            save_contacts(contacts)
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1-7.")


if __name__ == "__main__":
    main()