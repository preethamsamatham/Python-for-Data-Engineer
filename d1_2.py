import pandas as pd
from sqlalchemy import create_engine, text
import snowflake.connector

# ============================================================
# SHARED SETUP — runs on import too (this is what d1_3 needs)
# ============================================================
sf_conn = snowflake.connector.connect(connection_name="PAPZGUL-NT81381")
engine = create_engine("snowflake://", creator=lambda: sf_conn)

# Set context so Snowflake knows which database/schema to use.
# creator=lambda reuses the same underlying connection, so this
# context applies to every later engine.connect() as well.
with engine.connect() as conn:
    conn.execute(text("USE ROLE ACCOUNTADMIN;"))
    conn.execute(text("USE WAREHOUSE COMPUTE_WH;"))
    conn.execute(text("USE DATABASE SNOWFLAKE_LEARNING_DB;"))
    conn.execute(text("USE SCHEMA PUBLIC;"))

# ============================================================
# DEMO STEPS — run ONLY when executing this file directly:
#   python d1_2.py        -> everything below runs
#   from d1_2 import ...  -> everything below is SKIPPED
# ============================================================
if __name__ == "__main__":
    with engine.connect() as conn:
        # 2 Using Parameterized Queries for Security
        df_filtered = pd.read_sql(
            text("SELECT * FROM employees WHERE department = :dept"),
            conn,
            params={"dept": "HR"}
        )
        print("\n### Step 2: Filter Employees by Department (HR) ###\n")
        print(df_filtered)

        df_optitimized = pd.read_sql(
            text("SELECT * FROM employees;"),
            conn,
            dtype={"id": "int", "salary": "float"}
        )
        print("Data loaded with specified column type")
        print(df_optitimized)

        df_filtered_salary = df_filtered[df_filtered["salary"] > 70000]
        print("\n### Step 3: Filter Employees with Salary > 70000 ###\n")
        print(df_filtered_salary)

        # filtering: Select employees who joined after 2020-01-01
        df_filtered_join_date = pd.read_sql(
            text("SELECT * FROM employees WHERE join_date > :join_date"),
            conn,
            params={"join_date": "2020-01-01"}
        )
        print("\n### Step 4: Filter Employees who joined after 2020-01-01 ###\n")
        print(df_filtered_join_date)

        df_optitimized["join_date"] = pd.to_datetime(df_optitimized["join_date"])
        df_filtered_join_date = df_optitimized[df_optitimized["join_date"] > pd.to_datetime("2020-01-01")]
        print("\n### Step 5: Filter Employees who joined after 2020-01-01 using Pandas ###\n")
        print(df_filtered_join_date)

        # Aggregation: Calculate average salary by department
        df_avg_salary = df_optitimized.groupby("department")["salary"].mean().reset_index()
        print("\n### Step 6: Calculate Average Salary by Department ###\n")
        print(df_avg_salary)

        # Aggregation: Calculate total salary payout by department
        df_total_salary = df_optitimized.groupby("department")["salary"].sum().reset_index()
        print("\n### Step 7: Calculate Total Salary Payout by Department ###\n")
        print(df_total_salary)

        df_optitimized["salary_k"] = df_optitimized["salary"] / 1000
        print("\n### Step 8: Convert Salary to Thousands ###\n")
        print(df_optitimized)

        df_optitimized["salary_category"] = df_optitimized["salary"].apply(
            lambda x: "High" if x > 75000 else "Medium" if x > 60000 else "Low")
        print("\n### Step 9: Categorize Employees based on Salary ###\n")
        print(df_optitimized)

        print("\n### Step 10: Save the final DataFrame to a new table in Snowflake ###\n")
        df_optitimized.to_sql("employees_transformed", con=engine,
                              if_exists="replace", index=False)
        print("Transformed data exported to Snowflake table 'employees_transformed' successfully.")
