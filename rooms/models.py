from django.db import models

class Room(models.Model):

    room_number = models.CharField(max_length=20)

    room_type = models.CharField(max_length=50)

    price = models.DecimalField(max_digits=8, decimal_places=2)

    capacity = models.IntegerField()

    description = models.TextField()

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.room_number
      

class RoomImage(models.Model):

    room = models.ForeignKey(Room, on_delete=models.CASCADE)

    image = models.ImageField(upload_to='rooms/')

    def __str__(self):
        return self.room.room_number