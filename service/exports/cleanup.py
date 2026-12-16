import time

from .db import pool

DAY = 24 * 60 * 60


def delete_old_exports(conn, days=30):
    conn.execute("DELETE FROM exports WHERE created_at < now() - %s * interval '1 day'", (days,))


def main():
    while True:
        with pool.connection() as conn:
            delete_old_exports(conn)
        time.sleep(DAY)


if __name__ == "__main__":
    main()
