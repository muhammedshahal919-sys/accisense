import datetime
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.hashers import make_password
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import User, Group


# Create your views here.
from myapp.models import *


def login_get(request):
    if request.method=="POST":
       username=request.POST["username"]
       password=request.POST["password"]
       user = authenticate(request, username=username, password=password)
       if user is not None:
            if user.groups.filter(name="Admin").exists():
                login(request,user)
                return redirect('/myapp/admin_home_get/')
            elif user.groups.filter(name="Hospital").exists():
                ob=Hospital_table.objects.get(LOGIN=user)
                if ob.status=='accepted':
                    login (request,user)
                    return redirect('/myapp/hospital_home')
                else:
                    messages.warning(request, "not verified yet")
                    return redirect('/myapp/login_get')
       else:
            messages.warning(request,"invalid username or password")
            return redirect('/myapp/login_get')
    return render(request,"Login.html")

def admin_home_get(request):
    return render(request,"admin/admin home.html")

def send_reply_get(request,id):
    request.session['cid']=id
    return render(request,"admin/send replay.html",{'id':id})

def send_reply_post(request):
    rply=request.POST['replay']
    ob=complaint_table.objects.filter(id=request.session['cid']).update(reply=rply)
    return redirect('/myapp/views_complaints_get')


def verify_ambulance_get(request):
    ob=Ambulance_table.objects.all()
    return render(request,"admin/verify ambulance.html",{'data':ob})

def verify_traffic_get(request):
    ob=traffic_police_table.objects.all()
    return render(request,"admin/verify traffic police.html",{'data':ob})

def verify_hospital_get(request):
    ob=Hospital_table.objects.all()
    return render(request,"admin/verify hospital.html",{'data':ob})

def accept_hospital(request,id):
    ob=Hospital_table.objects.get(id=id)
    ob.status='accepted'
    ob.save()
    return redirect('/myapp/verify_hospital_get')

def rejet_hospital(request,id):
    ob = Hospital_table.objects.get(id=id)
    ob.status = 'rejected'
    ob.save()
    return redirect('/myapp/verify_hospital_get')

def accept_ambulance(request,id):
    ob=Ambulance_table.objects.get(id=id)
    ob.status='accepted'
    ob.save()
    return redirect('/myapp/verify_ambulance_get')

def rejet_ambulance(request,id):
    ob = Ambulance_table.objects.get(id=id)
    ob.status = 'rejected'
    ob.save()
    return redirect('/myapp/verify_ambulance_get')

def accept_traffic(request,id):
    ob=traffic_police_table.objects.get(id=id)
    ob.status='accepted'
    ob.save()
    return redirect('/myapp/verify_traffic_get')

def rejet_traffic(request,id):
    ob = traffic_police_table.objects.get(id=id)
    ob.status = 'rejected'
    ob.save()
    return redirect('/myapp/verify_traffic_get')


def view_complaints_get(request):
    ob=complaint_table.objects.all()
    return render(request,"admin/view complaint.html",{'data':ob})

def view_rating_get(request):
    ob=feedback.objects.all()
    return render(request,"admin/view rating.html",{'data':ob})

def view_user_get(request):
    ob=user_table.objects.all()
    return render(request,"admin/view users.html",{'data':ob})

def change_password_get(request):
    return render(request,"admin/change password.html")






########################hospital###########################






def hospitalregistration(request):
    return render(request,"hospital/hospitalregistration.html")

def hospitalregistration_post(request):
    name=request.POST['name']
    place=request.POST['place']
    email=request.POST['email']
    district=request.POST['district']
    contact=request.POST['contact']
    latitude=request.POST['latitude']
    longitude=request.POST['longitude']
    photo=request.FILES['photo']
    certificate=request.FILES['certificate']
    username=request.POST['username']
    password=request.POST['password']

    user=User.objects.create(username=username,password=make_password(password))
    user.save()
    user.groups.add(Group.objects.get(name='Hospital'))

    obj=Hospital_table()
    obj.name=name
    obj.LOGIN=user
    obj.place=place
    obj.email=email
    obj.district=district
    obj.contact=contact
    obj.latitude=latitude
    obj.longitude=longitude
    obj.photo=photo
    obj.certificate=certificate
    obj.status="pending"
    obj.save()
    return redirect('/myapp/login_get')



def viewnotification(request):
    ob=report_accident.objects.filter(HOSPITAL__LOGIN__id=request.user.id)
    return render(request,"hospital/view notification.html",{'data':ob})


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import json


