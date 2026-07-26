from abc import ABC, abstractmethod
import json
import os


# Abstract Base Class
class ContactOperations(ABC):

    @abstractmethod
    def add_contact(self):
        pass

    @abstractmethod
    def search_contact(self):
        pass

    @abstractmethod
    def display_contacts(self):
        pass


# Parent Class
class Contact:

    def __init__(self, name, phone, email):
        self.__name = name
        self.__phone = phone
        self.__email = email

    # Getter methods
    def get_name(self):
        return self.__name

    def get_phone(self):
        return self.__phone

    def get_email(self):
        return self.__email

#Child Class
class PersonalContact(Contact):

    def __init__(self, name, phone, email, category):
        super().__init__(name, phone, email)
        self.__category = category

    def get_category(self):
        return self.__category

    def to_dict(self):
        return {
            "name": self.get_name(),
            "phone": self.get_phone(),
            "email": self.get_email(),
            "category": self.get_category()
        }


# Main Directory Class
class ContactDirectory(ContactOperations):

    def __init__(self):
        self.contacts = []
        self.filename = "contacts.json"

    def add_contact(self):
        print("\n--- Add New Contact ---")

        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")
        category = input("Enter category: ")

        contact = PersonalContact(
            name,
            phone,
            email,
            category
        )

        self.contacts.append(contact)

        print("Contact added successfully!")

    def search_contact(self):
        search_name = input("Enter name to search: ")

        for contact in self.contacts:
            if contact.get_name().lower() == search_name.lower():
                print("\nContact Found!")
                print("Name:", contact.get_name())
                print("Phone:", contact.get_phone())
                print("Email:", contact.get_email())
                print("Category:", contact.get_category())
                return

        print("Contact not found.")

    def display_contacts(self):
        if not self.contacts:
            print("\nNo contacts available.")
            return

        print("\n--- Contact List ---")

        for contact in self.contacts:
            print(
                f"Name: {contact.get_name()} | "
                f"Phone: {contact.get_phone()} | "
                f"Email: {contact.get_email()} | "
                f"Category: {contact.get_category()}"
            )


# Main Program
def main():

    directory = ContactDirectory()

    while True:

        print("\n===== CONTACT DIRECTORY =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. View Contacts")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            directory.add_contact()

        elif choice == "2":
            directory.search_contact()

        elif choice == "3":
            directory.display_contacts()

        elif choice == "4":
            print("Thank you for using Contact Directory.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()