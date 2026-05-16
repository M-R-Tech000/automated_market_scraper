import pandas as pd

def save_to_excel(raw_data, filename="market_research_report.xlsx"):
    df = pd.DataFrame(raw_data)
    df.dropna(subset=['Product Name'], inplace=True)
    if 'Price' in df.columns:
        df['Price'] = df['Price'].astype(str).str.replace('£', '').str.strip()
    df.to_excel(filename, index=False)