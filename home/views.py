from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse, HttpResponse, QueryDict
from django.views.decorators.csrf import csrf_exempt
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.http import HttpResponseForbidden
import json
from django.db.models import Count, Avg, Max, Min, Subquery
from .models import Product, Student, School
from .forms import UserFormForm, CustomUserCreationForm
from django.views.generic import TemplateView
from django.views import View
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.forms import AuthenticationForm


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')  
    else:
        form = CustomUserCreationForm()
    return render(request, 'home/register.html', {'form': form})

def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("dashboard")
    else:
        form = AuthenticationForm()
    return render(request, "home/login.html", {"form": form})

def user_logout(request):
    logout(request)
    return redirect("login")

def dashboard(request):
    return render(request, "home/dashboard.html")

@permission_required("home.view_customuser", raise_exception=True)
def restricted_view(request):
    return render(request, "home/restricted.html")

def home(request):
    peoples = [{    
        'name': 'John Doe',
        'age': 30,
        'occupation': 'Software Developer'
    },
    {
        'name': 'Jane Smith',
        'age': 17,
        'occupation': 'Data Scientist'
    },
    {
        'name': 'Mike Johnson',
        'age': 15,
        'occupation': 'Product Manager'
    },
    {
        'name': 'Emily Davis',
        'age': 28,
        'occupation': 'UX Designer'
    },
    {
        'name': 'David Wilson',
        'age': 22,
        'occupation': 'DevOps Engineer'
    },
    {
        'name': 'Azan',
        'age': '18',
        'occupation' : 'Developer'
    }]
    
    return render(request, 'home/index.html', context = {'page':'Django App','peoples': peoples})

def about(request):
    context = {'page': 'About'}
    return render(request, 'home/about.html', context)
class AboutView(View):
    def get(self, request):
        context = {'page': 'About'}
        return render(request, 'home/about.html', context)

def contact(request):
    context = {'page': 'Contact'}
    return render(request, 'home/contact.html', context)

def success_page(request):
    
    return HttpResponse("Success! You have reached the success page.")



@csrf_exempt
def product_list(request):
    if request.method == 'GET':
        products = list(Product.objects.values())
        return JsonResponse(products, safe=False)

    elif request.method == "POST":
        try:
            name = request.POST.get("name")
            price = request.POST.get("price")
            description = request.POST.get("description")
            image = request.FILES.get("image")

            if not name or not price or not description:
                return JsonResponse({"error": "All fields are required"}, status=400)

            try:
                price = float(price)
            except ValueError:
                return JsonResponse({"error": "Price must be a number"}, status=400)

            product = Product.objects.create(
                name=name,
                price=price,
                description=description,
                image=image,
            )

            return JsonResponse(
                {
                    "message": "Product created successfully",
                    "product": {
                        "id": product.id,
                        "name": product.name,
                        "price": str(product.price),
                        "description": product.description,
                        "image_url": product.image.url if product.image else None,
                    },
                },
                status=201,
            )

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    elif request.method == "PUT":
        try:
            put_data = QueryDict(request.body, mutable=True)
            product_id = put_data.get("id")
            if not product_id:
                return JsonResponse({"error": "Product ID is required"}, status=400)

            product = get_object_or_404(Product, id=product_id)

            if put_data.get("name"):
                product.name = put_data.get("name")

            if put_data.get("price"):
                try:
                    product.price = float(put_data.get("price"))
                except ValueError:
                    return JsonResponse({"error": "Price must be a number"}, status=400)

            if put_data.get("description"):
                product.description = put_data.get("description")

            if request.FILES.get("image"):
                product.image = request.FILES["image"]

            product.save()

            return JsonResponse({
                "message": "Product updated successfully",
                "product": {
                    "id": product.id,
                    "name": product.name,
                    "price": str(product.price),
                    "description": product.description,
                    "image_url": product.image.url if product.image else None,
                },
            }, status=200)

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    elif request.method == "DELETE":
        try:
            data = json.loads(request.body)
            product = get_object_or_404(Product, id=data.get("id"))
            product.delete()
            return JsonResponse({"message": "Product deleted"}, status=200)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    else:
        return JsonResponse({"error": "Method not allowed"}, status=405)


@csrf_exempt
def user_form_view(request):
    if request.method == 'POST':
        form = UserFormForm(request.POST)
        if form.is_valid():
            user = form.save()
            return JsonResponse({
                "message": "User created successfully",
                "id": user.id,
                "Username": user.Username,
                "Password": user.Password,
            })
            
        else:
            return JsonResponse({"errors": form.errors}, status=400)
    else: 
        form = UserFormForm()
        return render(request, 'home/user_form.html', {'form': form})


def school_stats(request):
    schools = School.objects.annotate(
        total_students=Count("students"),
        avg_age=Avg("students__age"),
        max_age=Max("students__age"),
        min_age=Min("students__age"),
    )
    return render(request, "home/school_stats.html", {"schools": schools})

def filtered_students(request):
    students = Student.objects.filter(age__gte=18).exclude(grade="10").select_related("school")
    return render(request, "home/student_filtered.html", {"students": students})

def students_in_big_schools(request):
    big_schools = School.objects.annotate(total=Count("students")).filter(total__gt=5)
    students = Student.objects.filter(school__in=Subquery(big_schools.values("id")))
    return render(request, "home/students_big_schools.html", {"students": students})


class StaffRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_staff:
            return HttpResponseForbidden(" Only staff members are allowed to access this page.")
        return super().dispatch(request, *args, **kwargs)
    
class StudentListView(LoginRequiredMixin, ListView):
    model = Student
    template_name = "home/student_list.html" 
    context_object_name = "students"  
    
    def get_queryset(self):
        return Student.objects.select_related('school').filter(age__gte=18)
    
class StudentCreateView(LoginRequiredMixin, CreateView):
    model = Student
    template_name = "home/student_form.html"
    fields = ["name", "age", "grade", "school"]              
    success_url = reverse_lazy("student-list") 
    
class StudentUpdateView(LoginRequiredMixin, UpdateView):
    model = Student
    template_name = "home/student_form.html"
    fields = ["name", "age", "grade", "school"]              
    success_url = reverse_lazy("student-list")
    
class StudentDeleteView(LoginRequiredMixin, StaffRequiredMixin, DeleteView):
    model = Student
    template_name = "home/student_confirm_delete.html"
    success_url = reverse_lazy("student-list")    
    
class StudentDetailView(LoginRequiredMixin, DetailView):
    model = Student
    template_name = "home/student_detail.html"
    context_object_name = "student"    
    
    def get_queryset(self):
        return Student.objects.select_related('school')

class UserFormView(View):
    def get(self, request):
        form = UserFormForm()
        return render(request, 'home/user_form.html', {'form': form})

    def post(self, request):
        form = UserFormForm(request.POST)
        if form.is_valid():
            user = form.save()
            return JsonResponse({
                "message": "User created successfully",
                "id": user.id,
                "Username": user.Username,
                "Password": user.Password,
            })
        else:
            return JsonResponse({"errors": form.errors}, status=400)
