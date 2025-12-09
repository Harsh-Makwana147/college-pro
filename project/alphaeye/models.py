from django.db import models


class UserData(models.Model):
    username = models.CharField(max_length=255, null=True, blank=True)
    useremail = models.CharField(max_length=255, null=True, blank=True, db_index=True)
    password = models.CharField(max_length=255, null=True, blank=True)
    status = models.BooleanField(default=0)
    joindate = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
         return self.useremail