@require_POST
def update_report_status(request):
    try:
        data = json.loads(request.body)
        report_id = data.get('report_id')
        new_status = data.get('status')

        # Get the report
        report = report_accident.objects.get(
            id=report_id,
            HOSPITAL__LOGIN__id=request.user.id
        )

        # Update status
        report.status = new_status
        report.save()

        return JsonResponse({
            'success': True,
            'message': f'Report {new_status.lower()} successfully!'
        })

    except report_accident.DoesNotExist:
        return JsonResponse({
            'success': False,
            'message': 'Report not found or you do not have permission.'
        }, status=404)

    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': str(e)
        }, status=500)

def sendcomplaint(request):
    return render(request,"hospital/send complaint.html")


def complaint_post(request):
    complaint=request.POST['complaint']
    # reply=request.POST['reply']
    # date=request.POST['date']

    obj=complaint_table()
    obj.LOGIN=request.user
    obj.complaint=complaint
    obj.reply="pending"
    obj.date=datetime.datetime.now().today()
    obj.save()
    return redirect('/myapp/viewreply')


def viewreply(request):
    ab=complaint_table.objects.filter(LOGIN_id=request.user.id)
    return render(request,"hospital/view reply.html",{'data':ab})

def viewusershospital(request):
    return render(request,"hospital/view users hospital.html")

def view_medical_report(request):
    ob=report_accident.objects.filter(status='Accepted')
    return render(request,"hospital/view medical report.html",{'data':ob})


from django.shortcuts import render, redirect, get_object_or_404
from .models import report_accident, medical_report


def view_single_report(request, id):
    # Fetch the specific accident record
    accident_record = get_object_or_404(report_accident, id=id)

    # Fetch all reports linked to this specific accident record
    reports = medical_report.objects.filter(REPORT_ACCIDENT=accident_record)

    context = {
        'accident': accident_record,
        'reports': reports,
        'accident_id': id
    }
    return render(request, "hospital/view_reports_list.html", context)


def delete_report(request, id):
    report = get_object_or_404(medical_report, id=id)
    accident_id = report.REPORT_ACCIDENT.id
    report.delete()
    return redirect(f'/myapp/view_single_report/{accident_id}')


from django.shortcuts import render, redirect, get_object_or_404
from .models import report_accident, medical_report
import datetime


def add_report(request, id):
    if request.method == "POST":
        # Get data from the form
        rep_file = request.FILES.get('file_report')
        findings = request.POST.get('txt_findings')
        today = datetime.date.today()

        # Fetch the parent accident report object
        accident_obj = get_object_or_404(report_accident, id=id)

        # Save to medical_report model
        new_report = medical_report(
            REPORT_ACCIDENT=accident_obj,
            report=rep_file,
            findings=findings,
            date=today
        )
        new_report.save()

        # Redirect back to the list of reports for this accident
        return redirect(f'/myapp/view_single_report/{id}')

    return render(request, "hospital/add new report.html", {'accident_id': id})
def add_new_report(request):
    return render(request,"hospital/add new report.html")

def view_admitted_patient(request):
    return render(request,"hospital/view admitted patient.html")

def upload_report(request):
    return render(request,"hospital/upload report.html")

def hospital_home(request):
    return render(request,"hospital/hospital home.html")

def change_password_hospital(request):
    return render(request,"hospital/change password hospital.html")

def canditade_change_password_post (request):
    print (request.POST,"@@@@@@@")
    current_password=request.POST.get('password')
    new_password=request.POST.get('newpassword')
    confirm_password=request.POST.get('confirmpassword')
    user = request.user
    if not user.check_password(current_password):
        messages.error(request, "Current passwords is incorrect.")
        return redirect('/myapp/candidate_change_password')
    if new_password !=confirm_password:
        messages.error(request, "New password do not match.")
        return redirect('/myapp/candidate_change_password')
    user.set_password(new_password)
    user.save()
    update_session_auth-hash(request, user)
    messages.success(request, "Your password was successfully updated!")
    return redirect('/myapp/candidate_home')  # Or whenever you want to redirect


################Flutter##############

def flutter_login_get(request):
   username=request.POST["username"]
   password=request.POST["password"]
   user = authenticate(request, username=username, password=password)
   print(user)
   if user is not None:
        if user.groups.filter(name="User").exists():
            return JsonResponse({"status":"ok","type":"User","lid":user.id})
        elif user.groups.filter(name="Ambulance").exists():
            ob=Ambulance_table.objects.get(LOGIN=user)
            if ob.status=='accepted':
                return JsonResponse({"status": "ok", "type": "Ambulance", "lid": user.id})
            else:
                return JsonResponse({'status':'not_verified'})
        elif user.groups.filter(name="TrafficPolice").exists():
            ob=traffic_police_table.objects.get(LOGIN=user)
            if ob.status=='accepted':
                return JsonResponse({"status": "ok", "type": "TrafficPolice", "lid": user.id})
            else:
                return JsonResponse({'status':'not_verified'})
        else:
            return JsonResponse({'status':'fail'})
   else:
        return JsonResponse({"status": "not ok"})

