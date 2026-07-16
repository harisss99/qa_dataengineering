import pyodbc
import yaml

from config import config_variables_path

# Load the configuration file
def load_config():
    with open(config_variables_path, 'r') as file:
        return yaml.safe_load(file)

def get_sql_connection(config):
    source_config = config['prod']
    # Connection string
    conn_str = (
        f"DRIVER={{ODBC Driver 18 for SQL Server}};"
        f"SERVER={source_config['credentials']['sql_server_url']};"
        f"DATABASE={source_config['credentials']['database_name']};"
        f"UID={source_config['credentials']['username']};"
        f"PWD={source_config['credentials']['password']};"
        f"TrustServerCertificate=yes;"
        f"Connection Timeout=30"
    )

    conn = pyodbc.connect(conn_str)
    print("Prod sql2 connection established successfully.")

    cursor = conn.cursor()

    return conn, cursor
