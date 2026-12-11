import streamlit as st

# ========================================
# 1 PARENT CLASS
# ========================================

class Employee:

    def __init__(self, emp_id, name, age, department, salary, emp_type):

        self.emp_id = emp_id
        self.name = name
        self.age = age
        self.department = department
        self.salary = salary
        self.emp_type = emp_type

    def display_details(self):

        return {
            "Employee ID": self.emp_id,
            "Name": self.name,
            "Age": self.age,
            "Department": self.department,
            "Salary": self.salary,
            "Employee Type": self.emp_type
        }

# ========================================================
# 2.CHILD CLASS
# ========================================================

class PermanentEmployee(Employee):

    def __init__(self, emp_id, name, age, department, salary):

        super().__init__(
            emp_id, name, age, department, salary, "Permanent"
        )

# =========================================================
# 3.CHILD CLASS
# =========================================================

class ContractEmployee(Employee):

    def __init__(self, emp_id, name, age, department, salary):

        super().__init__(
            emp_id, name, age, department, salary, "Contract"
        )

# ==========================================================
# 4.EMPLOYEE MANAGEMENT CLASS
# ==========================================================

class EmployeeManagement:

    def __init__(self):
        self.employees = []
        self.load_employees()


    # LOAD EMPLOYEE
    def load_employees(self):

        with open("employees.txt", "r") as file:

           for line in file:
               d = line.strip().split(",")

               if len(d) == 6:

                  emp = Employee(
                      int(d[0]), d[1], int(d[2]),
                      d[3], float(d[4]), d[5]
                  )

                  self.employees.append(emp)

    # ADD EMPLOYEE
    def add_employee(self, emp):
        with open("employees.txt", "a") as file:
            file.write(f"{emp.emp_id},{emp.name},{emp.age},{emp.department},{emp.salary},{emp.emp_type}\n")

    # VIEW EMPLOYEES
    def view_employees(self):
        with open("employees.txt", "a") as file:
            pass

        with open("employees.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                st.write(data)

     # SEARCH EMPLOYEE
    def search_employee(self, emp_id):
        with open("employees.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                if data[0] == str(emp_id):
                    return data
        return None

    # UPDATE EMPLOYEE
    def update_employee(self, emp_id, new_name, new_salary, department, emp_type):
        with open("employees.txt", "r") as file:
            lines = file.readlines()

        with open("employees.txt", "w") as file:
            for line in lines:
                data = line.strip().split(",")
                if data[0] == str(emp_id):
                    data[1] = new_name
                    data[3] = department
                    data[4] = str(new_salary)
                    data[5] = emp_type
                file.write(",".join(data) + "\n")

     # DELETE EMPLOYEE
    def delete_employee(self, emp_id):
        with open("employees.txt", "r") as file:
            lines = file.readlines()

        with open("employees.txt", "w") as file:
            for line in lines:
                data = line.strip().split(",")
                if data[0] != str(emp_id):
                    file.write(line)

        self.employees = []
        self.load_employees()
# =================================================================
# 5 STREAMLIT CONFIGURATION
# =================================================================

st.set_page_config(
    page_title="Employee Management System",
    page_icon="👨‍💼",
    layout="wide"
)

st.title("👨‍💼 Employee Management System")

st.write("Manage Employee Records")

# ==================================================================
# 6 CREATE OBJECT
# ==================================================================

manager = EmployeeManagement()

# ===================================================================
# 7 SIDEBAR MENU
# ===================================================================

st.sidebar.title("Main Menu")

menu = st.sidebar.selectbox(

    "Select Option",

    [
        "Dashboard",
        "Add Employee",
        "View Employees",
        "Search Employee",
        "Update Employee",
        "Delete Employee"
    ]
)

# ==============================================================
# 8 ADD EMPLOYEE
# ==============================================================

if menu == "Add Employee":

    st.subheader("Add New Employee")

    emp_id = st.number_input("Employee ID", min_value=1, step=1)
    name = st.text_input("Employee Name")
    age = st.number_input("Age", min_value=18, step=1)
    department = st.selectbox("Department",
            ["IT", "HR", "Finance", "Marketing", "Sales"])
    salary = st.number_input("Salary", min_value=0.0)
    emp_type = st.selectbox("Employee Type", ["Permanent", "Contract"])

    if st.button("Add Employee"):

        if emp_type == "Permanent":
            emp = PermanentEmployee(emp_id, name, age, department, salary)
        else:
            emp = ContractEmployee(emp_id, name, age, department, salary)

        manager.add_employee(emp)
        st.success("Employee Added Successfully!")


# ==============================================================================
# 9 VIEW EMPLOYEE
# ==============================================================================

elif menu == "View Employees":

    st.subheader("All Employees")

    st.table([emp.display_details()
        for emp in manager.employees])


# ==============================================================================
# 10 SEARCH EMPLOYEE
# ==============================================================================

elif menu == "Search Employee":

    st.subheader("Search Employee")

    emp_id = st.number_input("Enter Employee ID", min_value=1, step=1)

    if st.button("Search"):
        result = manager.search_employee(emp_id)
        st.table([result] if result else [])


# ================================================================================
# 11 UPDATE EMPLOYEE
# ================================================================================

elif menu == "Update Employee":

    st.subheader("Update Employee")

    emp_id = st.number_input("Enter Employee ID", min_value=1, step=1)
    new_name = st.text_input("New Name")
    new_salary = st.number_input("New Salary", min_value=0.0)
    department = st.selectbox(
        "Department",
        ["IT", "HR", "Finance", "Marketing", "Sales"]
    )
    emp_type = st.selectbox(
        "Employee Type",
        ["Permanent", "Contract"]
    )

    if st.button("Update"):
        manager.update_employee(emp_id, new_name, new_salary,department,emp_type)
        st.success("Employee Updated Successfully!")


# =================================================================================
# 12 DELETE EMPLOYEE
# =================================================================================

elif menu == "Delete Employee":

    st.subheader("Delete Employee")

    emp_id = st.number_input("Enter Employee ID", min_value=1, step=1)

    if st.button("Delete"):
        manager.delete_employee(emp_id)
        st.success("Employee Deleted Successfully!")