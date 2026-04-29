from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('secure_login/', views.secure_login, name='secure_login'),
    path('vuln_login/', views.vuln_login, name='vuln_login'),
    path('userlist/', views.user_list, name='user_list'),
    path('code/', views.code_view, name='code'),
    path('unsafe_code/', views.unsafe_code, name='unsafe_code'),
    path('safe_code/', views.safe_code, name='safe_code'),
    path('xss/', views.xss_main, name='xss'),
    path('xss/safe/', views.xss_safe, name='xss_safe'),
    path('xss/unsafe/', views.xss_unsafe, name='xss_unsafe'),
    path('path/', views.path_main, name='path'),
    path('path/vuln/', views.path_vuln, name='path_vuln'),
    path('path/safe/', views.path_safe, name='path_safe'),
    path('path/list/', views.path_list, name='path_list'),
]
