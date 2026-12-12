import psycopg

from steele.config import get_database_url


def get_connection():
    return psycopg.connect(
        get_database_url(),
        sslmode="require",
        connect_timeout=10,
    )


if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT current_database(), version();")
            database, version = cur.fetchone()

            print("Agent Steele connected successfully.")
            print(f"Database: {database}")
            print(f"Version: {version}")