import datetime
from django.db import models
from django.db import connection
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager

# Create your models here.

class CtnmUserManager(BaseUserManager):
    """
    Manager for CtnmUser to handle creating users and superusers.
    Will allow for custom user model to be compatible with Django
    login and authentication.
    Allows users to be created programmatically with the following:

    ------------------------------------
    from accounts.models import CtnmUser

    new_user = CtnmUser.objects.create_user(
        password="SecurePass123",
        firstName="Alice",
        lastName="Smith",
        email="alice@example.com",
        accountType=1,
        permissionsLevel=5,
        address="123 Main St",
        phoneNumber=1234567890,
        profileDescription="Hello, I'm Alice",
        dateOfBirth="1990-01-01",
        accountCreated="2025-12-02",
        TOSConsent=True,
        is_active=True,
        is_staff=False,
        is_superuser=False
    )
    -------------------------------------
    where only the fields you want to set explicitly must be added

    When the command is run, Django executes an INSERT statement on the ctnm_users table.
    The ORM writes to the DB.
    Users added via programs OR the admin interface will be added to the database.
    """

    @staticmethod
    def get_user_id(accountType):
        """
        Retrieve userID from db sequences

        :param accountType: type of account of user to be created
                            0 - Alumni
                            1 - Partner
                            2 - Admin

        :return: retrieved userID
        """

        # get correct id sequence based on the account type
        if accountType == 0:
            sequence = "ctnm_alumni_seq"
        elif accountType == 1 or accountType == 2:
            sequence = "ctnm_partner_seq"
        else:
            raise ValueError("account type must be either 0, 1 or 2")

        # build cursor to pull next user id from sequence
        with connection.cursor() as cursor:
            cursor.execute(f"SELECT nextval('{sequence}');")
            row = cursor.fetchone()

        return row[0]


    def create_user(self, password=None, **extra_fields):
        """
        Always use to create new user objects

        :param password:
        :param extra_fields:
        :return:
        """

        # can create a userID manually if desired
        if 'userID' not in extra_fields:
            # retrieve user account type
            accountType = extra_fields.get("accountType")
            if accountType is None:
                raise ValueError("accountType is required to generate a userID")
            extra_fields["userID"] = self.get_user_id(accountType)

        # normalize email
        if "email" in extra_fields:
            extra_fields["email"] = self.normalize_email(extra_fields["email"])

        user = self.model(**extra_fields)
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_superuser(self, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        # superuser will always be an admin - accountType = 2
        extra_fields.setdefault("accountType", 2)

        if "userID" not in extra_fields:
            extra_fields["userID"] = self.get_user_id(extra_fields["accountType"])

        # set default values for superusers made in CLI
        if 'address' not in extra_fields:
            extra_fields["address"] = 'sudo'
        if 'phoneNumber' not in extra_fields:
            extra_fields["phoneNumber"] = 0
        if 'profileDescription' not in extra_fields:
            extra_fields["profileDescription"] = 'sudo'
        if 'dateOfBirth' not in extra_fields:
            extra_fields["dateOfBirth"] = datetime.date.today()
        if 'accountCreated' not in extra_fields:
            extra_fields["accountCreated"] = datetime.date.today()
        if 'TOSConsent' not in extra_fields:
            extra_fields["TOSConsent"] = True

        if not extra_fields.get("is_staff"):
            raise ValueError("Superuser must have is_staff=True.")
        if not extra_fields.get("is_superuser"):
            raise ValueError("Superuser must have is_superuser=True.")

        return self.create_user(password=password, **extra_fields)

class CtnmUser(AbstractBaseUser, PermissionsMixin):
    """
    User class to handle users from the cntm_users table
    """

    userID = models.IntegerField(primary_key=True, db_column="user_id")
    password = models.CharField(max_length=128, db_column="password")
    accountType = models.IntegerField(db_column="account_type")
    permissionsLevel = models.IntegerField(null=True, db_column="permissions_level")
    firstName = models.CharField(max_length=30, db_column="first_name")
    lastName = models.CharField(max_length=30, db_column="last_name")
    email = models.EmailField(max_length=50, unique=True, db_column="email")
    address = models.CharField(max_length=50, db_column="address")
    phoneNumber = models.BigIntegerField(db_column="phone_number")
    profileDescription = models.CharField(max_length=500, db_column="profile_description")
    dateOfBirth = models.DateField(db_column="date_of_birth")
    sobrietyDate = models.DateField(null=True, db_column="sobriety_date")
    role = models.CharField(max_length=30, null=True, db_column="role")
    accountCreated = models.DateField(db_column="account_created")
    primarySubstance = models.CharField(max_length=50, null=True, db_column="primary_substance")
    status = models.IntegerField(null=True, db_column="status")
    last_login = models.DateTimeField(null=True, db_column="last_login")
    last_logout = models.DateTimeField(null=True, db_column="last_logout")
    TOSConsent = models.BooleanField(db_column="tos_consent")

    # Required Django fields
    is_active = models.BooleanField(default=True, db_column="is_active")
    is_staff = models.BooleanField(default=False, db_column="is_staff")
    is_superuser = models.BooleanField(default=False, db_column="is_superuser")

    # reference to Django fields
    USERNAME_FIELD = "email"  # login field
    REQUIRED_FIELDS = ["firstName", "lastName"]

    objects = CtnmUserManager()

    def get_username(self):
        return getattr(self, self.USERNAME_FIELD)

    def __str__(self):
        return f"ID: {self.userID}, Name: {self.firstName} {self.lastName}, \t {self.profileDescription}"

    class Meta:
        db_table = "ctnm_users"
        app_label = "users"
        # ensures that django will not try to create or alter tables
        managed = False