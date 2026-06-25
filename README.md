# Web Scraper 🕷️

A Python tool that extracts data from websites and saves it as CSV files. Perfect for gathering competitive intelligence, monitoring prices, or collecting data for analysis.

## What It Does

Automatically extract data from websites:
- **Visit websites** — Makes HTTP requests to web pages
- **Extract data** — Parses HTML and finds specific elements
- **Save as CSV** — Structured data ready for analysis
- **Handle errors** — Deals with timeouts, missing elements, connection issues
- **Scale easily** — Can scrape multiple pages or sites

## Installation

### Prerequisites
- Python 3.13 or higher
- Git

### Setup

1. Clone this repository:
```bash
git clone <your-github-url>
cd web-scraper
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the scraper:
```bash
python scraper.py
```

## Usage

### Basic Usage
```bash
python scraper.py
```

This scrapes book data from `books.toscrape.com` and saves to `data/books.csv`

### Output

Generates a CSV file with extracted data:
Title,Price,Availability,URL

A Light in the Attic,"£51.77",In stock,http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html

Tango with Django,"£13.48",In stock,http://books.toscrape.com/catalogue/tango-with-django_877/index.html

## Data Format

Output CSV contains:
- **Title** — Book title
- **Price** — Book price (with currency symbol)
- **Availability** — Stock status
- **URL** — Link to book page

## How It Works

1. **Make request** — Use `requests` to visit the website
2. **Parse HTML** — Use BeautifulSoup to extract structure
3. **Find elements** — Use CSS selectors to locate data
4. **Extract data** — Pull text and attributes from elements
5. **Handle errors** — Deal with missing elements, network issues
6. **Save CSV** — Write data to file using Python's CSV module

## Web Scraping Ethics

This scraper follows ethical guidelines:

✅ **We DO:**
- Use sites built for learning (books.toscrape.com)
- Respect robots.txt rules
- Make requests at reasonable intervals
- Use descriptive User-Agent headers
- Extract public data only

❌ **We DON'T:**
- Scrape sites that forbid it
- Make excessive requests (stressing servers)
- Scrape behind login walls
- Claim ownership of others' data
- Violate terms of service

## What I Learned Building This

- **HTTP requests** — How web communication works
- **HTML parsing** — Extracting data from web pages
- **CSS selectors** — Finding elements in HTML
- **Error handling** — Dealing with network issues
- **Data extraction** — Turning HTML into CSV
- **Web automation** — Building tools that interact with websites
- **Ethics in scraping** — Respecting data sources
- **Real-world data** — Getting actual data from the internet

## Extensions & Ideas

After mastering the basics:
- Scrape multiple pages (pagination)
- Scrape multiple websites
- Schedule scraper to run periodically
- Combine with Project 5 (generate reports from scraped data)
- Add filtering and processing
- Create a database instead of CSV
- Email results automatically

## Combining with Other Projects

This project pairs perfectly with earlier projects:
Web Scraper (Project 6)

↓

CSV file with extracted data

↓

Analytics Dashboard (Project 4)

↓

Beautiful visualizations

↓

Report Generator (Project 5)

↓

Professional report with insights

↓

Email client automatically
This is a complete data pipeline!

## Next Steps

After this project, I'll build:
- Project 7: Web App (interactive product)
- Project 8: API (services for others)
- Project 9: Database (structured data storage)
- Project 10: Complete SaaS (everything together)

---

Built as part of a 10-project product-building curriculum.