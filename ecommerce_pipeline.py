from prefect import flow, task
from prefect_dbt.cli.commands import DbtCoreOperation

@task(name="Transform with dbt")
def transform():
    # Esto ejecuta dbt deps y dbt run automáticamente
    DbtCoreOperation(
        commands=["dbt deps", "dbt run"],
        project_dir=".",
        profiles_dir="C:/Users/emwag/.dbt" # Asegúrate de que esta sea tu ruta
    ).run()

@flow(name="Ecommerce ELT Pipeline Local")
def ecommerce_pipeline():
    print("Iniciando pipeline local...")
    transform()
    print("¡Pipeline completado!")

if __name__ == "__main__":
    ecommerce_pipeline()