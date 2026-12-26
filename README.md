# 📰 News Aggregator CLI

A Python-based command-line application that collects news headlines from multiple online sources, stores them in an SQLite database, filters articles and exports news data into different file formats.

## 🚀 Features

- Fetch latest news headlines from multiple RSS sources.
- Collect news from BBC, The Guardian and NPR.
- Store news articles using SQLite database.
- Avoid duplicate headlines.
- Search news using keywords.
- Filter news by source.
- Filter saved news by date.
- Export news into CSV format.
- Export news into JSON format.
- Export news into Excel format.
- Interactive command-line interface.

## 🛠️ Technologies Used

- Python
- SQLite
- Requests
- XML Parsing
- CSV
- JSON
- OpenPyXL
- Git and GitHub

## 📁 Project Structure

```text
News_Aggregator_CLI/
│
├── main.py
├── scraper.py
├── database.py
├── filters.py
├── exporter.py
├── requirements.txt
├── .gitignore
│
└── exports/
```

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/News-Aggregator-CLI.git
```

**2. Navigate to the project directory**

```bash
cd News-Aggregator-CLI
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

Run the following command:

```bash
python main.py
```

## 📋 Available Operations

| Option | Function |
|---|---|
| 1 | Fetch Latest News |
| 2 | View All Saved News |
| 3 | Search News by Keyword |
| 4 | Filter News by Source |
| 5 | Filter News by Date |
| 6 | Export to CSV |
| 7 | Export to JSON |
| 8 | Export to Excel |
| 9 | Exit |

## 📤 Export Formats

The application supports three export formats:

- CSV – For spreadsheet applications.
- JSON – For structured data storage.
- Excel – For viewing and analyzing news data.

Exported files are saved in the `exports/` directory.

## 🎯 Project Objective

The main objective of this project is to demonstrate Python programming, web scraping through RSS feeds, database management, data filtering, file handling and command-line application development.
