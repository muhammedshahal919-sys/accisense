# AcciSense

**Accident reporting and emergency-response coordination — Django backend and web portal**

An academic project by **Muhammed Shahal**. AcciSense connects accident reports with traffic police, ambulance drivers and hospitals through role-specific workflows.

This repository contains the Django backend, JSON APIs, database models, and administrator/hospital web pages. The separately developed Flutter mobile client is **not included in this backend archive**.

## Screenshots

The following screenshots show the actual local application using **fictional demonstration data**.

| Administrator dashboard | Hospital dashboard |
| --- | --- |
| ![Administrator dashboard](docs/screenshots/admin-dashboard.png) | ![Hospital dashboard](docs/screenshots/hospital-dashboard.png) |

![Hospital accident case management using fictional data](docs/screenshots/case-management.png)

![Medical report list using fictional data](docs/screenshots/medical-reports.png)

## Features

- User, ambulance, traffic police and hospital registration.
- Login based on Django authentication groups.
- Administrator approval and rejection of ambulance, traffic police and hospital registrations.
- Accident reporting with latitude/longitude and dates.
- Ambulance location updates and assignment by traffic police.
- Stored ambulance notifications and assignment history.
- Hospital accident referrals, case acceptance/rejection and status updates.
- Medical report uploads and user report retrieval.
- Complaint/reply workflows and feedback/rating records.

The backend stores and returns location information. Automatic accident detection, device sensors and mobile notifications cannot be demonstrated from this repository alone.

## My contribution

I developed the complete academic project. The work represented by this repository includes the Django models and relationships, JSON API endpoints, account and approval workflows, and administrator/hospital web interfaces.

Third-party frontend libraries and the BootstrapMade template retain their original attribution. They are not represented as original library or template designs.

## Technology

| Area | Technology |
| --- | --- |
| Backend | Python 3.10+, Django 5.2 |
| API responses | Django JsonResponse |
| Database access | Django ORM; original MySQL configuration |
| Local demonstration | SQLite, fresh fictional data |
| Web interface | Django templates, HTML, CSS, JavaScript, Bootstrap |
| Cross-origin configuration | django-cors-headers |
| Mobile client | Flutter, maintained separately and not included here |

## Run locally on Windows

Open PowerShell in the directory containing this README and manage.py.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
~~~

The seed command asks you to choose a local demonstration password. It creates the role groups required by the original application and five demo accounts:

| Username | Role |
| --- | --- |
| admin_demo | Administrator |
| hospital_demo | Hospital |
| ambulance_demo | Ambulance |
| traffic_demo | Traffic police |
| user_demo | User |

All accounts use the local password you chose. No password is stored in this README.

Open **http://127.0.0.1:8000/myapp/login_get**. Use admin_demo or hospital_demo to explore the web pages. The user/ambulance/traffic police logins are JSON API workflows intended for the separate mobile client.

The local database and generated sample uploads are ignored by Git.

### Optional configuration

The application reads environment variables. config.example.ps1 documents them; copy it to local-config.ps1 if you want to customise your local setup, then run:

~~~powershell
. .\local-config.ps1
~~~

A temporary development secret is generated when none is provided. Set DJANGO_SECRET_KEY to a generated local value to retain sessions across server restarts.

### Optional MySQL setup

SQLite is the default so the portfolio can be explored without a database server. To use the original MySQL backend:

1. Install and configure a local MySQL server and an empty database.
2. Install the optional driver:

~~~powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-mysql.txt
~~~

3. Set ACCISENSE_DB_ENGINE=mysql and your MYSQL_DATABASE, MYSQL_USER, MYSQL_PASSWORD, MYSQL_HOST and MYSQL_PORT environment variables.
4. Run migrations and the demo seed command against that database.

The MySQL path is retained for compatibility; the portfolio verification uses SQLite.

## Main workflow

1. A user/client submits an accident with its location.
2. Traffic police view accident reports and assign an ambulance.
3. The ambulance retrieves its assigned notifications and refers a case to a hospital.
4. The hospital reviews the case and updates its status.
5. Medical reports can be uploaded and retrieved for the relevant accident.

## Selected backend endpoints

Paths below are relative to /myapp/. These are examples for understanding the implementation, not a complete API specification.

| Endpoint | Purpose |
| --- | --- |
| flutter_login_get/ | Mobile-client login and role response |
| UserAccidentAlert/ | Store an accident report and coordinates |
| AmbulanceUpdateLocation/ | Update ambulance coordinates |
| traffic_notify_accident/ | Assign an ambulance to an accident |
| ambulance_view_accident_notification/ | Retrieve ambulance assignments |
| ambulance_report_accident/ | Refer an accident to a hospital |
| update-report-status/ | Update a hospital's case status |
| User_view_medical_report/ | Retrieve medical reports |

## Verification performed

The shareable copy passed Django system checks and all database migrations on a fresh SQLite database. Eleven local page/API checks covered accident creation, ambulance assignment and notification retrieval, hospital referral, hospital status updates, medical report retrieval and the main admin/hospital pages. Screenshots were rendered from these application templates and fictional database records with local static assets.

This is a focused smoke check, not a comprehensive automated test suite or a MySQL verification.

## Scope and limitations

This is an **academic portfolio prototype for local demonstration**. It is not an operational emergency service.

- Flutter source and sensor-based detection logic are not part of this archive.
- No accident detection accuracy, response-time improvement or production usage is claimed.
- Some endpoints rely on client-supplied login IDs. Authentication, permissions, CSRF protection and upload validation require further review before deployment.
- Original automated tests were not supplied; the original tests.py is a scaffold.
- External fonts, icons and map tiles may require an internet connection.
- Existing placeholder social-media links are part of the original interface, not verified project accounts.

## Portfolio preparation

To make the source shareable, this copy excludes the original database, uploaded personal files, IDE files, caches and large video assets. Configuration uses environment variables instead of embedded credentials. The login video background is replaced with a CSS gradient. The business logic is retained.

Local demo setup, fictional seed data and documentation were added for reproducibility. Screenshots do not contain original user or patient records.

## Credits

Frontend assets include Bootstrap and the **FolioOne** template by [BootstrapMade](https://bootstrapmade.com/folioone-bootstrap-portfolio-website-template/), alongside the libraries identified in their source headers. Existing author notices and template attribution are retained. Their respective terms apply to those assets.

## Demonstration recording

For a future short video, see [the recording outline](docs/demo-recording.md). No public video or live deployment is claimed by this repository.

