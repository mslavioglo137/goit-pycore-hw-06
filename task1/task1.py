from collections import UserDict


class Field:

    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):

    def __init__(self, value):

        if not value.isdigit() or len(value) != 10:
            raise ValueError("Phone number must contain 10 digits.")

        super().__init__(value)


class Record:

    def __init__(self, name):

        self.name = Name(name)

        self.phones = []

    def add_phone(self, phone):

        self.phones.append(Phone(phone))

    def remove_phone(self, phone):

        for p in self.phones:

            if p.value == phone:
                self.phones.remove(p)
                return

    def edit_phone(self, old_phone, new_phone):

        for p in self.phones:

            if p.value == old_phone:
                p.value = Phone(new_phone).value
                return

        raise ValueError("Phone number not found.")

    def find_phone(self, phone):

        for p in self.phones:

            if p.value == phone:
                return p

        return None

    def __str__(self):

        phones = "; ".join(p.value for p in self.phones)

        return f"Contact name: {self.name.value}, phones: {phones}"


class AddressBook(UserDict):

    def add_record(self, record):

        self.data[record.name.value] = record

    def find(self, name):

        return self.data.get(name)

    def delete(self, name):

        if name in self.data:
            del self.data[name]


book = AddressBook()

john_record = Record("John")

john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

book.add_record(john_record)

jane_record = Record("Jane")

jane_record.add_phone("9876543210")

book.add_record(jane_record)

for name, record in book.data.items():
    print(record)

john = book.find("John")

if john is None:
    raise ValueError("Contact not found: John")

john.edit_phone("1234567890", "1112223333")

print(john)

found_phone = john.find_phone("5555555555")

print(f"{john.name}: {found_phone}")

book.delete("Jane")