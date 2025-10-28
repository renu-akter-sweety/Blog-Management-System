# Blog-Management-System
Project Setup: 
Demonstration: Blog Management System 
• Project Name: blog_project 
• App Name: blog_app 
• Model: UserInfoModel and PostModel 
UsernfoModel: 
Used for authentication and user registration. 
Fields: 
• username 
• email 
• password 
• full_name 
• user_type (Author, Admin) 
PostModel: 
Fields: 
• title 
• content 
• category (Technology, Lifestyle, Business) 
• status (Pending, Publish, Reject) 
• image 
• published_date 
• updated_at 
• created_by (Relation with UserInfoModel) 
Additional Conditions: 
• Each Authors can create, update, or delete their own posts. 
• Initially Post Status will be the Pending. Only Admin can change the status of the post. If click 
Publish button status will be Publish, if click Reject button status will be Reject. Both buttons 
only show when status Pending. 
• Admin can only view all the posts.  
• Posts should be listed in descending order of creation date. 
• On the Home Page display the logged-in user information like: Full Name, User Type 
Navigation Bar: 
• Author: Home, Post, Add Post, Logout 
• Admin: Home, Post, Logout 
