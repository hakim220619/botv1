from datetime import datetime

def is_news_time():
    now = datetime.utcnow().hour
    return now in [12, 13]  # contoh