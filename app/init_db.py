# import sqlite3
# import csv
# from pathlib import Path

# BASE_DIR = Path(__file__).resolve().parent
# CSV_FILE = BASE_DIR / "data/BMW Vehicle Inventory.csv"
# DB_FILE = BASE_DIR / "db/vehicles.db"
# TABLE_NAME = "vehicle"

# print(BASE_DIR,"BASE_DIR", DB_FILE)


# # ---------- TYPE INFERENCE ----------
# def infer_column_type(values):
#     is_int = True
#     is_float = True

#     for v in values:
#         if v == "" or v is None:
#             continue

#         try:
#             int(v)
#         except:
#             is_int = False

#         try:
#             float(v)
#         except:
#             is_float = False

#     if is_int:
#         return "INTEGER"
#     elif is_float:
#         return "REAL"
#     return "TEXT"


# # ---------- LOAD CSV ----------
# def load_csv():
#     with open(CSV_FILE, newline="", encoding="utf-8") as f:
#         reader = list(csv.reader(f))
#         headers = reader[0]
#         rows = reader[1:]
#     return headers, rows


# # ---------- CREATE TABLE ----------
# def create_table(conn, headers, rows):
#     columns_data = list(zip(*rows))
#     column_types = [infer_column_type(col) for col in columns_data]

#     columns_sql = ['id INTEGER PRIMARY KEY AUTOINCREMENT']

#     for name, dtype in zip(headers, column_types):
#         safe_name = name.strip().replace(" ", "_").lower()
#         columns_sql.append(f'"{safe_name}" {dtype}')

#     query = f"""
#         CREATE TABLE {TABLE_NAME} (
#             {', '.join(columns_sql)}
#         );
#     """

#     conn.execute(f"DROP TABLE IF EXISTS {TABLE_NAME}")
#     conn.execute(query)
#     conn.commit()

#     return column_types


# # ---------- INSERT DATA ----------
# def convert(value, dtype):
#     if value == "":
#         return None
#     if dtype == "INTEGER":
#         return int(value)
#     if dtype == "REAL":
#         return float(value)
#     return value


# def insert_data(conn, headers, rows, column_types):
#     col_names = [h.strip().replace(" ", "_").lower() for h in headers]

#     placeholders = ", ".join(["?"] * len(col_names))
#     query = f"""
#         INSERT INTO {TABLE_NAME} ({', '.join(col_names)})
#         VALUES ({placeholders})
#     """

#     processed_rows = [
#         tuple(convert(v, t) for v, t in zip(row, column_types))
#         for row in rows
#     ]

#     conn.executemany(query, processed_rows)
#     conn.commit()

# def view_data():
#     conn = sqlite3.connect(DB_FILE)
#     cursor = conn.cursor()

#     cursor.execute(f"SELECT * FROM {TABLE_NAME} LIMIT 10")

#     rows = cursor.fetchall()

#     for row in rows:
#         print(row)

#     conn.close()


# # ---------- MAIN ----------
# def main():
#     if not CSV_FILE.exists():
#         print("data.csv not found")
#         return

#     headers, rows = load_csv()

#     conn = sqlite3.connect(DB_FILE)

#     try:
#         column_types = create_table(conn, headers, rows)
#         insert_data(conn, headers, rows, column_types)
#     finally:
#         conn.close()

#     print("vehicle.db created successfully")
#     print(f"Location: {DB_FILE}")


# if __name__ == "__main__":
#     main()