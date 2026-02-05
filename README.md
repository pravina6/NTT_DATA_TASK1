**Employee Management System**



&nbsp;**1. Objectives**



* This project is a web-based Employee Management System developed using Python and Django.
* It allows authenticated users to Add, View, Update, and Delete employee records.
* An AI-based Role Suggestion feature is included, which predicts the employee’s role based on the skills entered.
* This project was developed as part of the Python \& Django Assessment.



**2. Features Implemented**



 **1. Employee CRUD Operations**



* Add new employee
* View employee list
* View employee details
* Update employee details
* Delete employee record



**2. Django ORM**



* Employee data stored using Django Models
* SQLite database used
* Django Admin for backend management



**3.Authentication**



* Login and Logout system
* Only logged-in users can access pages



**4.AI Feature – Role Suggestion**



The system suggests a role based on the skills entered by the user.

|Skills Entered|Suggested Role|
|-|-|
|Python , Django|Python Developer|
|Recruitment|HR Executive|
|Excel , Accounting|Analyst|



**5. AI Logic Explanation**



* The AI feature checks keywords from the skills entered and maps them to predefined job roles using Python logic.
* This demonstrates a simple AI-based decision-making feature inside a Django application.



**6.Technologies Used**



* Python 3
* Django
* HTML
* CSS
* SQLite Database



**7.Project Structure**





employee\_management/

│

├── employees/

│   ├── models.py

│   ├── views.py

│   ├── urls.py

│   ├── forms.py

│   └── templates/

│

├── screenshots/

├── db.sqlite3

├── manage.py

└── README.md



**8.Application Screenshots**



🔐 Login Page



<img width="1920" height="1008" alt="login" src="https://github.com/user-attachments/assets/087de043-3abd-4bf1-8568-e14cedc88002" />




📋 Employee List Page



!\[Employee List](screenshots/employee\_list.png)



➕ Add Employee Page



!\[Add Employee](screenshots/add\_employee.png)



🤖 AI Role Suggestion



!\[AI Suggest](screenshots/ai\_suggest.png)



🛠️ Django Admin Backend



!\[Admin Panel](screenshots/admin\_panel.png)



**9. How to Run This Project**



**Step 1** — Open terminal in project folder



**Step 2** — Activate virtual environment Windows





&nbsp;           **venv\\Scripts\\activate**



**Step 3** — Install Django



&nbsp;          **pip install django**



**Step 4** — Apply migrations



&nbsp;       **python manage.py migrate**



**Step 5** — Create admin user (first time only)



&nbsp;       **python manage.py createsuperuser**



**Step 6** — Run the server



&nbsp;       **python manage.py runserver**



**Step 7** — Open in browser



&nbsp;       **http://127.0.0.1:8000/**



**Step 8** - open the Admin panel:



&nbsp;       **http://127.0.0.1:8000/admin**



**10. Sample Employee Data**

|Employee ID |Name   |Department|Role               |Experience|Skills            |Email           | 

|EMP001      |Maya R |     IT   |  Python Developer |      3   |  Python, Django  | maya@email.com |

| EMP002     | Arjun |     HR   |    HR Executive   |      5   |   Recruitment    | arjun@email.com|

| EMP003     | Meena |   Finance|    Analyst        |      4   | Excel, Accounting| meena@email.com|



**11.Conclusion**



This project demonstrates how Django can be used to build a complete web application integrated with a simple AI-based feature for intelligent role prediction.

