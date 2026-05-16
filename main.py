from scraper import scrape_target_site
from data_handler import save_to_excel

def run_bot():
    target_url = "https://books.toscrape.com/"
    extracted_data = scrape_target_site(target_url)
    if extracted_data:
        save_to_excel(extracted_data)

if __name__ == "__main__":
    run_bot()