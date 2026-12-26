
from datetime import datetime


def filter_by_keyword(news_list, keyword):
    keyword = keyword.lower()

    return [
        news for news in news_list
        if keyword in news[1].lower()
    ]


def filter_by_source(news_list, source):
    source = source.lower()

    return [
        news for news in news_list
        if source in news[0].lower()
    ]


def filter_by_date(news_list, selected_date):
    try:
        datetime.strptime(selected_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD format.")
        return []

    return [
        news for news in news_list
        if news[3] and news[3][:10] == selected_date
    ]
