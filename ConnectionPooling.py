import pandas as pd
from sqlalchemy import NullPool, create_engine, text
import snowflake.connector
import time
from sqlalchemy.pool import QueuePool

def new_snowflake_connection():
    return snowflake.connector.connect(connection_name="PAPZGUL-NT81381")

# Step 1: Establish Connection WITHOUT Connection Pooling
engine_no_pool = create_engine("snowflake://", creator=new_snowflake_connection, poolclass=NullPool)
print("Connected to Snowflake With No Pooling!")

# Step 2: Establish Connection WITH Connection Pooling
engine_pool = create_engine("snowflake://", creator=new_snowflake_connection, poolclass=QueuePool, pool_size=5, max_overflow=10)
print("Connected to Snowflake using connection pooling successfully!")

with engine_pool.begin() as conn:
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
    conn.execute(text("""
                      INSERT INTO employees (name, department, salary, hire_date) VALUES
            (:name, :department, :salary, :hire_date)
    """), employees_data)
print("Sample employee records inserted successfully!")

# Step 4: Function to Fetch Data WITHOUT Connection Pooling
def fetch_data_no_pool():
    query = text("SELECT * FROM SNOWFLAKE_LEARNING_DB.PUBLIC.employees;")
    with engine_no_pool.connect() as conn:
        result = conn.execute(query)
        df = pd.DataFrame(result.fetchall(), columns=result.keys())
    return df

# Step 5: Function to Fetch Data WITH Connection Pooling
def fetch_data_with_pool():
    query = text("SELECT * FROM SNOWFLAKE_LEARNING_DB.PUBLIC.employees;")
    with engine_pool.connect() as conn:
        result = conn.execute(query)
        df = pd.DataFrame(result.fetchall(), columns=result.keys())
    return df


# Step 6: Measure Execution Time WITHOUT Connection Pooling
start_time = time.time()
print("\nFetching data WITHOUT connection pooling:")
for _ in range(5):  # Simulating multiple queries without pooling
    df_no_pool = fetch_data_no_pool()
    print(df_no_pool.head())  # Display first few rows for each request
end_time = time.time()
time_no_pool = end_time - start_time
print(f"Time taken WITHOUT connection pooling: {time_no_pool:.4f} seconds")

# Step 7: Measure Execution Time WITH Connection Pooling
start_time = time.time()
print("\nFetching data WITH connection pooling:")
for _ in range(5):  # Simulating multiple queries with pooling
    df_pool = fetch_data_with_pool()
    print(df_pool.head())  # Display first few rows for each request
end_time = time.time()
time_with_pool = end_time - start_time
print(f"Time taken WITH connection pooling: {time_with_pool:.4f} seconds")

# Compare Performance
improvement = ((time_no_pool - time_with_pool) / time_no_pool) * 100
print(f"\nConnection pooling improved query execution by {improvement:.2f}%.")
print("\nConnection pooling demonstration completed.")

