import requests
from bs4 import BeautifulSoup

# Function to scrape a website
def scrape_website(url):
    try:
        # Send a GET request to the URL
        response = requests.get(url)
        response.raise_for_status()  # Raise an error for bad status codes

        # Parse the HTML content using BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')

        # Example: Extract all the links on the page
        links = []
        for a_tag in soup.find_all('a', href=True):
            links.append(a_tag['href'])

        # Print the results
        print(f"Scraped {len(links)} links from {url}:")
        for link in links:
            print(link)

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

# Main function
if __name__ == "__main__":
    # URL to scrape
    url = input("Enter the URL to scrape: ")
    scrape_website(url)