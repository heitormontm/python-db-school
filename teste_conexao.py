import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        dbname="postgres",  # banco padrão, sempre existe
        user="postgres",
        password="postgres",
        client_encoding="latin1"
    )
    print("✅ Conectou no banco padrão!")
    conn.close()
except Exception as e:
    print("❌", type(e).__name__, "-", e)