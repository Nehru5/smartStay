from django.shortcuts import render, redirect
from .models import User


def signup(request):

    if request.method == "POST":

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')

        image = request.FILES.get('profile_image')

        User.objects.create(
            name=name,
            email=email,
            phone=phone,
            password=password,
            profile_image=image
        )

        return redirect('login')

    return render(request, "signup.html")
  
  
from django.shortcuts import render, redirect
from .models import User


def login_view(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = User.objects.get(email=email, password=password)

            # create session
            request.session["user_id"] = user.id
            request.session["user_name"] = user.name

            return redirect("dashboard")

        except User.DoesNotExist:
            return render(request, "login.html", {"error": "Invalid Email or Password"})

    return render(request, "login.html")
  
  
  
from django.shortcuts import render, redirect
from bookings.models import Booking
from accounts.models import User


from django.shortcuts import render, redirect
from django.db.models import Sum
from bookings.models import Booking
from accounts.models import User


def dashboard(request):

    # CHECK LOGIN

    if not request.session.get("user_id"):
        return redirect("login")

    # GET USER

    user_id = request.session.get("user_id")

    user = User.objects.get(id=user_id)

    # USER BOOKINGS

    bookings = Booking.objects.filter(
        user=user
    ).select_related('room')

    # TOTAL SPENDING

    total_spent = bookings.aggregate(
        Sum('total_price')
    )['total_price__sum'] or 0

    # ACTIVE BOOKINGS

    active_bookings = bookings.filter(
        status='booked'
    ).count()

    # COMPLETED BOOKINGS

    completed_bookings = bookings.filter(
        status='completed'
    ).count()

    # CANCELLED BOOKINGS

    cancelled_bookings = bookings.filter(
        status='cancelled'
    ).count()

    # CONTEXT

    context = {

        "user": user,

        "bookings": bookings,

        "total_spent": total_spent,

        "active_bookings": active_bookings,

        "completed_bookings": completed_bookings,

        "cancelled_bookings": cancelled_bookings

    }

    return render(
        request,
        "dashboard.html",
        context
    )
  

def logout_view(request):

    request.session.flush()

    return redirect("login")
  
def home(request):

    return render(request,"home.html")
  
from bookings.models import Booking
from accounts.models import User