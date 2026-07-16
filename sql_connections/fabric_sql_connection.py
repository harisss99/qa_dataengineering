import pyodbc
import yaml
from config import config_variables_path

# Load the configuration file
def load_config():
    with open(config_variables_path, 'r') as file:
        return yaml.safe_load(file)

def get_sql_connection(config, database_name, server_name):
    target_config = config[server_name]
    # Build the ODBC connection string
    conn_str = (
        f"Driver={{ODBC Driver 18 for SQL Server}};"
        f"Server={target_config['credentials']['sql_server_url']};"
        f"Database={database_name};"
        f"Authentication=ActiveDirectoryServicePrincipal;" 
        f"UID={target_config['credentials']['client_id']};"  
        f"PWD={target_config['credentials']['client_secret']};"
    )

    # Establish the connection to SQL Server
    conn = pyodbc.connect(conn_str)
    print("Test db fabric Connection established successfully.")

    cursor = conn.cursor()

    return conn, cursor
