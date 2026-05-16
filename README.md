# Automated Market Research & Data Extraction Bot

An advanced Python tool designed for Technical Virtual Assistants (VAs) to automate market research, competitor analysis, and data entry tasks. It automatically scrapes data, cleans it, and exports it into a professional Excel sheet.

## Features
- *Automated Scraping:* Extracts product names, prices, and ratings instantly.
- *Data Cleaning:* Automatically removes currency symbols and cleans missing values using Pandas.
- *Time Saving:* Converts hours of manual copy-pasting into a 5-second automated task.

## Project Structure
- scraper.py: Handles HTTP requests and HTML parsing.
- data_handler.py: Processes, cleans, and saves data to Excel.
- main.py: The core execution script.
- requirements.txt: List of dependencies.

## Setup & Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt