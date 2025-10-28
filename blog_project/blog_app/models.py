from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class UserInfoModel(AbstractUser):
    USER_TYPE=[
        ('Author','Author'),
        ('Admin','Admin'),
    ]
    full_name=models.CharField( max_length=10 ,null=True)
    user_type=models.CharField(choices=USER_TYPE, max_length=50 ,null=True)

    def __str__(self):
        return self.username
class PostModel(models.Model):
    CATEGORY=[
        ('Technology','Technology'),
        ('Lifestyle','Lifestyle'),
        ('Business','Business'),
    ]
    STATUS=[
    ('Pending','Pending'),
    ('Publish','Publish'),
    ('Reject','Reject'),
]
    
    
    title=models.CharField( max_length=10, null=True)
    content=models.TextField(null=True)
    category=models.CharField(choices=CATEGORY, max_length=50 ,null=True)
    status=models.CharField(choices=STATUS, max_length=50, null=True)
    image=models.ImageField(upload_to='media/image', null=True)
    published_date=models.DateField(null=True)
    updated_at=models.DateField(auto_now_add=True,null=True)
    created_by=models.ForeignKey(UserInfoModel, on_delete=models.CASCADE,null=True)
    def __str__(self):
        return self.title