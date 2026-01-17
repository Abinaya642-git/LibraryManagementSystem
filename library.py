class Library:
    def __init__(self):
        self.books = []
        self.issued_books = {}

    def add_book(self, book_name):
        self.books.append(book_name)
        print(book_name, "added to library")

    def show_books(self):
        print("\nAvailable Books in Library:")
        if not self.books:
            print("No books available")
        else:
            for book in self.books:
                print("-", book)

    def issue_book(self, book_name, student_name):
        if book_name in self.books:
            self.books.remove(book_name)
            self.issued_books[book_name] = student_name
            print(book_name, "issued to", student_name)
        else:
            print(book_name, "is not available")

    def return_book(self, book_name):
        if book_name in self.issued_books:
            self.books.append(book_name)
            student = self.issued_books.pop(book_name)
            print(book_name, "returned by", student)
        else:
            print("This book was not issued")

    def show_issued_books(self):
        print("\nIssued Books:")
        if not self.issued_books:
            print("No books issued")
        else:
            for book, student in self.issued_books.items():
                print(book, "issued to", student)


# Main Execution
library = Library()

library.add_book("Agile Development")
library.add_book("DevOps Basics")
library.add_book("Python Programming")

library.show_books()

library.issue_book("Agile Development", "Abinaya")
library.show_issued_books()

library.return_book("Agile Development")
library.show_books()
class Student:
    def __init__(self, name, reg_no):
        self.name = name
        self.reg_no = reg_no

    def display_student(self):
        print("Student Name:", self.name)
        print("Register Number:", self.reg_no)


student1 = Student("Abinaya", "23MIS0642")
student1.display_student()
