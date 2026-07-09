from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    message = {
        "type": 'success',
        'title': "Welcome Back!",
        "text": "You have successfully logged in."
    }

    context = {
        'user_name': "Giorgi",
        "is_giorgi": False,
        "message": message,
    }

    return render(request, "templates_app/home.html", context)

def about(request):
    return render(request, 'templates_app/about.html')

def posts(request):
    sample_posts = [
        {'title': "First Post", 'date': '2025-04-05'},
        {'title': "Second Post", 'date': '2025-04-24'},
    ]

    context = {
        "posts": sample_posts,
    }

    return render(request, 'templates_app/posts.html', context)


from .models import Profile
def profile_list(request):
    profiles = Profile.objects.all()
    context = {"profiles": profiles}
    return render(request, "templates_app/profiles.html", context)



from .forms import ContactForm, EmployeeModelForm
from .models import Contact, Employee

def employee(request):
    if request.method == "POST":
        form = EmployeeModelForm(request.POST)
        if form.is_valid():
            form.save()
        
        return redirect("templates_app:employee")
    elif request.method == "GET":
        form = EmployeeModelForm()
        employees = Employee.objects.all()
        context = {
            "form": form,
            "employees": employees
        }
        return render(request, "templates_app/employee.html", context)
    

def edit_emp(request, emp_id):
    employee = Employee.objects.get(id=emp_id)
    employees = Employee.objects.all()

    if request.method == "POST":
        form = EmployeeModelForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect("templates_app:employee")
    else:
        form = EmployeeModelForm(instance=employee)

    context = {
        "form": form,
        "employee": employee,
        "employees": employees,
    }
    return render(request, "templates_app/edit_employee.html", context)

@login_required
def delete_emp(request, emp_id):
    employee = Employee.objects.get(id=emp_id)
    employee.delete()
    messages.success(request, "Employee deleted successfully.")
    return redirect("templates_app:employee")
    


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            # Save the contact information to the database
            Contact.objects.create(name=name, email=email, message=message)

            return redirect("contact")
        else:
            contacts = Contact.objects.all().order_by('-created_at')  
            return render(request, "templates_app/contact.html", {
                "form": form,
                "contacts": contacts
            })
    else:
        form = ContactForm()
        contacts = Contact.objects.all().order_by('-created_at')  # Order by most recent first
        context = {
            "form": form,
            "contacts": contacts
        }

        return render(request, "templates_app/contact.html", context)