from django.shortcuts import render, redirect, get_object_or_404
from .models import CrudUser
from django.contrib.auth.decorators import login_required
import sys
from django.core.paginator import Paginator

def employee_login(request):
    
    return render(request,'employee-login.html')

def employee_reg(request):
    return render(request,'employee-registration.html')

@login_required
def employee_list(request):
    employees = CrudUser.objects.all().order_by('-id')
    paginator = Paginator(employees, 3)  # Show 5 employees per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    total_pages = page_obj.paginator.num_pages
    return render(request,'employee-list.html', {'employees': page_obj,'totalPagelist': [n+1 for n in range(total_pages)]})

def employee_create(request):
    if request.method == 'POST':
        
        name = request.POST.get('name').strip()
        email = request.POST.get('email').strip()
        address = request.POST.get('address').strip()
        user_photo = request.FILES.get('user_photo')
        password = request.POST.get('password').strip()

        if not name:
            return render(request, 'employee-registration.html', {'error_name': True,'name': name, 'email': email, 'address': address})
        if not email:
            return render(request, 'employee-registration.html', {'error_email': True,'name': name, 'email': email, 'address': address})
        if not address:
            return render(request, 'employee-registration.html', {'error_address': True,'name': name, 'email': email, 'address': address})
        if not user_photo:
            return render(request, 'employee-registration.html', {'error_photo': "Please upload a photo.",'name': name, 'email': email, 'address': address})
        else:
            allowed_extensions = ['jpg', 'jpeg', 'png']

            extension = user_photo.name.rsplit('.', 1)[-1].lower()

        if extension not in allowed_extensions:
            return render(request, 'employee-registration.html', {'error_photo': "Only JPG, JPEG and PNG images are allowed.",'name': name, 'email': email, 'address': address})
            
        elif user_photo.size > 2 * 1024 * 1024:
            return render(request, 'employee-registration.html', {'error_photo': "Image size must be less than 2 MB.",'name': name, 'email': email, 'address': address})

        if not password:
            return render(request, 'employee-registration.html', {'error_password': True,'name': name, 'email': email, 'address': address})
        e_user = CrudUser(name=name, email=email, address=address, user_photo=user_photo, password=password)
        e_user.save()
    return redirect('employee_list')

def employee_edit(request, id):
    employee = CrudUser.objects.get(id=id)
    return render(request,'employee-edit.html', {'employee': employee})

def employee_edit_save(request, id):
    employee = CrudUser.objects.get(id=id)
    if request.method == 'POST':
        employee.name = request.POST.get('name')
        employee.email = request.POST.get('email')
        employee.address = request.POST.get('address')
        if 'user_photo' in request.FILES:
            employee.user_photo = request.FILES.get('user_photo')
        # employee.password = request.POST.get('password')
        employee.save()
    return redirect('employee_list')

# def employee_edit_save(request, id):
#     employee = get_object_or_404(CrudUser, id=id)
#     if request.method == 'POST':
#         employee.name = request.POST.get('name')
#         employee.email = request.POST.get('email')
#         employee.address = request.POST.get('address')
#         if 'user_photo' in request.FILES:
#             employee.user_photo = request.FILES['user_photo']
#         employee.save()
#     return redirect('employee_list')
    

def employee_delete(request, id):
    employee = get_object_or_404(CrudUser, id=id)
    employee.delete()
    return redirect('employee_list')

def employee_home(request):
    if 'employee_email' not in request.session:
           return redirect('employee_login')
    return render(request,'employee-home.html')

def employee_login_submit(request):
    from django.shortcuts import render, redirect
from django.contrib import messages
from .models import CrudUser

def employee_login_submit(request):

    if request.method == 'POST':

        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')

        try:
            employee = CrudUser.objects.get(email=email)

            if employee.password == password:

                request.session['employee_id'] = employee.id
                request.session['employee_email'] = employee.email

                return redirect('employee_dashboard')

            else:
                messages.error(request, 'Invalid password')

        except CrudUser.DoesNotExist:
            messages.error(request, 'Email address not registered')

    return render(request, 'employee-login.html')

# def logout(request):
#     del request.session['employee_email']
#     return redirect('logout')
