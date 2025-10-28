from django.shortcuts import render,redirect
from blog_app.models import *
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
# Create your views here.
def homepage(req):
    
    return render(req,'master/base.html')

def signuppage(req):
    if req.method=='POST':
 
        full_name=req.POST.get('full_name')
        password=req.POST.get('psw')
        username=req.POST.get('username')
        user_type = req.POST.get('user_type')
        
        email=req.POST.get('email')
        confirm_password=req.POST.get('psw-repeat')
        
        if password == confirm_password:
        
         UserInfoModel.objects.create_user(
            full_name=full_name,
            email=email,
            password=confirm_password,
            user_type=user_type,
            username=username,
        )
        return redirect("loginurl")
    
    
    return render(req,'user/sign_up.html')

def loginpage(req):
     if req.method=='POST':
 
        username=req.POST.get('username')
        password=req.POST.get('psw')
       
        
        user=authenticate(
            req,
            username=username,
            password=password,
        )
        if user:
          login(req,user)
        return redirect("posturl")
          
    
     return render(req,'user/log_in.html')
def logoutpage(req):
    logout(req)
    return redirect('loginurl')

#form table 

def postpage(req):

    return render(req,'post/post.html')
def addpostpage(req):
    if req.method == 'POST':
        PostModel.objects.create(
            title=req.POST.get('title'),
            content=req.POST.get('content'),
            category=req.POST.get('category'),
            status=req.POST.get('status'),
            image=req.FILES.get('image'),
            published_date=req.POST.get('published_date'),
            created_by=req.user 
        )
        return redirect('listurl')     

    return render(req,'post/addpost.html')


def listpage(req):
    current_user = req.user
    current_user_type =req.user.user_type 

   
    if current_user_type == 'Admin':
        posts = PostModel.objects.all()
    else:
        posts = PostModel.objects.filter(created_by=current_user)

    context = {
        'posts': posts,
    }

    return render(req, 'post/listpost.html', context)


def editpage(request,id):
    posts = PostModel.objects.get(id=id)

    if request.method == 'POST':
        posts.title = request.POST.get('title')
        posts.content = request.POST.get('content')
        posts.category = request.POST.get('category')
        posts.status = request.POST.get('status')
        posts.published_date = request.POST.get('published_date')

        # Replace image if a new one is uploaded
        if request.FILES.get('image'):
            posts.image = request.FILES.get('image')

        posts.save()
        return redirect('listurl')
    context={
        "posts":posts,
    }

    return render(request, 'post/editpost.html',context)    

   


def deletepage(req,id):
    PostModel.objects.get(id=id).delete()

    return redirect('listurl')

def change_status(req, id):
    posts = PostModel.objects.all(id=id)
    print(f"Current status: {posts.status}")
    
    if posts.status == 'Pending':
        posts.status = 'Publish'
    elif posts.status == 'Pending':
        posts.status = 'Reject'

    posts.save()
    return redirect('listurl')  # or wherever you want to redirect