def AmbulanceRegistration(request):
    ambulance_name=request.POST['ambulance_name']
    phone=request.POST['phone']
    driver_name=request.POST['driver_name']
    driver_photo=request.FILES['driver_photo']
    certificate=request.FILES['certificate']
    type=request.POST['type']
    # status=request.POST['status']
    # latitude=request.POST['latitude']
    # longitude=request.POST['longitude']
    username = request.POST['username']
    password = request.POST['password']

    user = User.objects.create(username=username, password=make_password(password))
    user.save()
    user.groups.add(Group.objects.get(name='Ambulance'))


    obj=Ambulance_table()
    obj.LOGIN=user
    obj.ambulance_name=ambulance_name
    obj.phone=phone
    obj.driver_name=driver_name
    obj.driver_photo=driver_photo
    obj.certificate=certificate
    obj.type=type
    obj.status='pending'
    obj.latitude=0
    obj.longitude=0
    obj.save()
    return JsonResponse({'status':'ok'})

def userregistration(request):
    name = request.POST['name']
    email = request.POST['email']
    phone = request.POST['phone']
    place = request.POST['place']
    photo = request.FILES['photo']
    blood_group = request.POST['blood_group']
    dob = request.POST['dob']
    username = request.POST['username']
    password = request.POST['password']

    user = User.objects.create(username=username, password=make_password(password))
    user.save()
    user.groups.add(Group.objects.get(name='User'))

    obj = user_table()
    obj.LOGIN = user
    obj.name = name
    obj.email = email
    obj.phone = phone
    obj.place = place
    obj.photo = photo
    obj.blood_group = blood_group
    obj.dob = dob
    obj.save()
    return JsonResponse({'status': 'ok'})


def traffic_police(request):
    name = request.POST['name']
    place = request.POST['place']
    phone = request.POST['phone']
    email = request.POST['email']
    username = request.POST['username']
    password = request.POST['password']

    user = User.objects.create(username=username, password=make_password(password))
    user.save()
    user.groups.add(Group.objects.get(name='TrafficPolice'))


    obj = traffic_police_table()
    obj.LOGIN = user
    obj.name = name
    obj.place = place
    obj.phone = phone
    obj.email = email
    obj.latitude = 0
    obj.longitude = 0
    obj.certificate=request.FILES['certificate']
    obj.save()
    return JsonResponse({'status': 'ok'})


def User_view_near_accident(request):
    ob=accident_table.objects.all().order_by('-id')
    l=[]
    for i in ob:
        l.append({
            "id":i.id,
            "name":i.USER_ID.name,
            "date":i.date,
            "latitude":i.latitude,
            "longitude":i.longitude,

        })
    return JsonResponse({'status':'ok',"data":l})

def User_view_near_ambulance(request):
    ob = Ambulance_table.objects.all()
    l = []

    for i in ob:
        l.append({
            "id": i.id,
            "ambulance": i.ambulance_name,
            "phone": str(i.phone),
            "driver": i.driver_name,
            "driver_photo": i.driver_photo.url,
            "type": i.type,
            "latitude": float(i.latitude),
            "longitude": float(i.longitude),
        })

    return JsonResponse({'status': 'ok', 'data': l})


def User_send_feedback(request):
    feed=request.POST['feedback']
    rating=request.POST['rating']
    lid=request.POST['lid']

    obj=feedback()
    obj.LOGIN_id=lid
    obj.feedback=feed
    obj.rating=rating
    obj.date=datetime.datetime.now().today()
    obj.save()
    return JsonResponse({'status':'ok'})

def User_view_feedback(request):
    # lid=request.POST['lid']
    ob=feedback.objects.all()
    l=[]
    for i in ob:
        l.append({
            "id":i.id,
            "user":i.LOGIN.username,
            "feedback":i.feedback,
            "rating":int(i.rating),
            "date":i.date,
        })
    return JsonResponse({'status': 'ok', "data": l})

def User_send_complaint(request):
    complaint=request.POST['complaint']
    reply='pending'
    # date=request.POST['date']
    lid=request.POST['lid']

    obj=complaint_table()
    obj.complaint=complaint
    obj.reply=reply
    obj.date=datetime.datetime.now().today()
    obj.LOGIN=User.objects.get(id=lid)
    obj.save()
    return JsonResponse({'status': 'ok'})

