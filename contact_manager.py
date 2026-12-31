class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone


class Node:
    def __init__(self, contact):
        self.contact = contact
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, contact):
        node = Node(contact)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

    def forward(self):
        current = self.head
        while current is not None:
            yield current.contact
            current = current.next

    def backward(self):
        current = self.tail
        while current is not None:
            yield current.contact
            current = current.prev


def naive_search(text, pattern):
    text = text.lower()
    pattern = pattern.lower()
    n = len(text)
    m = len(pattern)
    for i in range(n - m + 1):
        j = 0
        while j < m and text[i + j] == pattern[j]:
            j += 1
        if j == m:
            return True
    return False


class ContactManager:
    def __init__(self):
        self.contacts = DoublyLinkedList()
        self.table = {}

    def add_contact(self, name, phone):
        if name == "" or phone == "":
            print("Name and phone cannot be empty.")
            return
        key = name.lower()
        if key in self.table:
            print("A contact with this name already exists.")
            return
        contact = Contact(name, phone)
        self.contacts.append(contact)
        self.table[key] = contact
        print("Contact added.")

    def search_by_keyword(self, keyword):
        found = False
        for contact in self.contacts.forward():
            if naive_search(contact.name, keyword):
                print("Match found:", contact.name, "-", contact.phone)
                found = True
        if not found:
            print("No contact matches this keyword.")

    def search_by_name(self, name):
        contact = self.table.get(name.lower())
        if contact is None:
            print("Contact not found.")
        else:
            print("Found:", contact.name, "-", contact.phone)

    def view_forward(self):
        empty = True
        for contact in self.contacts.forward():
            print(contact.name, "-", contact.phone)
            empty = False
        if empty:
            print("No contacts yet.")

    def view_backward(self):
        empty = True
        for contact in self.contacts.backward():
            print(contact.name, "-", contact.phone)
            empty = False
        if empty:
            print("No contacts yet.")


def show_menu():
    print("1. Add Contact")
    print("2. Search by Keyword")
    print("3. Search by Exact Name")
    print("4. View All (Forward)")
    print("5. View All (Backward)")
    print("6. Exit")
    print()


def main():
    manager = ContactManager()
    while True:
        show_menu()
        try:
            option = input("Enter option: ").strip()
            if option == "1":
                name = input("Name: ").strip()
                phone = input("Phone: ").strip()
                manager.add_contact(name, phone)
            elif option == "2":
                keyword = input("Search keyword: ").strip()
                manager.search_by_keyword(keyword)
            elif option == "3":
                name = input("Name: ").strip()
                manager.search_by_name(name)
            elif option == "4":
                manager.view_forward()
            elif option == "5":
                manager.view_backward()
            elif option == "6":
                print("Goodbye.")
                break
            else:
                print("Invalid option.")
        except EOFError:
            break
        print()


if __name__ == "__main__":
    main()
