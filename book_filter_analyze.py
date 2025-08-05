#MINI PROJECT 2 - BOOK FILTER & ANALYZER

#create the book dictionary
books = [
    {"title": "Percy Jackson and the Olympians", "author": "Rick Riordan", "genre": "Fantasy"},
    {"title": "Meditations", "author": "Marcus Aurelius", "genre": "Philosophy"},
    {"title": "Letters to Himself", "author": "Marcus Aurelius", "genre": "Philosophy"},  # ficticio
    {"title": "Dune", "author": "Frank Herbert", "genre": "Sci-Fi"},
    {"title": "Pride and Prejudice", "author": "Jane Austen", "genre": "Romance"},
    {"title": "The Hobbit", "author": "J.R.R. Tolkien", "genre": "Fantasy"},
    {"title": "Sapiens: A Brief History of Humankind", "author": "Yuval Noah Harari", "genre": "History"}
]

#function to show all the books
def show_books(books):
    x = 0
    #print each attribute of the book, in a list format
    for book in books:
        x += 1
        print(f'{x}. {book['title']} by {book['author']}. It\'s genre is: {book['genre']}')

#function that filters the books by a given genre
def filter_by_genre(books):
    #ask the user to entry a genre
    genres = input('Choose a genre: ')
    #lamba takes all the book in the dict and iterate over them, its like a condition
    books_by_genre = list(filter(lambda book: book['genre'] == genres, books))
    
    #return the new list with the filtered books
    return books_by_genre
        
#function to show a list of unique authors (without duplicates)
def get_authors(books):
    #append tha authors of each book on a temporary list
    authors = [book['author'] for book in books]
    #convert that list into a set()
    unique_authors = set(authors)
    
    #return the set (no need to convert it into a list)
    return unique_authors

#function to capitalize the title of the books
def capitalize_titles(books):
    #capitalize each title in the dictionary and append it into a new list
    books_name = [book['title'].upper() for book in books]
    #print each item of the new list
    for book in books_name:
        print(book)

#function to order in alphabetical order by author's name
def sort_books_by_author(books):
    #specify in the key a lambda function, wich help us to customize the sorting process (conditioner)
    ordered = sorted(books, key=lambda book: book['author'])
    #loop to go through each sorted book
    for book in ordered:
        print(f'{book['title']} by {book['author']}')
    #print(ordered)

option = 0

while True:
    print('1. Show books')
    print('2. Filter by genre')
    print('3. View authors')
    print('4. Capitalize titles')
    print('5. Order by alphabetical order')
    print('6. Exit')
    option = int(input('Choose an option: '))
    
    if option == 1:
        show_books(books)
    elif option == 2:
        print(filter_by_genre(books))
    elif option == 3:
        print(get_authors(books))
    elif option == 4:
        capitalize_titles(books)
    elif option == 5:
        sort_books_by_author(books)
    elif option == 6:
        print('Bye bye')
        break
    else:
        print('Invalid option. Try again')

#show_books(books)
#print(filter_by_genre(books))
#print(get_authors(books))
#capitalize_titles(books)
#sort_books_by_author(books)