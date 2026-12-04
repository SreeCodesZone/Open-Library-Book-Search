import requests  # Importing the requests library to make HTTP requests

def search_books(name,limit=5):
    url = "https://openlibrary.org/search.json" # Open Library API endpoint for searching books

    params = {
        "q": name,  # Search query for books related to the provided name
        "limit": limit,  # Limit the number of results returned by the API
    }
    response = requests.get(url, params=params, timeout=(10,20))    # Make a GET request to the Open Library API
    response.raise_for_status()  # Raise an exception for HTTP errors 
    data = response.json()  # Parse the JSON response
    books = data.get("docs", [])  # Extract the list of books from the response
    return books  # Return the list of books