"""
Web Scraper - Extract data from websites automatically.

This script visits websites, extracts data from HTML, and saves it as CSV:
- Makes HTTP requests to web pages
- Parses HTML with BeautifulSoup
- Finds elements using CSS selectors
- Extracts and saves data to CSV
- Handles errors gracefully

Skills learned:
- HTTP requests (how web communication works)
- HTML parsing (extracting data from web pages)
- CSS selectors (finding elements in HTML)
- Error handling (dealing with network issues)
- Data extraction (turning HTML into structured data)
- Web automation (tools that interact with websites)
"""

# We'll write the actual code in the next step!
# For now, this is just a placeholder to show the structure of the script and what it will do.
"""
Web Scraper - Extract data from websites automatically.

This script visits websites, extracts data from HTML, and saves it as CSV:
- Makes HTTP requests to web pages
- Parses HTML with BeautifulSoup
- Finds elements using CSS selectors
- Extracts and saves data to CSV
- Handles errors gracefully

Skills learned:
- HTTP requests (how web communication works)
- HTML parsing (extracting data from web pages)
- CSS selectors (finding elements in HTML)
- Error handling (dealing with network issues)
- Data extraction (turning HTML into structured data)
- Web automation (tools that interact with websites)
"""

import requests
from bs4 import BeautifulSoup
import csv
import time
from urllib.parse import urljoin


# Configuration
BASE_URL = 'http://books.toscrape.com/'
TIMEOUT = 10  # seconds to wait for response
OUTPUT_FILE = 'data/books.csv'

# Headers to identify ourselves politely
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Educational Web Scraper) for Learning Purposes'
}


def fetch_page(url):
    """
    Fetch a webpage and return the HTML content.
    
    Args:
        url (str): URL to fetch
        
    Returns:
        str: HTML content, or None if request fails
    """
    try:
        print(f"Fetching: {url}")
        response = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        response.raise_for_status()  # Raise exception for bad status codes
        return response.text
    except requests.exceptions.Timeout:
        print(f"  ✗ Timeout: took longer than {TIMEOUT} seconds")
        return None
    except requests.exceptions.ConnectionError:
        print(f"  ✗ Connection error: couldn't reach the server")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"  ✗ HTTP error: {e.response.status_code}")
        return None
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return None


def parse_html(html_content):
    """
    Parse HTML content with BeautifulSoup.
    
    Args:
        html_content (str): HTML content to parse
        
    Returns:
        BeautifulSoup: Parsed HTML object
    """
    return BeautifulSoup(html_content, 'html.parser')


def extract_books(soup):
    """
    Extract book data from parsed HTML.
    
    Args:
        soup (BeautifulSoup): Parsed HTML
        
    Returns:
        list: List of dictionaries containing book data
    """
    books = []
    
    # Find all book containers (CSS selector: article.product_pod)
    book_elements = soup.find_all('article', class_='product_pod')
    
    print(f"Found {len(book_elements)} books on this page\n")
    
    for book in book_elements:
        try:
            # Extract title
            # Find the <a> tag inside <h3>, get its title attribute
            title_element = book.find('h3').find('a')
            title = title_element['title'] if title_element else 'N/A'
            
            # Extract price
            # Find the element with class 'price_color'
            price_element = book.find('p', class_='price_color')
            price = price_element.text.strip() if price_element else 'N/A'
            
            # Extract availability
            # Find the element with class 'instock availability'
            availability_element = book.find('p', class_='instock availability')
            availability = availability_element.text.strip() if availability_element else 'N/A'
            
            # Extract URL
            # Find the <a> tag and get href, then make it absolute
            link_element = book.find('h3').find('a')
            relative_url = link_element['href'] if link_element else '#'
            full_url = urljoin(BASE_URL, relative_url)
            
            # Create book dictionary
            book_data = {
                'Title': title,
                'Price': price,
                'Availability': availability,
                'URL': full_url
            }
            
            books.append(book_data)
            
            # Print progress
            print(f"  ✓ {title[:50]}...")
            
        except Exception as e:
            # Handle missing elements gracefully
            print(f"  ✗ Error parsing book: {e}")
            continue
    
    return books


def save_to_csv(books, filename=OUTPUT_FILE):
    """
    Save book data to CSV file.
    
    Args:
        books (list): List of book dictionaries
        filename (str): Output filename
    """
    if not books:
        print("No books to save.")
        return False
    
    try:
        # Create CSV file
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['Title', 'Price', 'Availability', 'URL']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            # Write header row
            writer.writeheader()
            
            # Write data rows
            writer.writerows(books)
        
        print(f"\n✓ Saved {len(books)} books to {filename}")
        return True
    
    except Exception as e:
        print(f"✗ Error saving to CSV: {e}")
        return False


def scrape_books(page_url=BASE_URL):
    """
    Scrape books from a page on books.toscrape.com
    
    Args:
        page_url (str): URL to scrape
        
    Returns:
        list: List of book dictionaries
    """
    # Fetch the page
    html = fetch_page(page_url)
    
    if html is None:
        print("Failed to fetch page.")
        return []
    
    # Parse HTML
    print("Parsing HTML...")
    soup = parse_html(html)
    
    # Extract books
    print("Extracting books...\n")
    books = extract_books(soup)
    
    return books


def main():
    """
    Main function: Scrape books and save to CSV.
    """
    print("=" * 70)
    print("WEB SCRAPER - Books from books.toscrape.com".center(70))
    print("=" * 70 + "\n")
    
    # Scrape the first page
    print("Starting scrape...\n")
    books = scrape_books(BASE_URL)
    
    if not books:
        print("No books were scraped.")
        return
    
    # Save to CSV
    print("\nSaving data...")
    success = save_to_csv(books)
    
    if success:
        # Print summary
        print("\n" + "=" * 70)
        print("SCRAPE COMPLETE".center(70))
        print("=" * 70)
        print(f"\nTotal books scraped: {len(books)}")
        print(f"Output file: {OUTPUT_FILE}")
        print("\nSample data:")
        print(f"  First book: {books[0]['Title']}")
        print(f"  Price: {books[0]['Price']}")
        print(f"  Availability: {books[0]['Availability']}")
        print("\n✓ Scraping successful!")
        print("=" * 70 + "\n")


if __name__ == "__main__":
    main()