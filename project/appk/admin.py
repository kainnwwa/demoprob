from django.contrib import admin
from .models import UserWithPhone, Course, Application

admin.site.register(UserWithPhone)
admin.site.register(Course)
admin.site.register(Application)
