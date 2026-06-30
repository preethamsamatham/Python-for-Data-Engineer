import pandas as pd
from sqlalchemy import create_engine, text
import snowflake.connector

print("\n### Step 1: Create & Populate Employees Table (Snowflake) ###\n")

sf_conn = snowflake.connector.connect(connection_name="PAPZGUL-NT81381")
engine = create_engine("snowflake://", creator=lambda: sf_conn)

with engine.begin() as conn:                    # begin() = auto-commits on exit
    conn.execute(text("USE ROLE ACCOUNTADMIN;"))   # a role that can WRITE
    conn.execute(text("USE WAREHOUSE COMPUTE_WH;"))
    conn.execute(text("USE DATABASE SNOWFLAKE_LEARNING_DB;"))
    conn.execute(text("USE SCHEMA PUBLIC;"))

    conn.execute(text("DROP TABLE IF EXISTS employees;"))
    conn.execute(text("""
        CREATE TABLE employees (
            id INT IDENTITY(1,1) PRIMARY KEY,
            name VARCHAR(100),
            department VARCHAR(50),
            salary DECIMAL(10,2),
            join_date DATE
        );
    """))
    conn.execute(text("""
        INSERT INTO employees (name, department, salary, join_date) VALUES
            ('Alice',   'HR',      60000, '2020-01-15'),
            ('Bob',     'Finance', 75000, '2019-03-10'),
            ('Charlie', 'IT',      90000, '2018-07-23'),
            ('David',   'HR',      62000, '2021-06-01'),
            ('Eve',     'Finance', 80000, '2022-09-12');
    """))
    print("Created and inserted.")

# fresh read on a new connection — proves it persisted
df = pd.read_sql("SELECT * FROM employees", engine)
print(df)


