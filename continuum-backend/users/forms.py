from django import forms
from .models import CtnmUser
from django.core.exceptions import ValidationError
import datetime


class AddAlumniForm(forms.ModelForm):
    # Override password field to use PasswordInput widget
    password = forms.CharField(widget=forms.PasswordInput, required=True)

    class Meta:
        model = CtnmUser
        fields = [
            'firstName',
            'lastName',
            'email',
            'address',
            'phoneNumber',
            'dateOfBirth',
            'sobrietyDate',
            'primarySubstance',
        ]

    def save(self, commit=True):
        # Use the cleaned_data to pass values into create_user
        data = self.cleaned_data

        user = CtnmUser.objects.create_user(
            password=data['password'],
            firstName=data['firstName'],
            lastName=data['lastName'],
            email=data['email'],
            accountType=0,  # Alumni
            permissionsLevel=None,
            address=data['address'],
            phoneNumber=data['phoneNumber'],
            profileDescription=' ',
            dateOfBirth=data['dateOfBirth'],
            sobrietyDate=data.get('sobrietyDate'),
            role=None,
            accountCreated=datetime.date.today(),
            primarySubstance=data.get('primarySubstance', ''),
            status=1,
            last_login=None,
            last_logout=None,
            TOSConsent=True,
            is_active=True,
            is_staff=False,
            is_superuser=False
        )

        return user

    # Ensure emails are not duplicated
    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        if CtnmUser.objects.filter(email__iexact=email).exists():
            raise ValidationError("This email is already registered.")
        return email
