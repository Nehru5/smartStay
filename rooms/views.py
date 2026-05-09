from django.shortcuts import render,redirect
from .models import Room


from django.shortcuts import render
from .models import Room

def room_list(request):
    if not request.session.get("user_id"):
        return redirect("login")

    rooms = Room.objects.all().prefetch_related('roomimage_set')

    context = {
        "rooms": rooms
    }

    return render(request, "room_list.html", context)
  

from django.shortcuts import render, get_object_or_404
from .models import Room, RoomImage


def room_detail(request, id):
    if not request.session.get("user_id"):
        return redirect("login")

    room = get_object_or_404(Room, id=id)

    images = RoomImage.objects.filter(room=room)

    context = {
        "room": room,
        "images": images
    }

    return render(request, "room_detail.html", context)