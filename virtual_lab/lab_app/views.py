from django.shortcuts import render,HttpResponse,redirect
from .models import *
from django.contrib import messages
from django.contrib.auth import authenticate


def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def login(request):
    return render(request,'login.html')



def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')

        if Login.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('register')
        login_obj = Login(
            username=request.POST.get('username'),
            password=request.POST.get('password'),  
            usertype='user',
            status='Active'
        )
        login_obj.save()

        user_obj = User(
            login=login_obj,
            name=request.POST.get('name'),
            address=request.POST.get('address'),
            email=request.POST.get('email'),
            place=request.POST.get('place'),
            phone_number=request.POST.get('phone_number'),
            gender=request.POST.get('gender'),
            semester=request.POST.get('semester'),
            batch=request.POST.get('batch'),
            department=request.POST.get('department')
        )
        user_obj.save()
        messages.success(request, "Registration successful.")
        return redirect('register')

    users = User.objects.all()
    return render(request, 'master/student_reg.html', {'ob': users})





def login_action(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(username=username, password=password)
        if user:
            if user.is_superuser:
                request.session['aname'] = username
                request.session['slogid'] = user.id
                return redirect('admin_home')
            else:
                messages.info(request, 'Invalid user.')
                return redirect('login')

        try:
            login_user = Login.objects.get(username=username, password=password)
        except Login.DoesNotExist:
            messages.info(request, 'Invalid user.')
            return redirect('login')

        # Common session setup
        request.session['slogid'] = login_user.login_id

        if login_user.usertype == 'user':
            if login_user.status.lower() == 'active':
                request.session['uname'] = username
                return redirect('user_home')
            elif login_user.status.lower() == 'not active':
                messages.info(request, 'Waiting for approval.')
                return redirect('user_login')
        
        elif login_user.usertype == 'teacher':
            if login_user.status.lower() == 'active':
                request.session['tname'] = username
                return redirect('teacher_home')
            elif login_user.status.lower() == 'not active':
                messages.info(request, 'Waiting for approval.')
                return redirect('login')

        messages.info(request, 'Invalid user.')
        return redirect('login')

    return render(request, 'login.html')


def teacher_register(request):
    if request.method == 'POST':
        username = request.POST.get('username')

        if Login.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('teacher_register')
        login_obj = Login(
            username=request.POST.get('username'),
            password=request.POST.get('password'),  
            usertype='teacher',
            status='Active'
        )
        login_obj.save()

        user_obj = Teacher(
            login=login_obj,
            name=request.POST.get('name'),
            address=request.POST.get('address'),
            email=request.POST.get('email'), 
            phone_number=request.POST.get('phone_number'),
            gender=request.POST.get('gender'),
            department=request.POST.get('department'),
            profile_picture = request.FILES.get('profile_picture')
        )
        user_obj.save()
        messages.success(request, "Registration successful.")
        return redirect('teacher_register')

    police = Teacher.objects.all()
    return render(request, 'master/add_teacher.html', {'ob': police})

        
def user_home(request):
    if 'uname' in request.session:
     
     return render(request,'user/index.html')
    else:
      return redirect('login')   
    
def admin_home(request):
    if 'aname' in request.session:
     return render(request,'master/index.html')
    else:
      return redirect('login')  
    
def teacher_home(request):
    if 'tname' in request.session:
     data=Teacher.objects.get(login_id= request.session['slogid'])
     return render(request,'teacher/index.html',{'a':data})
    else:
      return redirect('login')  
    


# def police_profile(request):
#     if 'pname' not in request.session:
#         return redirect('login')

#     log_id = request.session['slogid']
#     try:
#         user = Teacher.objects.get(login_id=log_id)

#         if request.method == 'POST':
#             user.name = request.POST.get("name")
#             user.email = request.POST.get("email")
#             user.phone_number = request.POST.get("phone_number")
#             user.address = request.POST.get("address")
#             user.city = request.POST.get("city")
#             user.save()
#             messages.success(request, 'Profile updated successfully!')
#             return redirect('police_profile')

#         return render(request, 'police/profile.html', {'data': user})

#     except User.DoesNotExist:
#         messages.error(request, 'user not found')
#         return redirect('login')



    
from django.contrib.auth import logout
def common_logout(request):
    logout(request)
    request.session.delete()
    return redirect('login')



def student_reg(request):
    if 'aname' not in request.session:
        return redirect('login')
    return render(request,'master/student_reg.html')
    
def students(request):
    if 'aname' not in request.session:
        return redirect('login')
    list=User.objects.all()
    return render(request,'master/students.html',{'data':list})

def teacher_list(request):
    if 'aname' not in request.session:
        return redirect('login')
    list=Teacher.objects.all()
    return render(request,'master/teacher_list.html',{'data':list})


def teacher_delete(request):
    data=Teacher.objects.get(teacher_id=request.GET.get("id"))
    data.delete()
    return redirect('teacher_list')

def student_delete(request):
    data=User.objects.get(user_id=request.GET.get("id"))
    data.delete()
    return redirect('students')




# add exp

def add_exp(request):
    if 'uname' not in request.session:
        return redirect('login')
    data=User.objects.all()
    return render(request,'user/add_exp.html',{'data':data})




def add_exp(request):
    data=User.objects.get(login_id= request.session['slogid'])

    if request.method == 'POST':
        
        title = request.POST.get('title')
        objective = request.POST.get('objective')
        procedure = request.POST.get('procedure')
        results = request.POST.get('results')
        teacher_id = request.POST.get('teacher')
        image = request.FILES.get('image')
        file_upload = request.FILES.get('file_upload')

        teacher = Teacher.objects.get(teacher_id=teacher_id)

        Experiment.objects.create(
            title=title,
            objective=objective,
            procedure=procedure,
            results=results,
            image=image,
            file_upload=file_upload,
            teacher=teacher,
            user=data
        )
        messages.success(request, 'Experiment added successfully.') 
        return redirect('add_exp')
    teachers = Teacher.objects.all()
    return render(request, 'user/add_exp.html', {'teachers': teachers})



def view_exp(request):
    if 'tname' not in request.session:
        return redirect('login')
    data=Teacher.objects.get(login_id= request.session['slogid'])
    submission=Experiment.objects.filter(teacher=data,reply__isnull=True)
    return render(request, 'teacher/view_exp.html', {'submissions': submission})


def add_reply(request):
    if request.method == 'POST':
        experiment_id = request.POST.get('experiment_id')  
        data = Experiment.objects.get(experiment_id=experiment_id)
        data.reply = request.POST.get('reply')
        data.save()
        messages.success(request, 'Reply added successfully.')
        return redirect('view_exp') 


def history(request):
    if 'uname' not in request.session:
        return redirect('login')
    data=Experiment.objects.filter(reply__isnull= False)
    return render(request, 'teacher/view_exp.html', {'data': data})


from django.db.models import Case, When, Value, IntegerField

def view_history(request):
    if 'uname' not in request.session:
        return redirect('login')
    
    data = Experiment.objects.filter(user__login_id=request.session['slogid']).annotate(
        has_reply=Case(
            When(reply__isnull=True, then=Value(0)),
            When(reply='', then=Value(0)),  
            default=Value(1),
            output_field=IntegerField()
        )
    ).order_by('has_reply') 
    
    return render(request, 'user/view_history.html', {'data': data})



from django.utils.timezone import now

def feedback(request):
    if 'uname' not in request.session:
        return redirect('login')  # Redirect to login if the session does not contain 'uname'

    try:
        user = User.objects.get(login_id=request.session['slogid'])
    except User.DoesNotExist:
        messages.error(request, "User not found.")
        return redirect('login')

    if request.method == 'POST':
        feedback_text = request.POST.get("feedback")
        if feedback_text:
            # Create a new feedback entry
            Feedback.objects.create(
                feedback=feedback_text,
                date=now(),
                user=user
            )
            messages.success(request, 'Feedback submitted successfully!')
            return redirect('feedback')  # Redirect to avoid re-submission on refresh
        else:
            messages.error(request, 'Feedback cannot be empty!')

    data = Feedback.objects.filter(user=user).order_by('-date') 
    return render(request, 'user/feedback.html', {'data': data})


def reply_feedback(request):
    if 'aname' in request.session:
        if request.method == 'POST':
            fd_id = request.POST.get('fd_id')
            reply = request.POST.get('reply')
            
            Feedback.objects.filter(fd_id=fd_id).update(reply=reply)
            messages.success(request, 'Reply submitted successfully.')
            return redirect('reply_feedback') 
            
        else:
            data = Feedback.objects.all() 
            return render(request, 'master/feedback_view.html', {'data': data})
    else:
        return redirect('login')



def profile(request):
    if 'tname' not in request.session:
        return redirect('login')

    log_id = request.session['slogid']
    try:
        teacher = Teacher.objects.get(login_id=log_id)

        if request.method == 'POST':
            teacher.name = request.POST.get("name")
            teacher.email = request.POST.get("email")
            teacher.phone_number = request.POST.get("phone_number")
            teacher.address = request.POST.get("address")
            teacher.gender = request.POST.get("gender")

            teacher.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')

        return render(request, 'teacher/profile.html', {'data': teacher})

    except Teacher.DoesNotExist:
        messages.error(request, 'Teacher not found')
        return redirect('login')


def add_works(request):
    if 'tname' in request.session:
        log_id = request.session['slogid']

        teacher = Teacher.objects.get(login_id=log_id)
        if request.method == 'POST':
            ob=Works()
            ob.title = request.POST.get('title')
            ob.description = request.POST.get('description')
            ob.teacher = teacher
            ob.save()
            messages.success(request, 'Work added successfully.')
            return redirect('add_works') 
            
        else:
            data = Works.objects.filter(teacher=teacher) 
            return render(request, 'teacher/add_works.html', {'data': data})
    else:
        return redirect('login')
    

def delete_work(request):
    work = Works.objects.get(work_id=request.GET.get('work_id'))
    work.delete()
    messages.success(request, 'Work deleted successfully.')
    return redirect('add_works')
    
def view_work(request):
    if 'uname' not in request.session:
        return redirect('login')
    data = Works.objects.all()
    return render(request, 'user/view_works.html', {'works': data})
    