class Book():
    def display_info(self, title, author, isbn):
        print(f"Title: {title}, Author: {author}, ISBN: {isbn}.")
    
    def search_by_author():
        author = input("Enter an author's name: ")
        if author == "J.K. Rowling":
            print("J.K. Rowling wrote Harry Potter and the Sorcerer's Stone, ...the Chamber of Secrets, ... and Fantastic Beasts.")
        elif author == "J.R.R. Tolkien":
            print("J.R.R. Tolkien wrote The Hobbit and The Lord of the Rings.")
        elif author == "C.S. Lewis":
            print("C.S. Lewis wrote The Chronicles of Narnia and The Screwtape Letters.")
        else:
            print("Sorry, that author is not in our system yet.")

book1 = Book()
book2 = Book()
book3 = Book()

book1.display_info("Sorcerer's Stone", "J.K. Rowling", 123456789)
book2.display_info("Lord of the Rings", "J.R.R. Tolkien", 234567891)
book3.display_info("Chronicles of Narnia", "C.S. Lewis", 345678912)

print("Search for an author: ")
Book.search_by_author()