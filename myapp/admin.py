from django.contrib import admin
from .models import User  # myscore는 import하지 않음

admin.site.register(User)  # User 모델만 등록
