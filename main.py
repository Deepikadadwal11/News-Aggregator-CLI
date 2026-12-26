
from database import create_table, save_news, get_all_news
from scraper import fetch_news
from filters import (
    filter_by_keyword,
    filter_by_source,
    filter_by_date
)
from exporter import (
    export_to_csv,
    export_to_json,
    export_to_excel
)


def display_news(news_list):
    if not news_list:
        print("\nNo news articles found.")
        return

    print(f"\nTotal articles: {len(news_list)}")

    for index, news in enumerate(news_list, start=1):
        source, headline, url, date_added = news

        print(f"\n{index}. {headline}")
        print(f"Source: {source}")
        print(f"URL: {url}")
        print(f"Date Added: {date_added}")


def main():
    create_table()

    while True:
        print("\n========== NEWS AGGREGATOR CLI ==========")
        print("1. Fetch Latest News")
        print("2. View All Saved News")
        print("3. Search News by Keyword")
        print("4. Filter News by Source")
        print("5. Filter News by Date")
        print("6. Export News to CSV")
        print("7. Export News to JSON")
        print("8. Export News to Excel")
        print("9. Exit")

        choice = input("\nEnter your choice (1-9): ").strip()

        if choice == "1":
            news_list = fetch_news()

            if news_list:
                save_news(news_list)
                print("\nNews saved to database successfully.")

        elif choice == "2":
            news_list = get_all_news()
            display_news(news_list)

        elif choice == "3":
            keyword = input("Enter keyword to search: ").strip()

            if keyword:
                news_list = get_all_news()
                result = filter_by_keyword(news_list, keyword)
                display_news(result)
            else:
                print("Please enter a keyword.")

        elif choice == "4":
            source = input("Enter source name: ").strip()

            if source:
                news_list = get_all_news()
                result = filter_by_source(news_list, source)
                display_news(result)
            else:
                print("Please enter a source name.")

        elif choice == "5":
            selected_date = input(
                "Enter date (YYYY-MM-DD): "
            ).strip()

            news_list = get_all_news()
            result = filter_by_date(news_list, selected_date)
            display_news(result)

        elif choice == "6":
            news_list = get_all_news()
            export_to_csv(news_list)

        elif choice == "7":
            news_list = get_all_news()
            export_to_json(news_list)

        elif choice == "8":
            news_list = get_all_news()
            export_to_excel(news_list)

        elif choice == "9":
            print("\nThank you for using News Aggregator!")
            break

        else:
            print("\nInvalid choice. Please select 1-9.")


if __name__ == "__main__":
    main()
