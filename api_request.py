import requests  # Importing the requests library to make HTTP requests
from backend import search_books  # Importing the search_books function from the backend module

try:    
    books = search_books("harry potter")  # Call the search_books function with the query "Python Programming"
    for book in books:
        Title = book.get("title", "N/A")  # Get the title of the book, default to "N/A" if not found
        Author = book.get("author_name", [])  # Get the author name of the book, default to empty list if not found
        Publish=book.get("first_publish_year", "Unknown")  # Get the first publish year of the book, default to "Unknown" if not found
        if Author:  # Check if the author name is available
            Author = ', '.join(Author) # Join the list of author names into a single string
        else:
            Author = "Unknown"  # Set author name to "Unknown" if not available
        print("Title:",Title)  # Print the title of each book
        print("Author Name:",Author)  # Print the authors names of each book
        print("Published Year:",Publish)  # Print the first publish year of each book
        print("------"*8)  # Print a separator line for better readability

except requests.exceptions.Timeout:  # Handle timeout exception
    print("Timed out. Please try again.")
except requests.exceptions.ConnectionError:  # Handle connection error exception
    print("Connection error. Please check your internet connection.")
except requests.exceptions.HTTPError as e:  # Handle HTTP error exception
    print("HTTP error", e)

