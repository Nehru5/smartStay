from django.urls import path
from . import views

urlpatterns = [

    path('book-room/<int:room_id>/', views.book_room, name="book_room"),
    path('invoice/<int:id>/', views.invoice, name="invoice"),

]