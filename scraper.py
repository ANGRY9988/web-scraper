import requests
from bs4 import BeautifulSoup

# Step 1: Choose a website to scrape (example: BBC News)
URL = "https://www.bbc.com/news"

try:
    # Step 2: Fetch the page
    response = requests.get(URL)
    response.raise_for_status()  # check for errors

    # Step 3: Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 4: Find headlines (BBC uses <h2> tags for many headlines)
    headlines = soup.find_all("h2")

    # Step 5: Write headlines to file
    with open("headlines.txt", "w", encoding="utf-8") as f:
        for i, h in enumerate(headlines, 1):
            text = h.get_text(strip=True)
            f.write(f"{i}. {text}\n")

    print("✅ Headlines saved to headlines.txt")

except Exception as e:
    print("Error:", e)
