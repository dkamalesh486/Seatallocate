from django.shortcuts import render
from .models import Student, Room

def allocate_seat(request):

    students = Student.objects.filter(room__isnull=True)

    rooms = Room.objects.all()

    for student in students:

        for room in rooms:

            occupied = Student.objects.filter(room=room).count()

            if occupied < room.capacity:

                student.room = room
                student.seat_no = occupied + 1
                student.save()

                break

    return render(request,
                  'allocated.html',
                  {'students': Student.objects.all()})

# Create your views here.
