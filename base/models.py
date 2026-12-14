from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

def upload_to(instance, filename):
    return 'avatar/{filename}'.format(filename=filename)

# Create your models here.
class Role(models.Model):
    USER = "USER"
    ROOT_ADMIN = "ROOT_ADMIN"

    ROLE_CHOICES = [(USER, "User"), (ROOT_ADMIN, "Root Admin")]

    name = models.CharField(max_length=50, choices=ROLE_CHOICES,unique=True)
    description = models.TextField(null=True,blank=True)

    def __str__(self):
        return self.name


class User(AbstractUser):
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True,blank=True,related_name="users")
    name = models.CharField(null=True, max_length=255, blank=True)
    email = models.EmailField(unique=True, null=True, blank=True)
    bio = models.TextField(null=True, blank=True,)

    avatar = models.ImageField(_("Image"), null=True, default="avatar.svg", upload_to=upload_to)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

class Topic(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Room(models.Model):
    host = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    topics = models.ManyToManyField(Topic, related_name="rooms", blank=True)
    name = models.CharField(max_length=200)
    description = models.CharField(null=True, blank = True,max_length=500)
    participants = models.ManyToManyField(User, related_name='participants', blank=True)
    updated = models.DateTimeField(auto_now=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-updated', '-created']

    def __str__(self):
        return self.name

class Message(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    body = models.TextField()
    updated = models.DateTimeField(auto_now=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-updated', '-created']

    def __str__(self):
        return self.body[0:50]