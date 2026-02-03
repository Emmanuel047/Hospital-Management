from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Patient(models.Model):
    user = models.OneToOneField(User, on_delete = models.CASCADE, related_name='patient_profile')
    full_name = models.CharField(max_length = 100)
    phone = models.CharField(max_length = 50)
    Date_Of_Birth = models.DateField()
    Address = models.TextField(blank = True)
    Date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name


class Doctor(models.Model):
    user  = models.OneToOneField(User, on_delete = models.CASCADE, related_name = 'doctor_profile')
    full_name = models.CharField(max_length = 70)
    Specialization = models.CharField(max_length = 100)
    phone = models.CharField(max_length = 15)
    room_no = models.CharField(max_length = 10, blank=True)
    available_days = models.CharField(max_length = 10, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Dr. {self.full_name} - {self.Specialization}"

class Appointment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointmens')
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    reason = models.TextField(blank=True)
    status = models.CharField(max_length = 20, choices = STATUS_CHOICES, default = 'pending')
    notes = models.TextField(blank = True)
    created_At = models.DateTimeField()
    updated_At = models.DateTimeField()


    class Meta:
        unique_together = ['doctor', 'appointment_date', 'appointment_time']


    def __str__(self):
        return f"Dr. {self.doctor}, Patient {self.patient}, Appointment date is {self.appointment_date}, Appointment Time is {self.appointment_time}"