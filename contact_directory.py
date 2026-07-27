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

    @property
    def name(self):
        return self.__name

    @property
    def phone(self):
        return self.__phone

    @property
    def email(self):
        return self.__email

#Child Class
class PersonalContact(Contact):

    def __init__(self, name, phone, email, category):
        super().__init__(name, phone, email)
        self.__category = category

    @property
    def category(self):
        return self.__category

    def to_dict(self):
        return {
            "name": self.__name,
            "phone": self.__phone,
            "email": self.__email,
            "category": self.__category
        }


# Main Directory Class
class ContactDirectory(ContactOperations):

    def __init__(self):
        self.contacts = []
        self.filename = "contacts.json"
        self.load_from_file()

    def add_contact(self):
        print("\n Add New Contact")

        try: 

            name = input("Enter name: ").strip()
            phone = input("Enter phone number: ").strip()
            email = input("Enter email: ").strip()
            category = input("Enter category: ").strip()

            if not name or not phone or not email or not category:
                  raise ValueError("All fields are required")
        
            contact = PersonalContact(
               name,
               phone,
               email,
               category
           )

            self.contacts.append(contact)
            self.save_to_file()
            print("Contact added successfully!")

        except ValueError as e:
            print ("Error:",e)
    

    def search_contact(self):
        try:
            search_name = input("Enter name to search: ")
            if not search_name:
                raise ValueError("Search name cannt be empty")

            for contact in self.contacts:
              if contact.get_name().lower() == search_name.lower():
                print("\nContact Found!")
                print("Name:", contact.name())
                print("Phone:", contact.phone())
                print("Email:", contact.email())
                print("Category:", contact.category())
                return

            print("Contact not found.")

        except ValueError as e:
             print ("Error:", e)

    def display_contacts(self):
        if not self.contacts:
            print("\n No contacts available.")
            return

        print("\n Contact List")

        for contact in self.contacts:
            print(
                f"Name: {contact.name()} | "
                f"Phone: {contact.phone()} | "
                f"Email: {contact.email()} | "
                f"Category: {contact.category()}"
            )

    def save_to_file(self):
        try:
            data=[ ]
            for contact in self.contacts:
                data.append(contact.to_dict())
                with open (self.filename, "w") as file:
                    json.dump(data, file, indent=4)

        except IOError as e:
            print("Error: Unable to save contact data.")


    def load_from_file(self):
        if not os.path.exists(self.filename):
            return
        try:
            with open(self.filename, "r") as file:
                data = json.load(file)
            for item in data:
                contact = PersonalContact(
                    item["name"],
                    item["phone"],
                    item["email"],
                    item["category"]
                )

                self.contacts.append(contact)
        except json.JSONDecodeError:
            print ("Error: Contact file contains invalid data.")
        except IOError:
            print("Error: Unable to load contact data.")

# Main Program
def main():

    directory = ContactDirectory()

    while True:

        print("\n CONTACT DIRECTORY")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. View Contacts")
        print("4. Exit")

        try:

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
                 raise ValueError(
                     "Please enter a valid option (1-4).")

        except ValueError as e:
            print("Error:", e)

if __name__ == "__main__":
    main()