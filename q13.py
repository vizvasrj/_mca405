class Library:
    library_name = "National Institute Library, New Delhi"
    late_fee_per_day = 10  

    def __init__(self):
        self.__available_books = {
            "Python Programming": 5,
            "Database Systems": 3,
            "Data Structures": 2
        }
        self.__issued_records = {} 
    
    def display_books(self):
        print(f"\n--- {Library.library_name} ---") 
        print("Available Books in Library:")
        for book, count in self.__available_books.items():
            print(f" -> {book}: {count} copies")
        print("-" * 40)
    
    def issue_book(self, book_name, student_name):
        if book_name in self.__available_books and self.__available_books[book_name] > 0:
            self.__available_books[book_name] -= 1
            self.__issued_records[book_name] = student_name
            print(f"'{book_name}' has been issued to {student_name}.")
        else:
            print(f"Sorry, '{book_name}' is currently out of stock or not available.")
    
    def return_book(self, book_name, student_name, days_late=0):
        print(f"\nProcessing return for '{book_name}' by {student_name}...")
        if book_name in self.__available_books:
            self.__available_books[book_name] += 1
        else:
            self.__available_books[book_name] = 1
        print(f"'{book_name}' returned successfully.")
        
        if days_late > 0:
            fine = days_late * Library.late_fee_per_day
            print(f"Book is late by {days_late} days. Late Fine: Rs. {fine}")
        else:
            print("Book returned on time. No fine.")

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    college_lib = Library()
    college_lib.display_books()
    print("\n--- issuing books ---")
    college_lib.issue_book("Python Programming", "Rahul Sharma")
    college_lib.issue_book("Data Structures", "Priya Verma")
    college_lib.issue_book("Data Structures", "Amit Kumar")
    college_lib.issue_book("Data Structures", "Neha Singh")
    college_lib.display_books()
    print("\n--- returning books ---")
    college_lib.return_book("Python Programming", "Rahul Sharma", days_late=0)
    college_lib.return_book("Data Structures", "Priya Verma", days_late=3)

