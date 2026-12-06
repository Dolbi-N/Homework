
from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker


engine = create_engine('postgresql+psycopg2://postgres:995599@localhost:5433/library_db')


class Base(DeclarativeBase):
    pass


class Book(Base):
    __tablename__ = 'books'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    author: Mapped[str] = mapped_column(String(100), nullable=False)
    published_year: Mapped[int] = mapped_column()
    is_available: Mapped[bool] = mapped_column(default=True)


Base.metadata.create_all(engine)


Session = sessionmaker(bind=engine)
session = Session()


def add_book(title, author, published_year):
    new_book = Book(
        title=title,
        author=author,
        published_year=published_year
    )

    session.add(new_book)
    session.commit()

    print(f"Book '{title}' added successfully!")



def get_all_books():
    books = session.query(Book).all()

    for book in books:
        print(f"ID: {book.id}, Title: {book.title}, Author: {book.author}, Year: {book.published_year}, Available: {book.is_available}")



def get_available_books():
    books = session.query(Book).filter(Book.is_available == True).all()

    for book in books:
        print(f"ID: {book.id}, Title: {book.title}, Author: {book.author}")



def find_books_by_author(author):
    books = session.query(Book).filter(Book.author == author).all()

    for book in books:
        print(f"ID: {book.id}, Title: {book.title}, Author: {book.author}")


def borrow_book(book_id):
    book = session.query(Book).filter(Book.id == book_id).first()

    if book:
        if book.is_available:
            book.is_available = False
            session.commit()
            print(f"Book '{book.title}' has been borrowed successfully!")
        else:
            print("Book is already borrowed!")
    else:
        print("Book not found!")



def delete_book(book_id):
    book = session.query(Book).filter(Book.id == book_id).first()

    if book:
        session.delete(book)
        session.commit()
        print(f"Book '{book.title}' deleted successfully!")
    else:
        print("Book not found!")


add_book("Harry Potter", "J.K. Rowling", 1997)
add_book("The Hobbit", "J.R.R. Tolkien", 1937)
add_book("1984", "George Orwell", 1949)
add_book("Pride and Prejudice", "Jane Austen", 1813)
add_book("Animal Farm", "George Orwell", 1945)



print("\n--- ALL BOOKS ---")
get_all_books()

print("\n--- AVAILABLE BOOKS ---")
get_available_books()

print("\n--- BOOKS BY AUTHOR ---")
find_books_by_author("George Orwell")

print("\n--- BORROW BOOK ---")
borrow_book(1)

print("\n--- DELETE BOOK ---")
delete_book(2)


session.close()
