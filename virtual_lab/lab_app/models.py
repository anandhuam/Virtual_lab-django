from django.db import models



class Login(models.Model):
    login_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=128) 
    usertype = models.CharField(max_length=15)
    status = models.CharField(max_length=15)

    class Meta:
        db_table = "tbl_login"  

    def __str__(self):
        return self.username


class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    address = models.TextField()
    gender = models.CharField(max_length=10, default='Male')
    place = models.TextField()
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    login = models.ForeignKey(Login, on_delete=models.CASCADE)
    semester = models.IntegerField( default=1)
    batch = models.CharField(max_length=20)
    department = models.CharField(max_length=100)

    class Meta:
        db_table = "tbl_student"

    def __str__(self):
        return self.name



class Teacher(models.Model):
    teacher_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    address = models.TextField()
    place = models.TextField()
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    gender = models.CharField(max_length=10, default='Male')
    department = models.CharField(max_length=100)
    profile_picture = models.ImageField(upload_to='teacher_profiles/', null=True, blank=True)
    login = models.ForeignKey(Login, on_delete=models.CASCADE, related_name='students')

    class Meta:
        db_table = "tbl_teacher"

    def __str__(self):
        return self.name


from django.db import models

class Experiment(models.Model):
    experiment_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    objective = models.TextField()
    procedure = models.TextField()
    results = models.TextField()

    image = models.ImageField(upload_to='experiment_images/', null=True, blank=True)
    file_upload = models.FileField(upload_to='experiment_files/', null=True, blank=True)
    teacher = models.ForeignKey('Teacher', on_delete=models.SET_NULL, null=True, blank=True)
    user = models.ForeignKey('User', on_delete=models.SET_NULL, null=True, blank=True)
    reply = models.TextField(null=True)

    class Meta:
        db_table = "tbl_experiment"
    

    def __str__(self):
        return self.title


class Works(models.Model):
    work_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    teacher = models.ForeignKey('Teacher', on_delete=models.SET_NULL, null=True, blank=True)
    class Meta:
        db_table = "tbl_works"
    

    def __str__(self):
        return self.title


# Feedback Model
class Feedback(models.Model):
    fd_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    feedback = models.TextField()
    reply = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'tbl_feedback'