def User_view_reply(request):
    lid=request.POST['lid']
    ob=complaint_table.objects.filter(LOGIN=lid)
    l=[]
    for i in ob:
        l.append({
            "id":i.id,
            "complaint":i.complaint,
            "reply":i.reply,
            "date":i.date,
        })
    return JsonResponse({'status': 'ok', "data": l})


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def User_view_medical_report(request):
    lid = request.POST.get('lid')

    try:
        # Get user from login ID
        user_obj = user_table.objects.get(LOGIN__id=lid)

        # Get all medical reports for this user's accidents
        ob = medical_report.objects.filter(
            REPORT_ACCIDENT__ACCIDENT__USER_ID=user_obj
        ).select_related(
            'REPORT_ACCIDENT',
            'REPORT_ACCIDENT__ACCIDENT',
            'REPORT_ACCIDENT__HOSPITAL'
        ).order_by('-date')

        l = []
        for i in ob:
            l.append({
                "id": i.id,
                "date": str(i.date),
                "report_accident": i.REPORT_ACCIDENT.ACCIDENT.date.strftime(
                    '%Y-%m-%d') if i.REPORT_ACCIDENT.ACCIDENT.date else "",
                "report": request.build_absolute_uri(i.report.url) if i.report else "",
                "findings": i.findings,
                "hospital_name": i.REPORT_ACCIDENT.HOSPITAL.name if i.REPORT_ACCIDENT.HOSPITAL else "",
                "accident_location": f"Lat: {i.REPORT_ACCIDENT.ACCIDENT.latitude}, Long: {i.REPORT_ACCIDENT.ACCIDENT.longitude}",
                "status": i.REPORT_ACCIDENT.status,
            })

        return JsonResponse({'status': 'ok', "data": l})

    except user_table.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'User not found'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)})

def traffic_view_realtime_accident_alert(request):
    ob = accident_table.objects.all()
    l = []
    for i in ob:
        l.append({
            "id": str(i.id),
            "date": str(i.date),
            "latitude": str(i.latitude),
            "longitude": str(i.longitude),

        })
    return JsonResponse({'status': 'ok', "data": l})

def traffic_send_feedback(request):
    feed = request.POST['feedback']
    rating = request.POST['rating']
    # date=request.POST['date']
    lid = request.POST['lid']

    obj = feedback()
    obj.LOGIN_id = lid
    obj.feed = feed
    obj.rating = rating
    obj.date = datetime.datetime.now().today()
    obj.save()
    return JsonResponse({'status': 'ok'})

def ambulance_view_nearset_hospital(request):
    ob = Hospital_table.objects.filter(status='accepted')
    l = []

    for i in ob:
        l.append({
            "id": i.id,
            "name": i.name,
            "place": i.place,
            "email": i.email,
            "district": i.district,
            "contact": i.contact,
            "latitude": float(i.latitude),
            "longitude": float(i.longitude),
            "photo": i.photo.url,
            "certificate": i.certificate.url,
        })

    return JsonResponse({'status': 'ok', 'data': l})

def ambulance_send_complaint(request):
    complaint=request.POST['complaint']
    lid=request.POST['lid']

    obj=complaint_table()
    obj.complaint=complaint
    obj.reply='pending'
    obj.LOGIN_id=lid
    obj.date=datetime.datetime.now().today()
    obj.save()
    return JsonResponse({'status': 'ok'})

def ambulance_view_reply(request):
    lid=request.POST['lid']
    ob=complaint_table.objects.filter(LOGIN_id=lid)
    l=[]
    for i in ob:
        l.append({
            "id":i.id,
            "complaint":i.complaint,
            "reply":i.reply,
            "date":i.date,
        })
    return JsonResponse({'status': 'ok', "data": l})

def ambulance_report_accident_into_near_hospital(request):
    ACCIDENT=request.POST['accident']
    # date=request.POST['date']
    hospital=request.POST['hospital']
    # status=request.POST['status']

    obj=report_accident()
    obj.ACCIDENT=ACCIDENT
    obj.date=datetime.datetime.now().today()
    obj.hospital=hospital
    obj.status="pending"
    obj.save()
    return JsonResponse({'satus':'ok'})


def AmbulanceUpdateLocation(request):
    lid=request.POST['lid']
    ob=Ambulance_table.objects.get(LOGIN__id=lid)
    ob.longitude=request.POST['longitude']
    ob.latitude=request.POST['latitude']
    ob.save()
    return JsonResponse({'status':'ok'})

