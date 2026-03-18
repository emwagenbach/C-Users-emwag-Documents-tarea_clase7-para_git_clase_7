import duckdb

# 1. Conectar a tu archivo local
local_con = duckdb.connect('local_db.duckdb')

# 2. Tu token de MotherDuck (Cópialo aquí)
mi_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbWFpbCI6ImVtd2FnZW5iYWNoQGdtYWlsLmNvbSIsIm1kUmVnaW9uIjoiYXdzLXVzLWVhc3QtMSIsInNlc3Npb24iOiJlbXdhZ2VuYmFjaC5nbWFpbC5jb20iLCJwYXQiOiJXejM5Uk5JRFBDMUxseHpvdnFFbW50ZzVLX3ZhdjY0T2lZY0R5ZVRhRkRzIiwidXNlcklkIjoiZTA5NjQ2MjktYTEyYi00ZjVkLTk1OWMtYTEyMWNjNWRjYjE3IiwiaXNzIjoibWRfcGF0IiwicmVhZE9ubHkiOmZhbHNlLCJ0b2tlblR5cGUiOiJyZWFkX3dyaXRlIiwiaWF0IjoxNzczNzI1MTQ5fQ.ptvgdEXZVjSIMfvqucuuUYK6_e9bcg6resCKXG_wQTA"

print("Conectando a MotherDuck...")
local_con.execute(f"INSTALL motherduck; LOAD motherduck; SET motherduck_token='{mi_token}';")

# 3. Crear la base de datos en la nube y subir los datos
print("Creando base de datos 'airbyte_curso' en la nube...")
local_con.execute("ATTACH 'md:' AS cloud;")
local_con.execute("CREATE DATABASE IF NOT EXISTS cloud.airbyte_curso;")

print("Subiendo tablas a la nube... (esto puede tardar unos segundos)")
# Copiamos el contenido de tu esquema local 'main' a la nube
local_con.execute("COPY FROM DATABASE main TO cloud.airbyte_curso;")

print("¡Éxito! Tus datos ya están en MotherDuck bajo el nombre 'airbyte_curso'")
local_con.close()