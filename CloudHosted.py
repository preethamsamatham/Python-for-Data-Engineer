import pandas as pd
from sqlalchemy import create_engine, text
import snowflake.connector

# Step 1:Establish a connection to Snowflake
sf_conn = snowflake.connector.connect(connection_name="PAPZGUL-NT81381")
engine = create_engine("snowflake://", creator=lambda: sf_conn) 
print("Connected to Snowflake successfully!")

# Step 2:Drop and Recreate the employees table
with engine.begin() as conn:
    conn.execute(text("USE ROLE ACCOUNTADMIN;"))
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
            hire_date DATE
        );
        """))
    print("Employees table dropped and recreated successfully!")

#Insert 20 Sample Employee Records
employees_data = [
    {"name": f"Employee {i}", "department": f"Department {i%5}", "salary": 50000 + (i * 1000),
      "hire_date": f"202{(i%3)+1}-0{(i%9)+1}-15"} 
    for i in range(1,21)
]
with engine.begin() as conn:
    conn.execute(text("""
                      INSERT INTO employees (name, department, salary, hire_date) VALUES
            (:name, :department, :salary, :hire_date)
    """), employees_data)
print("Sample employee records inserted successfully!")

#Step 3: Define Function for Pagination using OFFSET and LIMIT 
def fetch_data_with_pagination(limit, offset):
    query = text("SELECT * FROM employees LIMIT :limit OFFSET :offset;")
    with engine.connect() as conn:
        result = conn.execute(query, {"limit": limit, "offset": offset})
        df = pd.DataFrame(result.fetchall(), columns=result.keys())
    return df

#Step 4: Fetch Large Dataset in chunks (Batch Processing)
chunk_size = 5
offset = 0
print("\nFetching data batches using OFFSET:")
while True:
    df_chunk = fetch_data_with_pagination(chunk_size, offset)
    if df_chunk.empty:
        break
    print(f"\nBatch{offset//chunk_size + 1}:")
    print(df_chunk)
    offset += chunk_size

print("\nAll data fetched in batches processing!")    