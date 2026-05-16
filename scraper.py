import requests
from bs4 import BeautifulSoup

def scrape_target_site(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            return []
            
        soup = BeautifulSoup(response.content, 'html.parser')
        products_list = []
        products = soup.find_all('article', class_='product_pod')
        
        for product in products:
            name = product.find('h3').find('a')['title'].strip() if product.find('h3') and product.find('h3').find('a') else "N/A"
            price = product.find('p', class_='price_color').text.strip() if product.find('p', class_='price_color') else "0"
            rating_class = product.find('p', class_='star-rating')
            rating = rating_class['class'][1] if rating_class and len(rating_class['class']) > 1 else "No Rating"
            
            products_list.append({
                "Product Name": name,
                "Price": price,
                "Rating": rating
            })
            
        return products_list
    except Exception:
        return []