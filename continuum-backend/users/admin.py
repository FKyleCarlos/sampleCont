from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CtnmUser


@admin.register(CtnmUser)
class CtnmUserAdmin(UserAdmin):
    """
    Custom admin for CtnmUser, used to create new user objects in the Django admin interface.
    """
    model = CtnmUser
    list_display = ("userID", "firstName", "lastName", "is_staff", "is_superuser")
    list_filter = ("is_staff", "is_superuser", "is_active", "accountType")
    search_fields = ("userID", "firstName", "lastName", "email")
    ordering = ("userID",)

    # Fieldsets for viewing/editing existing users
    fieldsets = (
        (None, {"fields": ("userID", "password")}),
        ("Personal Info", {"fields": (
            "firstName",
            "lastName",
            "email",
            "address",
            "phoneNumber",
            "profileDescription",
            "dateOfBirth",
            "sobrietyDate",
            "role",
            "primarySubstance",
            "status",
        )}),
        ("Permissions", {"fields": (
            "is_staff",
            "is_superuser",
            "is_active",
            "accountType",
            "permissionsLevel",
        )}),
        ("Important Dates", {"fields": ("last_login", "last_logout", "accountCreated")}),
        ("Agreements", {"fields": ("TOSConsent",)}),
    )

    # Fieldsets for adding new users via the admin
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "userID",
                "firstName",
                "lastName",
                "email",
                "password1",
                "password2",
                "is_staff",
                "is_superuser",
                "is_active",
                "accountType",
                "permissionsLevel",
            ),
        }),
    )
