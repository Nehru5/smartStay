from django.shortcuts import render, redirect, get_object_or_404
from rooms.models import Room
from accounts.models import User
from .models import Booking
from datetime import datetime


from django.shortcuts import render, redirect, get_object_or_404
from rooms.models import Room
from accounts.models import User
from .models import Booking
from datetime import datetime


def book_room(request, room_id):

    # Check login
    if not request.session.get("user_id"):
        return redirect("login")

    room = get_object_or_404(Room, id=room_id)

    success = False
    booking = None

    if request.method == "POST":

        check_in = request.POST.get("check_in")
        check_out = request.POST.get("check_out")

        user_id = request.session.get("user_id")

        user = User.objects.get(id=user_id)

        # Convert string to date
        check_in_date = datetime.strptime(check_in, "%Y-%m-%d")

        check_out_date = datetime.strptime(check_out, "%Y-%m-%d")

        # Calculate total days
        days = (check_out_date - check_in_date).days

        # Prevent negative booking
        if days <= 0:

            return render(request, "book_room.html", {
                "room": room,
                "error": "Check-out date must be after check-in date"
            })

        # Calculate total price
        total_price = days * room.price

        # Create booking
        booking = Booking.objects.create(
            user=user,
            room=room,
            check_in=check_in,
            check_out=check_out,
            total_price=total_price
        )

        success = True

    return render(request, "book_room.html", {
        "room": room,
        "success": success,
        "latest_booking": booking
    })
    
    
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from .models import Booking
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.platypus import Table, TableStyle
from bookings.models import Booking


def invoice(request, id):

    booking = Booking.objects.get(id=id)

    response = HttpResponse(
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        f'attachment; filename="smartstay_invoice_{id}.pdf"'
    )

    # PDF

    p = canvas.Canvas(response)

    width, height = 595, 842

    # =========================
    # HEADER BACKGROUND
    # =========================

    p.setFillColor(colors.HexColor("#1d2671"))

    p.rect(0, 760, width, 100, fill=1)

    # =========================
    # WEBSITE NAME
    # =========================

    p.setFillColor(colors.white)

    p.setFont("Helvetica-Bold", 30)

    p.drawString(180, 800, "SMARTSTAY")

    p.setFont("Helvetica", 14)

    p.drawString(210, 780, "Luxury Hotel Invoice")

    # =========================
    # INVOICE TITLE
    # =========================

    p.setFillColor(colors.black)

    p.setFont("Helvetica-Bold", 22)

    p.drawString(50, 710, "INVOICE DETAILS")

    # =========================
    # CUSTOMER DETAILS BOX
    # =========================

    p.setStrokeColor(colors.HexColor("#cccccc"))

    p.roundRect(40, 470, 515, 200, 12)

    p.setFont("Helvetica", 14)

    p.drawString(70, 630, f"Invoice ID : #{booking.id}")

    p.drawString(
        70,
        590,
        f"Customer Name : {booking.user.name}"
    )

    p.drawString(
        70,
        550,
        f"Room Number : {booking.room.room_number}"
    )

    p.drawString(
        70,
        510,
        f"Booking Status : {booking.status.upper()}"
    )

    # =========================
    # BOOKING TABLE
    # =========================

    data = [

        [
            "Check In",
            "Check Out",
            "Price Per Day",
            "Total Price"
        ],

        [
            str(booking.check_in),
            str(booking.check_out),
            f"₹{booking.room.price}",
            f"₹{booking.total_price}"
        ]

    ]

    table = Table(
        data,
        colWidths=[120,120,120,120]
    )

    style = TableStyle([

        (
            'BACKGROUND',
            (0,0),
            (-1,0),
            colors.HexColor("#c33764")
        ),

        (
            'TEXTCOLOR',
            (0,0),
            (-1,0),
            colors.white
        ),

        (
            'FONTNAME',
            (0,0),
            (-1,0),
            'Helvetica-Bold'
        ),

        (
            'FONTSIZE',
            (0,0),
            (-1,-1),
            12
        ),

        (
            'BOTTOMPADDING',
            (0,0),
            (-1,0),
            12
        ),

        (
            'BACKGROUND',
            (0,1),
            (-1,-1),
            colors.whitesmoke
        ),

        (
            'GRID',
            (0,0),
            (-1,-1),
            1,
            colors.grey
        ),

        (
            'ALIGN',
            (0,0),
            (-1,-1),
            'CENTER'
        )

    ])

    table.setStyle(style)

    table.wrapOn(p, width, height)

    table.drawOn(p, 55, 350)

    # =========================
    # PAYMENT STATUS
    # =========================

    p.setFont("Helvetica-Bold", 18)

    p.setFillColor(colors.green)

    p.drawString(50, 290, "PAYMENT STATUS : PAID")

    # =========================
    # THANK YOU MESSAGE
    # =========================

    p.setFillColor(colors.black)

    p.setFont("Helvetica", 14)

    p.drawString(
        50,
        220,
        "Thank you for choosing SMARTSTAY ❤️"
    )

    p.drawString(
        50,
        195,
        "We hope you enjoy your luxury stay."
    )

    # =========================
    # FOOTER
    # =========================

    p.setFillColor(colors.HexColor("#1d2671"))

    p.rect(0, 0, width, 60, fill=1)

    p.setFillColor(colors.white)

    p.setFont("Helvetica", 12)

    p.drawString(
        170,
        25,
        "SMARTSTAY | Luxury Rooms & Suites"
    )

    # SAVE PDF

    p.showPage()

    p.save()

    return response