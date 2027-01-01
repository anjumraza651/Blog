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

student_info = [
    {
        'name': 'Anjum Raza',
            'id': 1,
            'university': 'Karakoram International University',
            'department': 'BS software Engineering',
            'age': 22,
            'roll_no': '11232', 
            'hobbies': ['Reading', 'Coding', 'Traveling'], 
            'address': '123 Main Street, City, Country',
            'bio': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ',
            'gender': 'Male',
            'blood_group': 'AB+',
            'religion': 'Islam',
            'academic_year': '2023'
    },
    {
        'name': 'Ali zain',
            'id': 2,
            'university': 'Karakoram International University',
            'department': 'BS Artificial Intelligence',
            'age': 20,
            'roll_no': '12345', 
            'hobbies': ['Reading', 'Coding', 'Traveling'], 
            'address': '123 Main Street, City, Country',
            'bio': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ',
            'gender': 'Male',
            'blood_group': 'O+',
            'religion': 'Islam',
            'academic_year': '2023'
    },
    {
        'name': 'asif ali',
            'id': 3,
            'university': 'Karakoram International University',
            'department': 'BS Artificial Intelligence',
            'age': 20,
            'roll_no': '12456', 
            'hobbies': ['Reading', 'Coding', 'Traveling'], 
            'address': '12333 Main Street, City, Country',
            'bio': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ',
            'gender': 'Male',
            'blood_group': 'O-',
            'religion': 'Islam',
            'academic_year': '2024'
    },
    {
        'name': 'Aliya Raza',
            'id': 4,
            'university': 'Karakoram International University',
            'department': 'BS Data Science',
            'age': 23,
            'roll_no': '123', 
            'hobbies': ['Reading', 'Coding', 'Traveling'], 
            'address': '123 Main Street, City, Country',
            'bio': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ',
            'gender': 'Female',
            'blood_group': 'AB-',
            'religion': 'Islam',
            'academic_year': '2025'
    },{
        'name': 'ali Raza',
            'id': 5,
            'university': 'Karakoram International University',
            'department': 'BS cyber security',
            'age': 23,
            'roll_no': '152123', 
            'hobbies': ['Reading', 'Coding', 'Traveling'], 
            'address': '12e343 Main Street, City, Country',
            'bio': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ',
            'gender': 'Male',
            'blood_group': 'A-',
            'religion': 'Islam',
            'academic_year': '2023'
    }
      
]
def student_detail(request, student_id):

    student = next(
        (s for s in student_info if s['id'] == student_id),
        None
    )

    if student is None:
        return HttpResponse("Student not found")

    return render(request, 'blog/student_detail.html', {
        'student': student
    })
def student_list(request):
    return render(request, 'blog/student_list.html', {
        'students': student_info
    })  
 
 
 
 
 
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
