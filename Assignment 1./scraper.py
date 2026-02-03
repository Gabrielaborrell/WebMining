import csv
import os

def load_books_csv(filepath='books.csv'):
    """
    Load and parse the books.csv file.
    
    Args:
        filepath (str): Path to the CSV file
        
    Returns:
        list: List of dictionaries containing book data
    """
    books = []
    
    if not os.path.exists(filepath):
        print(f"Error: {filepath} not found!")
        return books
    
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Convert price to float and rating to int
                row['price'] = float(row['price'])
                row['rating'] = int(row['rating'])
                books.append(row)
        print(f"Successfully loaded {len(books)} books from {filepath}")
    except Exception as e:
        print(f"Error reading CSV file: {e}")
    
    return books


if __name__ == "__main__":
    # Load and display sample data
    books = load_books_csv('books.csv')
    
    # Display first 5 books
    if books:
        print("\nFirst 5 books:")
        for i, book in enumerate(books[:5], 1):
            print(f"{i}. {book['title']} - ${book['price']} (Rating: {book['rating']})")
