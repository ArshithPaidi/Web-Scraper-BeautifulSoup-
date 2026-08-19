# 🌐 Web Scraper (BeautifulSoup)

## 👨‍💻 Internship Project Details

| Details | Information |
|---|---|
| **Intern ID** | CITS8573 |
| **Name** | ARSHITH PAIDI |
| **Duration** | 4 Weeks |
| **Project** | Web Scraper (BeautifulSoup) |
| **Programming Language** | Python |

## 📌 Project Overview

The **Web Scraper (BeautifulSoup)** is a Python-based project that extracts useful information from web pages automatically.

The project uses the **Requests** library to fetch web page content and **BeautifulSoup** to parse HTML and extract information such as page titles and hyperlinks.

## 🚀 Features

- 🌐 Fetches web page content
- 🔍 Parses HTML using BeautifulSoup
- 📄 Extracts webpage titles
- 🔗 Extracts hyperlinks
- 📊 Displays scraped information
- 🐍 Simple Python implementation
- 💾 Can be extended to save data into CSV or JSON

## 🛠️ Technologies Used

- Python 3
- Requests
- BeautifulSoup4
- HTML
- Visual Studio Code

## 📂 Project Structure

```text
Web-Scraper-BeautifulSoup/
├── web_scraper.py
├── README.md
└── requirements.txt
```

## 📦 Installation

```bash
pip install requests beautifulsoup4
```

Or:

```bash
pip install -r requirements.txt
```

## 💻 Source Code

Create a file named `web_scraper.py`:

```python
import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://example.com"

# Send request to the website
response = requests.get(url)

# Check whether request was successful
if response.status_code == 200:

    # Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract page title
    print("Page Title:")
    print(soup.title.text)

    print("\nLinks Found:")

    # Extract all links
    for link in soup.find_all("a"):
        href = link.get("href")
        text = link.get_text(strip=True)

        if href:
            print(f"{text} -> {href}")

else:
    print("Failed to retrieve the webpage.")
```

## ⚙️ How It Works

1. The program imports `requests` and `BeautifulSoup`.
2. A website URL is provided.
3. `requests.get()` sends a request to the website.
4. The HTML response is received.
5. BeautifulSoup parses the HTML content.
6. The webpage title is extracted.
7. Available hyperlinks are identified.
8. The link text and URL are displayed.

## ▶️ How to Run

### 1. Check Python

```bash
python --version
```

### 2. Install Required Libraries

```bash
pip install requests beautifulsoup4
```

### 3. Run the Program

```bash
python web_scraper.py
```

## 🖥️ Example Output

```text
Page Title:
Example Domain

Links Found:
More information -> https://www.iana.org/domains/example
```

## 📄 requirements.txt

```text
requests
beautifulsoup4
```

## 🎯 Project Objective

The main objective of this project is to develop a basic web scraping application using Python and BeautifulSoup. The project demonstrates how web pages can be accessed, parsed, and useful information can be extracted automatically.

## 📚 Learning Outcomes

Through this project, I learned:

- Python programming
- HTTP requests
- HTML structure
- Web scraping concepts
- BeautifulSoup library
- HTML parsing
- Extracting links and text
- Working with external web data
- Using Python libraries

## 🔮 Future Enhancements

- Extract data from multiple websites
- Save scraped data into CSV files
- Save scraped data into JSON files
- Add a graphical user interface
- Add keyword-based searching
- Extract tables from web pages
- Add improved error handling
- Add scheduled scraping

## ⚠️ Important Note

Web scraping should be performed responsibly. Always check a website's terms of service and `robots.txt`, respect rate limits, and avoid collecting private or restricted information.

## 👨‍💻 Author

**ARSHITH PAIDI**

**Intern ID:** CITS8573

**Duration:** 4 Weeks

**Project:** Web Scraper (BeautifulSoup)

**Language:** Python

---

⭐ **Thank you for visiting this project!**
