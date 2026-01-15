# Missouri Delinquent Property Tax Scraper

This project is a Python-based web scraper built using Selenium to collect publicly available delinquent property tax records from Missouri court websites.

The scraper focuses on properties with unpaid property taxes and extracts structured data such as owner details, property addresses, tax amounts owed, and the estimated duration of delinquency. It also generates Google Earth links for quick visual inspection of each property.

---

## 🔍 Data Collected

For each property record, the scraper collects:

- Owner name
- Property address
- Date sold
- Estimated years of back taxes (formatted as `X year Y months`)
- Judgment amount (tax owed)
- Google Earth search link for the address

All collected data is saved into a CSV file for easy review in Excel or Google Sheets.

---

## 🛠️ Tech Stack

- Python 3
- Selenium
- Google Chrome
- CSV (for data storage)

---

## ⚙️ How It Works

The website used for Jackson County does not expose a traditional paginated table or API.  
Instead, each property record is loaded individually through a form-based interface.

### How Jackson’s Search Page Is Handled

Jackson County’s delinquent tax system loads one property record per page and navigates between records using a sequential index parameter in the URL.

Rather than repeatedly clicking the “Next” button, the scraper directly accesses each record using a stable index-based URL structure:
```
/browseall.asp?index=0
/browseall.asp?index=1
/browseall.asp?index=2
...
```

The scraper iterates through these index values sequentially, loading one record at a time.  
A built-in delay is used between requests to remain gentle on the website and comply with public-access usage expectations.

This approach is reliable, avoids unnecessary page interactions, and allows the process to be paused or resumed safely.

---

## 🚦 Responsible Scraping

- Only publicly accessible data is collected
- No authentication, login, or private endpoints are used
- Requests are intentionally throttled with delays
- The scraper avoids aggressive or parallel requests
