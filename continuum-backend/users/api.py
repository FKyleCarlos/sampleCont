from ninja import NinjaAPI, Schema
from .models import CtnmUser


api = NinjaAPI()


class UserSchema(Schema):
    userId: int
    firstName = str
    lastName = str
    email = str
    phoneNumber = str

@api.get("/users", response=list[UserSchema])
def list_users(request):
    users = CtnmUser.objects.all()
    return users
