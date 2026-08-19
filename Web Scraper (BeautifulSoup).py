import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://example.com"

# Send request to the website
response = requests.get(url)

# Check if request was successful
if response.status_code == 200:
    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all headings
    headings = soup.find_all("h1")

    print("Web Scraped Data:")
    for heading in headings:
        print(heading.get_text(strip=True))
else:
    print("Failed to access the website")