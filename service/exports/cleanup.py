from .db import pool


def delete_old_exports(conn, days=30):
    conn.execute("DELETE FROM exports WHERE created_at < now() - %s * interval '1 day'", (days,))


def run_once():
    with pool.connection() as conn:
        delete_old_exports(conn)
