import duckdb
con = duckdb.connect('local_db.duckdb')
con.execute("CREATE SCHEMA IF NOT EXISTS main;")
tablas = ['website_sessions', 'orders', 'order_items', 'products', 'order_item_refunds', 'website_pageviews']
for t in tablas:
    con.execute(f"CREATE OR REPLACE TABLE main.{t} AS SELECT * FROM read_csv_auto('{t}.csv');")
    print(f"Tabla {t} cargada.")
con.close()
