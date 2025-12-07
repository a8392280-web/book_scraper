import sys
import os

# Add the src directory to the path(Dinamic import)
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
from src.scraper import BookScraper
from src.config_loader import load_config


def main():
    """Main function to run the book scraper"""
    print("=== Book Scraper Started ===")

    config = load_config()
    scraper = BookScraper()
    
    # Scrape all pages (you can change max_pages to scrape fewer pages for testing)
    all_books = scraper.scrape_all_pages(max_pages= config['MAX_PAGES'])  # Test with 3 pages
    
    # Save the data
    scraper.save_to_file(all_books)
    
    print(f"\n=== Scraping Completed ===")
    print(f"Total books scraped: {len(all_books)}")
    
    # Display a sample
    if all_books:
        print("\n=== Sample Books ===")
        for i, book in enumerate(all_books[:2], 1):
            print(f"\nBook {i}:")
            print(f"  Title: {book['title']}")
            print(f"  Price: {book['price']}")
            print(f"  Rating: {book['rating']}")

if __name__ == "__main__":
    main()