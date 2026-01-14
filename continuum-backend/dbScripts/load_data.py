import os
import sys
import django
import datetime
from django.utils import timezone  # optional for timezone-aware datetimes

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Set Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_api.settings")
django.setup()

from users.models import CtnmUser

# List of users to populate
users = [
    # Alumni (accountType 0)
    {
        "password": "alumniuser00",
        "accountType": 0,
        "permissionsLevel": None,
        "firstName": "Richard",
        "lastName": "Greyson",
        "email": "Greyson@gmail.com",
        "address": "4444 Drive Dr SE",
        "phoneNumber": 5555555555,
        "profileDescription": "I am just a guy",
        "dateOfBirth": datetime.date(2000, 10, 23),
        "sobrietyDate": datetime.date(2025, 5, 6),
        "role": None,
        "accountCreated": datetime.date(2025, 6, 15),
        "primarySubstance": "Alcohol",
        "status": 1,
        "last_login": datetime.datetime(2025, 12, 1),
        "last_logout": datetime.datetime(2025, 12, 1),
        "TOSConsent": True,
        "is_active": True,
        "is_staff": False,
        "is_superuser": False
    },
    {
        "password": "alumniuser01",
        "accountType": 0,
        "permissionsLevel": None,
        "firstName": "Sarah",
        "lastName": "Lopez",
        "email": "slopez@gmail.com",
        "address": "1010 East St",
        "phoneNumber": 5551112222,
        "profileDescription": "Happy to be part of the alumni group",
        "dateOfBirth": datetime.date(1992, 7, 14),
        "sobrietyDate": datetime.date(2024, 11, 1),
        "role": None,
        "accountCreated": datetime.date(2025, 4, 20),
        "primarySubstance": "Opioids",
        "status": 1,
        "last_login": datetime.datetime(2025, 12, 1),
        "last_logout": datetime.datetime(2025, 12, 1),
        "TOSConsent": True,
        "is_active": True,
        "is_staff": False,
        "is_superuser": False
    },
    # Additional Alumni
    {
        "password": "alumniuser02",
        "accountType": 0,
        "permissionsLevel": None,
        "firstName": "Michael",
        "lastName": "Chang",
        "email": "mchang@gmail.com",
        "address": "222 Maple Ave",
        "phoneNumber": 5553334444,
        "profileDescription": "Excited to reconnect with old friends",
        "dateOfBirth": datetime.date(1995, 3, 12),
        "sobrietyDate": datetime.date(2024, 6, 15),
        "role": None,
        "accountCreated": datetime.date(2025, 7, 10),
        "primarySubstance": "Alcohol",
        "status": 1,
        "last_login": datetime.datetime(2025, 12, 1),
        "last_logout": datetime.datetime(2025, 12, 1),
        "TOSConsent": True,
        "is_active": True,
        "is_staff": False,
        "is_superuser": False
    },
    {
        "password": "alumniuser03",
        "accountType": 0,
        "permissionsLevel": None,
        "firstName": "Linda",
        "lastName": "Harrison",
        "email": "lharrison@gmail.com",
        "address": "789 Oak Blvd",
        "phoneNumber": 5556667777,
        "profileDescription": "Looking forward to supporting others",
        "dateOfBirth": datetime.date(1987, 11, 5),
        "sobrietyDate": datetime.date(2023, 12, 20),
        "role": None,
        "accountCreated": datetime.date(2025, 5, 5),
        "primarySubstance": "Opioids",
        "status": 1,
        "last_login": datetime.datetime(2025, 12, 1),
        "last_logout": datetime.datetime(2025, 12, 1),
        "TOSConsent": True,
        "is_active": True,
        "is_staff": False,
        "is_superuser": False
    },
    # Partner (accountType 1)
    {
        "password": "partneruser00",
        "accountType": 1,
        "permissionsLevel": 1,
        "firstName": "Patrick",
        "lastName": "Dateman",
        "email": "psycho@gmail.com",
        "address": "5555 Drive Dr SE",
        "phoneNumber": 4444444444,
        "profileDescription": "I am just a partner guy",
        "dateOfBirth": datetime.date(1984, 2, 18),
        "sobrietyDate": None,
        "role": "Recovery Coach",
        "accountCreated": datetime.date(2025, 6, 15),
        "primarySubstance": None,
        "status": 1,
        "last_login": datetime.datetime(2025, 12, 1),
        "last_logout": datetime.datetime(2025, 12, 1),
        "TOSConsent": True,
        "is_active": True,
        "is_staff": True,
        "is_superuser": False
    },
    # Additional Partner
    {
        "password": "partneruser01",
        "accountType": 1,
        "permissionsLevel": 1,
        "firstName": "Jessica",
        "lastName": "Morris",
        "email": "jmorris@gmail.com",
        "address": "333 Pine St",
        "phoneNumber": 5558889999,
        "profileDescription": "Passionate about helping others recover",
        "dateOfBirth": datetime.date(1990, 9, 30),
        "sobrietyDate": None,
        "role": "Therapist",
        "accountCreated": datetime.date(2025, 6, 25),
        "primarySubstance": None,
        "status": 1,
        "last_login": datetime.datetime(2025, 12, 1),
        "last_logout": datetime.datetime(2025, 12, 1),
        "TOSConsent": True,
        "is_active": True,
        "is_staff": True,
        "is_superuser": False
    },
    # Admin (accountType 2)
    {
        "password": "adminuser00",
        "accountType": 2,
        "permissionsLevel": 2,
        "firstName": "Polly",
        "lastName": "Bingus",
        "email": "bing@gmail.com",
        "address": "1111 Drive Dr SE",
        "phoneNumber": 1111111111,
        "profileDescription": "I am just an admin gal",
        "dateOfBirth": datetime.date(1988, 3, 9),
        "sobrietyDate": None,
        "role": "Staff",
        "accountCreated": datetime.date(2025, 6, 15),
        "primarySubstance": None,
        "status": 1,
        "last_login": datetime.datetime(2025, 12, 1),
        "last_logout": datetime.datetime(2025, 12, 1),
        "TOSConsent": True,
        "is_active": True,
        "is_staff": True,
        "is_superuser": True
    },
]

# Create users
for u in users:
    if u.get("is_superuser"):
        CtnmUser.objects.create_superuser(**u)
    else:
        CtnmUser.objects.create_user(**u)

print("User population complete!")
