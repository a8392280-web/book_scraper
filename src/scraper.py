import requests
from bs4 import BeautifulSoup
import time
import pandas as pd
from typing import Optional, Dict, List
import logging

# Import our configuration
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.utils import setup_logging

from src.config_loader import load_config, get_headers

class BookScraper:
    def __init__(self):
        self.config = load_config()
        self.session = requests.Session()
        self.session.headers.update(get_headers())
        self.base_url = self.config['BASE_URL']
        self.logger = setup_logging()
        

    def fetch_page(self, url: str) -> Optional[BeautifulSoup]:
        """
        Fetch a webpage and return BeautifulSoup object
        """
        try:
            self.logger.info(f"Fetching: {url}") # insted of print(f"Fetching: {url}")
            response = self.session.get(url, timeout=self.config['TIMEOUT'])
            response.raise_for_status()  # Raises HTTPError for bad responses
            
            # delay between requests # very important
            time.sleep(self.config['REQUEST_DELAY'])

            self.logger.info(f"Successfully fetched: {url}")
            return BeautifulSoup(response.content, 'lxml')
            
        except requests.RequestException as e:
            self.logger.error(f"Error fetching {url}: {e}")
            return None
        
    def parse_book_listing(self, soup : BeautifulSoup) -> list[dict]:
        books_info = []
        book_container = soup.select("article.product_pod")
        for book in book_container:
            try:

                info={
                    "title": book.select_one("h3 a")["title"],
                    "price": book.select_one("p.price_color").text.strip(),
                    "availability": book.select_one("p.instock.availability").text.strip(),
                    "rating": book.select_one('p.star-rating')['class'][1],
                    "title_link": self.base_url + book.select_one('h3 a')['href'],
                    "image_link": self.base_url + book.select_one("div.image_container a")["href"]
                }
                books_info.append(info)

            except Exception as e:
                self.logger.error(f"Error parsing book container: {e}")
                continue

        return books_info

    def scrape_all_pages(self, max_pages: int = None) -> List[Dict]:
        # """
        # Scrape books from all pages
        # """


        # firs method:-
        # all_books = []
        # for x in range(1,max_pages+1):
        #     url = BASE_URL + f"catalogue/page-{x}.html"
        #     soup=self.fetch_page(url)
        #     page_books=self.parse_book_listing(soup)
        #     all_books.extend(page_books)

        # return all_books



        # second method(More diyamic):

        all_books = []
        current_page = 1 
        
        # Start with the first page (index.html)
        current_url = self.base_url + "index.html"
        
        while current_url and current_page:
            self.logger.info(f"\n=== Page {current_page} ===")
            
            # Fetch current page
            soup = self.fetch_page(current_url)
            if not soup:
                break
                

            # Parse books from current page
            page_books = self.parse_book_listing(soup)
            all_books.extend(page_books)  # Use extend() to flatten the list, instead of append to make it a correct List[dict]
            self.logger.info(f"Found {len(page_books)} books on page {current_page}")
            

            # Check if we should stop
            if max_pages and current_page >= max_pages:
                self.logger.info(f"Reached maximum page limit: {max_pages}")
                break
                
            # Find next page URL dynamically
            next_button = soup.select_one('li.next a')
            if next_button:
                next_url = next_button['href']
                # Handle relative URLs
                if next_url.startswith('catalogue/'):
                    current_url = self.base_url + next_url
                elif next_url.startswith('http'):
                    current_url = next_url
                else:
                    current_url = self.base_url + 'catalogue/' + next_url
                current_page += 1
            else:
                self.logger.info("No more pages found.")
                break
        
        self.logger.info(f"\n=== Scraping Complete ===")
        self.logger.info(f"Total books scraped: {len(all_books)}")
        return all_books


    def save_to_file(self, books: List[Dict], filename: str = None):
        """
        Save books data to CSV or Excel file
        """
        os.makedirs("data", exist_ok=True)

        output_dir = self.config['OUTPUT_DIR']

        if not filename:
            if self.config['INCLUDE_TIMESTAMP']:
                timestamp = time.strftime("%Y%m%d_%H%M%S")
                filename = f"books_data_{timestamp}"
            else:
                filename = "books_data"
        
        df = pd.DataFrame(books)
        
        output_format = self.config['OUTPUT_FORMAT'].lower()
        
        if output_format == 'excel':
            try:
                excel_filename = f"{output_dir}/{filename}.xlsx"
                df.to_excel(excel_filename, index=False)
                self.logger.info(f"Excel saved to: {excel_filename}")

            except ImportError:
                self.logger.warning("Excel export failed, falling back to CSV")
                csv_filename = f"{output_dir}/{filename}.csv"
                df.to_csv(csv_filename, index=False)
                self.logger.info(f"CSV saved to: {csv_filename}")
        else:
            # Default to CSV
            csv_filename = f"{output_dir}/{filename}.csv"
            df.to_csv(csv_filename, index=False)
            self.logger.info(f"CSV saved to: {csv_filename}")


        self.logger.info(f"Total records saved: {len(books)}")


# Let's test our basic function
if __name__ == "__main__":
    scraper = BookScraper()
    config = load_config()
    soup = scraper.fetch_page(config['BASE_URL'])
    if soup:
        print("Successfully fetched the main page!")
        print(f"Page title: {soup.title.text}")
         
        # books = scraper.parse_book_listing(soup)
        # print(f"\nParsed {len(books)} books:")

        # scraper.save_to_file(books)

        # Test with 2 pages first
        all_books = scraper.scrape_all_pages(max_pages=0)
        
        print(f"Total books scraped: {len(all_books)}")
        scraper.save_to_file(all_books, "all_pages_books")
        
        # Display first 3 books as sample
        # for i, book in enumerate(books[:3], 1):
        #     print(f"\nBook {i}:")
        #     print(f"  Title: {book['title']}")
        #     print(f"  Price: {book['price']}")
        #     print(f"  Rating: {book['rating']}")