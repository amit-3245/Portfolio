from utils.db import get_db

db = get_db()

def get_portfolio():
    return db.portfolio.find_one({}, {"_id": 0})
