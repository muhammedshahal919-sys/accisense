from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Ambulance_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    ambulance_name=models.CharField(max_length=200)
    phone=models.BigIntegerField()
    driver_name=models.CharField(max_length=100)
    driver_photo=models.FileField()
    certificate=models.FileField()
    type=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    latitude=models.FloatField()
    longitude=models.FloatField()

class Hospital_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=200)
    place=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    contact=models.BigIntegerField()
    latitude=models.FloatField()
    longitude=models.CharField(max_length=100)
    photo=models.FileField()
    certificate=models.FileField()
    status=models.CharField(max_length=100)


class user_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=200)
    email=models.CharField(max_length=100)
    phone=models.BigIntegerField()
    place=models.CharField(max_length=100)
    photo=models.FileField()
    blood_group=models.CharField(max_length=100)
    dob=models.DateField()


class complaint_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    complaint=models.CharField(max_length=200)
    reply=models.CharField(max_length=200)
    date=models.DateField()


class traffic_police_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    latitude=models.FloatField()
    longitude=models.FloatField()
    status=models.CharField(max_length=100,default='pending')
    certificate=models.FileField()


class accident_table(models.Model):
    USER_ID=models.ForeignKey(user_table,on_delete=models.CASCADE)
    date=models.DateField()
    latitude=models.FloatField()
    longitude=models.FloatField()


class accident_notification_to_ambulance(models.Model):
    ACCIDENT=models.ForeignKey(accident_table,on_delete=models.CASCADE)
    TRAFFIC=models.ForeignKey(traffic_police_table,on_delete=models.CASCADE)
    AMBULANCE=models.ForeignKey(Ambulance_table,on_delete=models.CASCADE)
    date=models.DateField()
    status=models.CharField(max_length=100)


class report_accident(models.Model):
    ACCIDENT=models.ForeignKey(accident_table,on_delete=models.CASCADE)
    date=models.DateField()
    HOSPITAL=models.ForeignKey(Hospital_table,on_delete=models.CASCADE)
    status=models.CharField(max_length=100)


class medical_report(models.Model):
    REPORT_ACCIDENT=models.ForeignKey(report_accident,on_delete=models.CASCADE)
    report=models.FileField()
    findings=models.CharField(max_length=100)
    date=models.DateField()

class feedback(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    feedback=models.CharField(max_length=100)
    rating=models.FloatField()
    date=models.DateField()


class Chat_table(models.Model):
    FROM_ID=models.ForeignKey(User,on_delete=models.CASCADE,related_name="fr")
    TO_ID=models.ForeignKey(User,on_delete=models.CASCADE,related_name="sr")
    date=models.DateField()
    message=models.CharField(max_length=100)







