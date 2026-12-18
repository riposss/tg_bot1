from db.database import get_db
from db.queries import GET_HISTORY


def get_history(telegram_id: int):
    conn = get_db()
    rows = conn.execute(GET_HISTORY, (telegram_id, )).fetchall()
    conn.close()
    return [dict(r) for r in rows]