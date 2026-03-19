from langchain_community.utilities import SQLDatabase

db = SQLDatabase.from_uri("sqlite:////Users/oj/AI DASHBOARD/app/db/vehicles.db")

print(f"Dialect: {db.dialect}")
print(f"Available tables: {db.get_usable_table_names()}")
print(f"Available tables: {db.get_table_info()}")
single_value = db.run("SELECT AVG(price) FROM vehicle;")
single_col = db.run("SELECT price FROM vehicle LIMIT 10")
single_row = db.run("SELECT model, price FROM vehicle LIMIT 1;")
mul_value = db.run("SELECT * FROM vehicle LIMIT 5;")
print(f"Available single_value: {single_value}")
print(f"Available single_col: {single_col}")
print(f"Available single_row: {single_row}")
print(f"Available mul_value: {mul_value}")


