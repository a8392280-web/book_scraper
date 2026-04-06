# 📚 Book Scraper

A Python web scraper designed to extract book information from [Books to Scrape](http://books.toscrape.com/). This project demonstrates web scraping best practices using Python.

## 🎯 Overview

Book Scraper is a Python application that automates the extraction of book data from the Books to Scrape website. It retrieves comprehensive book information including titles, authors, prices, ratings, and availability status. Perfect for data collection, analysis, or learning web scraping techniques.

## ✨ Features

- ✅ Scrapes comprehensive book data (title, author, price, rating, availability)
- ✅ Handles pagination automatically
- ✅ Error handling and retry logic
- ✅ Configurable scraping parameters
- ✅ Clean and structured data output
- ✅ Support for multiple export formats (CSV, JSON)
- ✅ Rate limiting to respect server resources

## 📋 Requirements

- Python 3.8+
- See `requirements.txt` for dependencies

## 🚀 Quick Start

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ahmed-x-dev/book_scraper.git
   cd book_scraper
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Usage

Run the scraper with:
```bash
python book_scraper.py
```

**With custom configuration:**
```bash
python book_scraper.py --config config.json
```

**Available options:**
```bash
python book_scraper.py --help
```

## 📁 Project Structure

```
book_scraper/
├── README.md                 # This file
├── requirements.txt          # Project dependencies
├── book_scraper.py          # Main scraper script
├── config.json              # Configuration file
└── output/                  # Output directory for scraped data
    ├── books.csv
    └── books.json
```

## ⚙️ Configuration

Edit `config.json` to customize scraping behavior:

```json
{
  "base_url": "http://books.toscrape.com/",
  "max_pages": 50,
  "timeout": 10,
  "delay": 1,
  "output_format": ["csv", "json"],
  "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}
```

### Configuration Options

| Option | Type | Description |
|--------|------|-------------|
| `base_url` | string | Target website URL |
| `max_pages` | integer | Maximum pages to scrape |
| `timeout` | integer | Request timeout in seconds |
| `delay` | float | Delay between requests in seconds |
| `output_format` | array | Export formats (csv, json) |
| `user_agent` | string | Custom user agent string |

## 📊 Output

The scraper generates data files in the `output/` directory:

- **books.csv** - Comma-separated values format
- **books.json** - JSON format for programmatic access

Example data structure:
```json
{
  "title": "A Light in the Attic",
  "author": "Anonymous",
  "price": "£51.77",
  "rating": 3,
  "availability": "In stock",
  "url": "http://books.toscrape.com/catalogue/..."
}
```

## 🛠️ Technologies Used

- **Requests** - HTTP library for fetching web pages
- **BeautifulSoup** - HTML parsing and data extraction
- **Pandas** - Data manipulation and export

## ⚠️ Legal & Ethical Notice

- Always check the website's `robots.txt` and terms of service
- Respect rate limits and don't overload servers
- Use appropriate delays between requests
- Respect copyright and data usage rights

## 📝 Example Usage

```python
from book_scraper import BookScraper

# Initialize scraper
scraper = BookScraper(config_file='config.json')

# Run scraper
books = scraper.scrape()

# Export data
scraper.export_to_csv('output/books.csv')
scraper.export_to_json('output/books.json')
```

## 🐛 Troubleshooting

**Connection timeout errors:**
- Increase the `timeout` value in config.json
- Check your internet connection

**Empty results:**
- Verify the website is accessible
- Check if the website's HTML structure has changed
- Increase `max_pages` or adjust selectors

**Rate limiting/429 errors:**
- Increase the `delay` value between requests
- Reduce `max_pages` value

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## 📄 License

This project is open source and available under the MIT License.

## ⚡ Tips & Best Practices

- Always use a virtual environment
- Review website ToS before scraping
- Implement proper error handling
- Cache responses when possible to avoid repeated requests
- Use rotating proxies if scraping large amounts of data
- Consider using headless browsers (Selenium/Playwright) for JavaScript-heavy sites

## 📞 Support & Questions

If you encounter any issues or have questions, please:
- Check existing issues on GitHub
- Create a new issue with detailed description
- Include error messages and steps to reproduce

---

**Happy scraping! 🚀**