
import snowflake.connector
from getpass import getpass

def get_snowflake_connection():
    password = getpass("Enter your Snowflake password: ")

    conn = snowflake.connector.connect(
        connection_name="walmart",
        password=password
    )

    return conn

