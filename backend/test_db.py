from sqlalchemy import create_engine

DATABASE_URL = "mysql+pymysql://root:@localhost/discoverx"

try:
    engine = create_engine(DATABASE_URL)
    conn = engine.connect()
    print("✅ Connected Successfully!")
    conn.close()
except Exception as e:
    print("❌", e)