from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Employee
from .forms import EmployeeForm



@login_required
# Show all employees in table format
def employee_list(request):
    employees = Employee.objects.all().order_by("emp_id")
    return render(request, "employees/employee_list.html", {"employees": employees})


@login_required
# View one employee details (Read)
def employee_detail(request, emp_id):
    employee = get_object_or_404(Employee, emp_id=emp_id)
    return render(request, "employees/employee_detail.html", {"employee": employee})


@login_required
# Add a new employee (Create)
def employee_create(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("employee_list")
    else:
        form = EmployeeForm()

    return render(request, "employees/employee_form.html", {"form": form})


@login_required
# Update existing employee (Update)
def employee_update(request, emp_id):
    employee = get_object_or_404(Employee, emp_id=emp_id)

    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect("employee_list")
    else:
        form = EmployeeForm(instance=employee)

    return render(request, "employees/employee_form.html", {"form": form})


@login_required
# Delete employee after confirmation (Delete)
def employee_delete(request, emp_id):
    employee = get_object_or_404(Employee, emp_id=emp_id)
    if request.method == "POST":
        employee.delete()
        return redirect("employee_list")
    return render(request, "employees/employee_confirm_delete.html", {"employee": employee})

@login_required
# AI Feature: Suggest role based on skills entered by user
def suggest_role(request):
    role = None

    role_map = {
        "python": "Python Developer",
        "django": "Python Developer",
        "flask": "Python Developer",
        "java": "Java Developer",
        "spring": "Java Developer",
        "html": "Frontend Developer",
        "css": "Frontend Developer",
        "javascript": "Frontend Developer",
        "react": "Frontend Developer",
        "sql": "Data Analyst",
        "excel": "Data Analyst",
        "powerbi": "Data Analyst",
        "testing": "QA Engineer",
        "selenium": "QA Engineer",
        "aws": "DevOps Engineer",
        "docker": "DevOps Engineer",
        "kubernetes": "DevOps Engineer",
        "network": "Network Engineer",
    }

    if request.method == "POST":
        skills = request.POST.get("skills", "").lower()

        for key in role_map:
            if key in skills:
                role = role_map[key]
                break

        if role is None:
            role = "No matching role found"

    return render(request, "employees/employee_suggest_role.html", {"role": role})
