# 📚 Book Scraper

> A robust Python web scraper for extracting book information from books.toscrape.com. Features configurable scraping, multiple output formats, and comprehensive error handling.

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🎯 Overview

Book Scraper is a production-ready Python application that automatically fetches book data including titles, authors, prices, ratings, and availability status. Built with respect for server resources and best practices, it includes polite request delays, comprehensive error handling, and flexible configuration options.

**Perfect for:** Data analysis, price monitoring, collection building, or research purposes.

---

## 📋 Table of Contents

- [Features](#-features)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Output Format](#-output-format)
- [Error Handling](#-error-handling)
- [Performance Tips](#-performance-tips)

---

## ✨ Features

- ✅ **Multi-page scraping** - Scrape single or multiple pages with configurable limits
- ✅ **Flexible output formats** - Export to CSV or Excel (.xlsx)
- ✅ **Configurable delays** - Respects server resources with customizable request delays
- ✅ **Robust error handling** - Graceful failure recovery and detailed logging
- ✅ **User-agent rotation** - Customizable browser user-agent strings
- ✅ **Comprehensive logging** - Track scraping progress and debug issues
- ✅ **Data validation** - Automatic data cleaning and standardization
- ✅ **Timeout protection** - Configurable request timeouts prevent hangs

---

## 📦 Requirements

- **Python:** 3.7 or higher
- **OS:** Windows, macOS, Linux

---

## 🚀 Installation

### 1. Clone or download the repository

```bash
cd book_scraper
```

### 2. Create a virtual environment (recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Verify installation

```bash
python main.py --help
```

---

## ⚙️ Configuration

Configure the scraper by editing `config.ini`:

```ini
[ScraperSettings]
base_url = https://books.toscrape.com/      # Website URL
request_delay = 1.0                         # Delay between requests (seconds)
timeout = 10                                # Request timeout (seconds)
max_pages = 3                               # Max pages to scrape (0 = all)

[OutputSettings]
output_format = csv                         # csv or excel
output_dir = data                           # Output directory
include_timestamp = yes                     # Add timestamp to filename

[UserAgent]
user_agent = Mozilla/5.0 (...)             # Browser user-agent string
```

### Configuration Options Explained

| Setting | Default | Description |
|---------|---------|-------------|
| `base_url` | books.toscrape.com | Target website to scrape |
| `request_delay` | 1.0 | Seconds to wait between requests (be respectful!) |
| `timeout` | 10 | Seconds to wait for server response |
| `max_pages` | 3 | Number of pages to scrape (0 = unlimited) |
| `output_format` | csv | Output file type: `csv` or `excel` |
| `output_dir` | data | Folder for saving results |
| `include_timestamp` | yes | Add timestamp to output filenames |

---

## 💻 Usage

### Basic Usage

```bash
python main.py
```

This will:
1. Load configuration from `config.ini`
2. Scrape book data from configured pages
3. Save results to `data/` directory with timestamp
4. Display scraping statistics

### Example Output

```
=== Book Scraper Started ===
[INFO] Fetching: https://books.toscrape.com/
[INFO] Successfully fetched: https://books.toscrape.com/
[INFO] Parsed 20 books from page 1

=== Scraping Completed ===
Total books scraped: 60
```

---

## 📁 Project Structure

```
book_scraper/
├── config.ini              # Configuration file (edit this!)
├── main.py                 # Entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── data/                  # Output files (auto-created)
│   └── books_[timestamp].csv
├── logs/                  # Application logs
│   └── scraper.log
└── src/
    ├── __init__.py
    ├── scraper.py         # Core scraping logic
    ├── config_loader.py   # Configuration handler
    └── utils.py           # Helper utilities
```

---

## 📊 Output Format

### CSV Output Example

```csv
title,author,price,rating,in_stock,url
A Light in the Attic,Will Evans,£51.77,Three,In stock,https://books.toscrape.com/...
Tipping the Velvet,Vivian Gornick,£53.74,One,In stock,https://books.toscrape.com/...
```

### Excel Output

Same data as CSV but in `.xlsx` format for spreadsheet applications.

---

## ⚠️ Error Handling

The scraper includes robust error handling for common issues:

| Error | Handling |
|-------|----------|
| Network timeout | Logged and skipped; continues with next request |
| HTTP errors | Caught and reported in logs |
| Parsing failures | Individual items skipped; batch continues |
| File I/O errors | Logged with helpful debug information |

**Check `logs/scraper.log` for detailed error information.**

---

## 🎯 Performance Tips

1. **Adjust `request_delay` based on target server:**
   - Use 1-2 seconds for public/demo sites
   - Use 2-5+ seconds for production sites

2. **Limit pages during testing:**
   ```ini
   max_pages = 1  # Test with 1 page first
   ```

3. **Monitor logs:**
   ```bash
   tail -f logs/scraper.log  # macOS/Linux
   Get-Content logs/scraper.log -Tail 20 -Wait  # PowerShell
   ```

4. **Use appropriate `timeout` value:**
   - Slow connections: 15-20 seconds
   - Fast connections: 5-10 seconds

---

## 📝 Notes

- **Respect robots.txt** - Always check if scraping is allowed
- **Follow terms of service** - Ensure your use complies with website policies
- **Be polite** - Use appropriate delays to avoid overloading servers
- **Test first** - Start with small `max_pages` value for testing

---

## 🤝 Contributing

Improvements and suggestions are welcome! Feel free to:
- Report bugs via issues
- Submit pull requests
- Suggest features

---

## 📄 License

This project is open source
