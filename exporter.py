
import csv
import json
import os

EXPORT_FOLDER = "exports"

os.makedirs(EXPORT_FOLDER, exist_ok=True)


def export_to_csv(news_list):
    filename = os.path.join(EXPORT_FOLDER, "news.csv")

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Source", "Headline", "URL", "Date Added"])
        writer.writerows(news_list)

    print(f"CSV exported successfully: {filename}")


def export_to_json(news_list):
    filename = os.path.join(EXPORT_FOLDER, "news.json")

    data = [
        {
            "source": news[0],
            "headline": news[1],
            "url": news[2],
            "date_added": news[3]
        }
        for news in news_list
    ]

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print(f"JSON exported successfully: {filename}")


def export_to_excel(news_list):
    try:
        from openpyxl import Workbook

        filename = os.path.join(EXPORT_FOLDER, "news.xlsx")

        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "News"

        sheet.append(["Source", "Headline", "URL", "Date Added"])

        for news in news_list:
            sheet.append(list(news))

        workbook.save(filename)

        print(f"Excel exported successfully: {filename}")

    except ImportError:
        print("Please install openpyxl using: pip install openpyxl")
