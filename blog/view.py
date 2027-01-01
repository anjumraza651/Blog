from django.http import HttpResponse, request
from django.contrib.auth.models import User
from django.shortcuts import render, redirect

def student(request):
    student_info = {
        'name': 'Anjum Raza',
        'university': 'Karakoram International University',
        'department': 'BS Information Technology',
        'age': 20,
        'roll_no': '12345',
        'academic_year': '2023',
        'religion': 'Islam',
        'blood_group': 'O+',
        'hobbies': ['Reading', 'Coding', 'Traveling'],
        'qualifications': [ 
            {'name': 'ali', 'board': 'KIU', 'year':2023,'total_marks': '100', 'obtained_marks': 85,'percentage': '85%'},
            {'name': 'zain', 'board': 'FBSIE', 'year': 2024,'total_marks': '150', 'obtained_marks': 127,'percentage': '84.66%'},
            {'name': 'fiazan', 'board': 'KIU', 'year':2020,'total_marks': '200', 'obtained_marks': 150,'percentage': '75%'},
              
        ],
        'O_I': 'lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.'
    }
    return render(request, 'blog/student.html', student_info)

def contact(request):
     if request.method == 'POST':

      name = request.POST.get('name')
      email = request.POST.get('email')
      message = request.POST.get('message')
       
      request.session['name'] = name
      request.session['email'] = email
      request.session['message'] = message
         
      return redirect('success' )
     return render(request,'blog/contact.html')
 
def success (request):
     data = {     
             'name' : request.session.get('name'),
             'email' : request.session.get('email'),
             'message' : request.session.get('message')
         }
     return render(request, 'blog/success.html', data)
 
def about (request):
         return render(request, 'blog/about.html')

 
 
 
 
 
 
 
# def register(request):

#     if request.method == 'POST':

#         username = request.POST.get('username')
#         email = request.POST.get('email')
#         password = request.POST.get('password')

#         if User.objects.filter(username=username).exists():
#             return render(request, 'blog/register.html', {
#                 'error': 'Username already exists!'
#             })

#         User.objects.create_user(
#             username=username,
#             email=email,
#             password=password
#         )

#         return render(request, 'blog/register.html', {
#             'success': 'Registration successful!'
#         })

#     return render(request, 'blog/register.html')
