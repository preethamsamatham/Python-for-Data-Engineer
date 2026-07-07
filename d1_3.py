import pandas as pd
from sqlalchemy import text
from d1_2 import engine   # setup + USE-context run automatically on import

# ============================================================
# Step 11: Ensure salary_k and salary_category columns exist
# Snowflake supports ADD COLUMN IF NOT EXISTS, so no SHOW COLUMNS
# parsing is needed (row[0] is the TABLE name in Snowflake, and
# names come back UPPERCASE - the MySQL-style check misfires).
# ============================================================
# with engine.connect() as conn:
#     conn.execute(text("ALTER TABLE employees ADD COLUMN IF NOT EXISTS salary_k DECIMAL(10,2)"))
#     conn.execute(text("ALTER TABLE employees ADD COLUMN IF NOT EXISTS salary_category VARCHAR(255)"))
#     conn.commit()
# print("\n### Step 11: Ensure salary_k and salary_category columns exist in the employees table ###\n")

# ============================================================
# Step 12: Update transformed columns in the original table
# The DataFrame comes from employees_transformed (written by
# d1_2 Step 10) - it already has salary_k and salary_category,
# so no need to redo the transforms here.
# ============================================================
# with engine.connect() as conn:
#     df = pd.read_sql(text("SELECT * FROM employees_transformed;"), conn)

#     for index, row in df.iterrows():
#         conn.execute(text("""
#             UPDATE employees SET salary_k = :salary_k, salary_category = :salary_category WHERE id = :id
#         """), {"salary_k": row["salary_k"],
#                "salary_category": row["salary_category"],
#                "id": row["id"]})
#     conn.commit()
# print("Transformed salary columns updated in 'employees' table.")

# new_employees = pd.DataFrame([
#     {"name": "Frank", "department": "IT", "salary": 95000, "join_date": "2023-05-15"},
#     {"name": "Grace", "department": "Finance", "salary": 88000, "join_date": "2022-11-23"}
# ])
# new_employees.to_sql("employees", con=engine, if_exists="append", index=False)
# print("\n### Step 13: New employees added to the employees table ###\n")


# with engine.connect() as conn:
#     conn.execute(text("UPDATE employees SET id = 6 WHERE id = 205"))
#     conn.execute(text("UPDATE employees SET id = 7 WHERE id = 206"))
#     conn.commit()
# print("Frank and Grace re-numbered to 6 and 7.")

print("\n#### Step 5: Optimizing query Performance  ####")

#Using Parameterized Queries to prevent SQL Injection and improve performance

def get_employee_by_department(department_name):
    query = text("SELECT * FROM employees WHERE department = :department_name;")
    with engine.connect() as conn:
        result = conn.execute(query, {"department_name": department_name})
        df_filtered = pd.DataFrame(result.fetchall(), columns=result.keys())
        return df_filtered

# #quick verification
# with engine.connect() as conn:
#     df_check = pd.read_sql(text("SELECT * FROM employees;"), conn)
#     print("\n### Verify: employees now carries the transformed columns ###\n")
#     print(df_check)

print(get_employee_by_department("Finance"))
#optimizing Query Execution using LIMIT and ORDER BY

query = text("SELECT * FROM employees ORDER BY salary DESC LIMIT 5;")
with engine.connect() as conn:
    result = conn.execute(query)
    df_top_salaries = pd.DataFrame(result.fetchall(), columns=result.keys())
    print("\n### Top 5 highest salaries in the employees table ###\n")
    print(df_top_salaries)
 

