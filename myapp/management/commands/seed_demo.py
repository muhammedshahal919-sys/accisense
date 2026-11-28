"""Create fictional local data for demonstrating the academic application."""
import datetime
import getpass
import os
import sys
from django.contrib.auth.models import Group, User
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.core.management.base import BaseCommand, CommandError
from myapp.models import (
    Ambulance_table, Hospital_table, user_table, traffic_police_table,
    accident_table, accident_notification_to_ambulance, report_accident,
    medical_report, complaint_table,
)

class Command(BaseCommand):
    help = "Create demo role groups, accounts and fictional accident records."

    def handle(self, *args, **options):
        password = os.environ.get("ACCISENSE_DEMO_PASSWORD")
        if not password:
            if not sys.stdin.isatty():
                raise CommandError("Set ACCISENSE_DEMO_PASSWORD for non-interactive setup.")
            password = getpass.getpass("Choose a local password for the demo accounts: ")
        if len(password) < 10:
            raise CommandError("Use a demo password of at least 10 characters.")
        groups = {name: Group.objects.get_or_create(name=name)[0]
                  for name in ["Admin", "Hospital", "Ambulance", "TrafficPolice", "User"]}
        accounts = {}
        role_names = {
            "admin_demo": "Admin", "hospital_demo": "Hospital",
            "ambulance_demo": "Ambulance", "traffic_demo": "TrafficPolice",
            "user_demo": "User",
        }
        for username, role in role_names.items():
            account, _ = User.objects.get_or_create(username=username)
            account.set_password(password)
            account.is_active = True
            account.is_staff = role == "Admin"
            account.is_superuser = role == "Admin"
            account.save()
            account.groups.add(groups[role])
            accounts[role] = account

        image = "demo/placeholder.svg"
        if not default_storage.exists(image):
            svg = '<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160"><rect width="160" height="160" rx="16" fill="#dce9ef"/><text x="80" y="87" text-anchor="middle" font-family="Arial" font-size="20" fill="#18384c">DEMO</text></svg>'
            default_storage.save(image, ContentFile(svg.encode("utf-8")))
        certificate = "demo/sample-certificate.txt"
        if not default_storage.exists(certificate):
            default_storage.save(certificate, ContentFile(b"Fictional demonstration certificate. Not a real credential."))

        hospital, _ = Hospital_table.objects.update_or_create(LOGIN=accounts["Hospital"], defaults={
            "name":"Demo General Hospital", "place":"Demo City",
            "email":"hospital@example.com", "district":"Demo District",
            "contact":5550100, "latitude":12.0, "longitude":"77.0",
            "photo":image, "certificate":certificate, "status":"accepted",
        })
        ambulance, _ = Ambulance_table.objects.update_or_create(LOGIN=accounts["Ambulance"], defaults={
            "ambulance_name":"Demo Ambulance 01", "phone":5550101,
            "driver_name":"Demo Driver", "driver_photo":image, "certificate":certificate,
            "type":"Basic support", "status":"accepted", "latitude":12.01, "longitude":77.01,
        })
        traffic, _ = traffic_police_table.objects.update_or_create(LOGIN=accounts["TrafficPolice"], defaults={
            "name":"Demo Traffic Unit", "place":"Demo City", "phone":"5550102",
            "email":"traffic@example.com", "latitude":12.02, "longitude":77.02,
            "status":"accepted", "certificate":certificate,
        })
        patient, _ = user_table.objects.update_or_create(LOGIN=accounts["User"], defaults={
            "name":"Demo Patient", "email":"patient@example.com", "phone":5550103,
            "place":"Demo City", "photo":image, "blood_group":"O+",
            "dob":datetime.date(2000,1,1),
        })
        day = datetime.date(2026,1,1)
        accident, _ = accident_table.objects.get_or_create(
            USER_ID=patient, date=day, latitude=12.03, longitude=77.03)
        accident_notification_to_ambulance.objects.get_or_create(
            ACCIDENT=accident, TRAFFIC=traffic, AMBULANCE=ambulance,
            defaults={"date":day,"status":"assigned"})
        case, _ = report_accident.objects.get_or_create(
            ACCIDENT=accident,HOSPITAL=hospital,defaults={"date":day,"status":"pending"})
        report_file = "demo/sample-report.txt"
        if not default_storage.exists(report_file):
            default_storage.save(report_file,ContentFile(
                b"DEMO DATA ONLY\nFictional report for a software portfolio. No patient information."))
        medical_report.objects.get_or_create(
            REPORT_ACCIDENT=case,report=report_file,
            defaults={"findings":"Synthetic sample for the portfolio demonstration.","date":day})
        complaint_table.objects.get_or_create(
            LOGIN=accounts["User"],complaint="Example request for a case update.",
            defaults={"reply":"This is a fictional demo reply.","date":day})
        self.stdout.write(self.style.SUCCESS(
            "Demo accounts ready: "+", ".join(role_names)+". All data is fictional."))

