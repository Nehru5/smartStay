from django.db import models
from accounts.models import User
from rooms.models import Room


class Booking(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    room = models.ForeignKey(Room, on_delete=models.CASCADE)

    check_in = models.DateField()

    check_out = models.DateField()

    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(
        max_length=20,
        choices=[
            ('booked', 'Booked'),
            ('cancelled', 'Cancelled'),
            ('completed', 'Completed')
        ],
        default='booked'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.name} - Room {self.room.room_number}"