import duckdb

mi_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbWFpbCI6ImVtd2FnZW5iYWNoQGdtYWlsLmNvbSIsIm1kUmVnaW9uIjoiYXdzLXVzLWVhc3QtMSIsInNlc3Npb24iOiJlbXdhZ2VuYmFjaC5nbWFpbC5jb20iLCJwYXQiOiJXejM5Uk5JRFBDMUxseHpvdnFFbW50ZzVLX3ZhdjY0T2lZY0R5ZVRhRkRzIiwidXNlcklkIjoiZTA5NjQ2MjktYTEyYi00ZjVkLTk1OWMtYTEyMWNjNWRjYjE3IiwiaXNzIjoibWRfcGF0IiwicmVhZE9ubHkiOmZhbHNlLCJ0b2tlblR5cGUiOiJyZWFkX3dyaXRlIiwiaWF0IjoxNzczNzI1MTQ5fQ.ptvgdEXZVjSIMfvqucuuUYK6_e9bcg6resCKXG_wQTA" # <--- PEGA TU TOKEN

try:
    # Conectamos a MotherDuck primero
    con = duckdb.connect(f"md:airbyte_curso?motherduck_token={mi_token}")
    
    # Traemos los datos desde tu archivo local
    print("Cargando datos desde local_db.duckdb...")
    con.execute("ATTACH 'local_db.duckdb' AS local_db;")
    
    # Creamos el esquema si no existe en la nube
    con.execute("CREATE SCHEMA IF NOT EXISTS main_marts;")
    
    # Copiamos las tablas específicas que pide el PDF
    tablas = ['fct_daily_sales', 'fct_channel_performance', 'obt_orders_enriched']
    
    for tabla in tablas:
        print(f"Subiendo {tabla}...")
        con.execute(f"CREATE OR REPLACE TABLE {tabla} AS SELECT * FROM local_db.main_marts.{tabla};")
    
    print("¡TODO LISTO! Datos subidos a MotherDuck.")
    con.close()
except Exception as e:
    print(f"Error: {e}")