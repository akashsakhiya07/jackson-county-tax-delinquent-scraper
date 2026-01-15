from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import csv
from datetime import datetime


# This function calculates how long the tax has been pending
# and returns it in a human-readable format like "1 year 5 months".
# We intentionally ignore days to keep the output clean and simple.
def calculate_years_months(date_sold_str):
    sold_date = datetime.strptime(date_sold_str, "%m/%d/%Y")
    today = datetime.now()

    years = today.year - sold_date.year
    months = today.month - sold_date.month

    # If the current month is earlier than the sold month,
    # the full year is not completed yet.
    if months < 0:
        years -= 1
        months += 12

    return f"{years} year {months} months"

# Chrome options setup
# Starting the browser maximized helps avoid layout / visibility issues
options = Options()
options.add_argument("--start-maximized")

# Launch Chrome using Selenium
driver = webdriver.Chrome(options=options)

# Keeping current year available (used earlier, harmless to keep)
current_year = datetime.now().year

# Create the CSV file where all scraped data will be stored
# UTF-8 encoding ensures special characters don’t break the file
with open("jackson_county_test_100.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    # CSV header
    writer.writerow([
        "Index",
        "Owner",
        "Property Address",
        "Date Sold",
        "Years Pending",
        "Judgment Amount",
        "Google Earth Link"
    ])

    # Loop through all available records using index-based URLs
    # Index starts from 0 and goes up to the last known record
    for index in range(0, 100):
        url = f"https://www.16thcircuit.org/courtapps/dlt/browseall.asp?index={index}"
        driver.get(url)

        # Small delay to stay gentle on the website
        time.sleep(2)

        try:
            # Extract owner name
            owner = driver.find_element(
                By.XPATH,
                "//td[@class='labels' and normalize-space()='Owner']/following-sibling::td[@class='datafield']"
            ).text
 
            # Extract property address (spread across multiple table cells)
            address_row = driver.find_element(
                By.XPATH,
                "//td[@class='labels' and contains(normalize-space(),'Property Address')]/parent::tr"
            )
            address_cells = address_row.find_elements(By.XPATH, ".//td[@class='datafield']")
            property_address = " ".join([cell.text for cell in address_cells]).strip()

            # Extract the Date Sold value
            date_sold = driver.find_element(
                By.XPATH,
                "//td[@class='labels' and contains(normalize-space(),'Date Sold')]/following-sibling::td[@class='datafield']"
            ).text

            # Calculate how long the tax has been pending
            years_pending = calculate_years_months(date_sold)

            # Judgment amount represents the total tax owed
            judgment = driver.find_element(
                By.XPATH,
                "//div[normalize-space()='Judgment']/ancestor::td/following-sibling::td[@class='datafield']"
            ).text

            # Generate a Google Earth search link for quick visual inspection
            address_for_url = property_address.replace(" ", "+")
            google_earth_link = f"https://earth.google.com/web/search/{address_for_url}"

            # Write one complete record to the CSV file
            writer.writerow([
                index,
                owner,
                property_address,
                date_sold,
                years_pending,
                judgment,
                google_earth_link
            ])

            print(f"Saved index {index}")

        except Exception as e:
            # If any record fails, log the error and continue
            # This ensures one bad record does not stop the full run
            print(f"Error at index {index}: {e}")

# Close the browser after scraping is complete
driver.quit()
print("\nCSV updated with Years Pending column")