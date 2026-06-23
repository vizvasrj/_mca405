library_catalogue = [
    {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "year": 1925},
    {"title": "1984", "author": "George Orwell", "year": 1949},
    {"title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960},
    {"title": "Animal Farm", "author": "George Orwell", "year": 1945},
    {"title": "Brave New World", "author": "Aldous Huxley", "year": 1932},
    {"title": "Fahrenheit 451", "author": "Ray Bradbury", "year": 1953}
]

def search_books(catalogue, search_by, search_term):
    print(f"\n--- Searching for {search_by}: '{search_term}' ---")
    results = []
    for book in catalogue:
        book_value = str(book[search_by]).lower()
        term = str(search_term).lower()
        if term in book_value:
            results.append(book)
            
    if results:
        for book in results:
            print(f"- '{book['title']}' by {book['author']} ({book['year']})")
    else:
        print("No books found matching your search.")

def generate_statistics(catalogue):
    print("\n" + "="*40)
    print("      LIBRARY STATISTICAL REPORT")
    print("="*40)

    total_books = len(catalogue)
    print(f"Total Books in Catalogue: {total_books}")

    author_counts = {}
    for book in catalogue:
        author = book["author"]
        if author in author_counts:
            author_counts[author] += 1
        else:
            author_counts[author] = 1
            
    print("\nBooks per Author:")
    for author, count in author_counts.items():
        print(f"  - {author}: {count} book(s)")
        
    oldest_book = catalogue[0]
    newest_book = catalogue[0]
    for book in catalogue:
        if book["year"] < oldest_book["year"]:
            oldest_book = book
        if book["year"] > newest_book["year"]:
            newest_book = book
    print("\nTimeline:")
    print(f"  - Oldest Book: '{oldest_book['title']}' ({oldest_book['year']})")
    print(f"  - Newest Book: '{newest_book['title']}' ({newest_book['year']})")
    print("="*40 + "\n")

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    generate_statistics(library_catalogue)
    search_books(library_catalogue, search_by="author", search_term="Orwell")
    search_books(library_catalogue, search_by="title", search_term="mockingbird")
    search_books(library_catalogue, search_by="year", search_term="1932")