import uuid
from django.db import models

class User(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    username = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True, db_index=True)
    mobilenumber = models.CharField(
        max_length=20,
        unique=True,
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username


class Userdetails(models.Model):
    User = models.OneToOneField(User, related_name="details", on_delete=models.CASCADE)
    firstname = models.CharField()
    lastname = models.CharField()

    def __str__(self):
        return f"{self.firstname} {self.lastname}"
