
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index,name="index"),
    path('about/', views.about,name="about"),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('login_action/', views.login_action, name='login_action'),
    path('user_home/', views.user_home, name='user_home'),
    path('teacher_home/', views.teacher_home, name='teacher_home'),
    path('admin_home/', views.admin_home, name='admin_home'),
    path('common_logout/', views.common_logout, name='common_logout'),

    path('teacher_register/', views.teacher_register, name='teacher_register'),
    path('student_reg/', views.student_reg, name='student_reg'),
    path('students/', views.students, name='students'),
    path('teacher_list/', views.teacher_list, name='teacher_list'),
    path('teacher_delete/', views.teacher_delete, name='teacher_delete'),
    path('student_delete/', views.student_delete, name='student_delete'),

    path('add_exp/', views.add_exp, name='add_exp'),
    path('view_exp/', views.view_exp, name='view_exp'),
    path('add_reply/', views.add_reply, name='add_reply'),
    path('view_history/', views.view_history, name='view_history'),
    path('reply_feedback/', views.reply_feedback, name='reply_feedback'),
    path('feedback/', views.feedback, name='feedback'),
    path('profile/', views.profile, name='profile'),
    path('add_works/', views.add_works, name='add_works'),
    path('delete_work/', views.delete_work, name='delete_work'),
    path('view_work/', views.view_work, name='view_work')




    



    
]
