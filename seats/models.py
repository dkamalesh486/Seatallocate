from django.db import models
from django.core.exceptions import ValidationError

class Floor(models.Model):
    floor_number = models.IntegerField(unique=True)

    def __str__(self):
        return f"Floor {self.floor_number}"


class Room(models.Model):
    floor = models.ForeignKey(Floor, on_delete=models.CASCADE)
    room_name = models.CharField(max_length=50)
    capacity = models.IntegerField()

    def __str__(self):
        return self.room_name


class Student(models.Model):
    name = models.CharField(max_length=100)
    reg_no = models.CharField(max_length=20, unique=True)
    room = models.ForeignKey(Room,on_delete=models.CASCADE)
    seat_no = models.IntegerField()
    
    def clean(self):
        if self.seat_no > self.room.capacity:
            raise ValidationError(
                f"Seat No {self.seat_no} exceeds Room {self.room.room_name} capacity ({self.room.capacity})"
            )
            
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['seat_no'],
                name='unique_room_seat'
            )
        ]

    

    def __str__(self):
        return self.name

# Create your models here.