def UserProfile(request):
    lid=request.POST['lid']
    ob=user_table.objects.get(LOGIN__id=lid)
    data={
        'name':ob.name,
        'email':ob.email,
        'photo':ob.photo.url,
    }
    return JsonResponse({'status':'ok','data':data})

def AmbulanceProfile(request):
    lid=request.POST['lid']
    ob=Ambulance_table.objects.get(LOGIN__id=lid)
    data={
        'name':ob.driver_name,
        'phone':str(ob.phone),
        'photo':ob.driver_photo.url,
    }
    return JsonResponse({'status':'ok','data':data})

def TrafficProfile(request):
    lid=request.POST['lid']
    ob=traffic_police_table.objects.get(LOGIN__id=lid)
    data={
        'name':ob.name,
        'email':str(ob.email),
    }
    return JsonResponse({'status':'ok','data':data})


def UserAccidentAlert(request):
    lid=request.POST['lid']
    longitude=request.POST['longitude']
    latitude=request.POST['latitude']
    ob=accident_table()
    ob.USER_ID=user_table.objects.get(LOGIN__id=lid)
    ob.longitude=longitude
    ob.latitude=latitude
    ob.date=datetime.datetime.today()
    ob.save()
    return JsonResponse({"status":"ok"})

def TrafficViewAmbulance(request):
    ob=Ambulance_table.objects.filter(status='accepted')
    mdata=[]
    for i in ob:
        data={
            'id':i.id,
            'ambulance_name':i.ambulance_name,
            'driver_name':i.driver_name,
            'driver_photo':i.driver_photo.url,
            'latitude':i.latitude,
            'longitude':i.longitude,
        }
        mdata.append(data)
    return JsonResponse({'status':'ok','data':mdata})

def traffic_notify_accident(request):
    ACCIDENT = request.POST.get('ACCIDENT')
    AMBULANCE = request.POST.get('AMBULANCE')
    lid = request.POST.get('lid')

    obj = accident_notification_to_ambulance()
    obj.ACCIDENT_id = ACCIDENT
    obj.AMBULANCE_id = AMBULANCE
    obj.TRAFFIC = traffic_police_table.objects.get(LOGIN__id=lid)

    obj.date = datetime.datetime.now()
    obj.status = "assigned"
    obj.save()

    return JsonResponse({'status': 'ok'})

def ambulance_view_accident_notification(request):
    lid = request.POST.get('lid')

    try:
        ambulance = Ambulance_table.objects.get(LOGIN__id=lid)
        notifications = accident_notification_to_ambulance.objects.filter(
            AMBULANCE=ambulance,
        ).order_by('-date')

        data = []
        for notif in notifications:
            data.append({
                'id': notif.id,
                'ACCIDENT': notif.ACCIDENT.id,
                'accident_location': notif.ACCIDENT.name if hasattr(notif.ACCIDENT, 'name') else '',
                'latitude': notif.ACCIDENT.latitude if hasattr(notif.ACCIDENT, 'latitude') else '',
                'longitude': notif.ACCIDENT.longitude if hasattr(notif.ACCIDENT, 'longitude') else '',
                'date': notif.date.strftime('%Y-%m-%d %H:%M:%S'),
                'status': notif.status,
            })

        return JsonResponse({'status': 'ok', 'data': data})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)})


def ViewMyNotificationHistory(request):
    lid = request.POST.get('lid')
    # Filter notifications sent by this specific traffic officer
    notifications = accident_notification_to_ambulance.objects.filter(TRAFFIC__LOGIN__id=lid).order_by('-date')

    data_list = []
    for entry in notifications:
        data_list.append({
            'id': entry.id,
            'accident_name': entry.ACCIDENT.USER_ID.name,
            'accident_loc': "{entry.ACCIDENT.latitude}, {entry.ACCIDENT.longitude}",
            'ambulance_name': entry.AMBULANCE.ambulance_name,
            'driver_name': entry.AMBULANCE.driver_name,
            'date': entry.date.strftime("%Y-%m-%d"),
            'status': entry.status  # pending, accepted, rejected, etc.
        })

    return JsonResponse({'status': 'ok', 'data': data_list})


def ambulance_report_accident(request):
    ACCIDENT = request.POST.get('ACCIDENT')
    HOSPITAL = request.POST.get('HOSPITAL')
    lid = request.POST.get('lid')

    obj = report_accident()
    obj.ACCIDENT_id = ACCIDENT
    obj.HOSPITAL_id = HOSPITAL
    obj.date = datetime.datetime.now()
    obj.status = "pending"
    obj.save()

    return JsonResponse({'status': 'ok'})



