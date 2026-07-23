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

