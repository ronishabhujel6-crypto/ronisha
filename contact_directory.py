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

Child Class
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