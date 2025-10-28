
from django.contrib import admin
from django.urls import path
from blog_app.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signuppage',signuppage,name='signupurl'),
    path('loginurl/',loginpage,name='loginurl'),
    path('',homepage,name='homeurl'),
    path('logout/',logoutpage,name='logouturl'),
     path('posturl/',postpage,name='posturl'),
    path('addposturl/',addpostpage,name='addposturl'),
    path('listurl/',listpage,name='listurl'),
    path('editurl/<int:id>',editpage,name='editurl'),
    path('delete/<int:id>',deletepage,name='deleteurl'),
    path('change_status/<int:id>/', change_status, name='change_status'),
    
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
