from django.shortcuts import render
from django.db import connection
from django.conf import settings
from django.shortcuts import render
from .forms import LoginForm
from .models import User
import subprocess
import os



def home(request):
    return render(request, 'index.html')

def login_view(request):
    msg = ""
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            if username == 'admin' and password == '1234':
                msg = "로그인 성공"
            else:
                msg = "로그인 실패"
    else:
        form = LoginForm()
    return render(request, 'login_form.html', {'form': form, 'msg': msg})

def secure_login(request):
    sql = "SELECT * FROM myapp_User WHERE username = %s AND password = %s"
    params = []
    user = None
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            params = [username, password]
            user = User.objects.filter(username=username, password=password).first()
            return render(request, 'success.html', {
                'sql': sql,
                'params': params,
                'user': user,
            })
    else:
        form = LoginForm()
    return render(request, 'login_form.html', {'form': form})

def vuln_login(request):
    if request.method == 'POST':
        username = request.POST.get("username", "")
        password = request.POST.get("password", "")
        sql = f"SELECT * FROM myapp_user WHERE username='{username}' AND password='{password}'"
        with connection.cursor() as cursor:
            cursor.execute(sql)
            results = cursor.fetchall()
        return render(request, 'vuln_result.html', {
            'sql': sql,
            'results': results
        })
    else:
        form = LoginForm()
        return render(request, 'login_form.html', {'form': form})

def user_list(request):
    users = User.objects.all().order_by('id')
    return render(request, 'user_list.html', {'users': users})

def code_view(request):
    msg = ""
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            if username == 'admin' and password == '1234':  # 기본 로그인 예시
                msg = "로그인 성공"
            else:
                msg = "로그인 실패"
    else:
        form = LoginForm()
    return render(request, 'code_form.html', {'form': form, 'msg': msg})


def safe_code(request):
    result = None
    code = ''
    if request.method == 'POST':
        code = request.POST.get('code', '')
        allowed = {
            'add': lambda a, b: a + b,
            'sub': lambda a, b: a - b,
            'mul': lambda a, b: a * b,
            'div': lambda a, b: a / b if b != 0 else 'Error: division by zero',
        }
        parts = code.split()
        if (
            len(parts) == 3
            and parts[0] in allowed
            and parts[1].isdigit()
            and parts[2].isdigit()
        ):
            a, b = int(parts[1]), int(parts[2])
            result = allowed[parts[0]](a, b)
        else:
            result = '허용된 함수(add, sub, mul, div)만 사용하세요.'
    return render(request, 'safe_code.html', {'result': result, 'code': code})


def unsafe_code(request):
    result = ''
    code = request.POST.get('code', '').strip()
    if code:
        try:
            if all(c in "0123456789+-*/(). " for c in code):
                result = str(eval(code))
            else:
                result = str(eval(code))
        except Exception as e:
            result = str(e)
    return render(request, 'unsafe_code.html', {'result': result, 'code': code})


def xss_main(request):
    return render(request, 'xss_form.html')

def xss_safe(request):
    content = request.GET.get('content', '')
    return render(request, 'xss_safe.html', {'content': content})

def xss_unsafe(request):
    content = request.GET.get('content', '')
    return render(request, 'xss_unsafe.html', {'content': content})

def path_main(request):
    return render(request, 'path_form.html')

def path_vuln(request):
    content = ''
    filename = request.GET.get('file', '')
    if filename:
        try:
            base_dir = os.path.join(settings.BASE_DIR, 'samples')
            path = os.path.join(base_dir, filename)
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
        except Exception as e:
            content = f'에러: {e}'
    return render(request, 'path_vuln.html', {
        'filename': filename,
        'content': content,
    })


def path_safe(request):
    content = ''
    filename = request.GET.get('file', '')
    if filename:
        try:
            base_dir = os.path.join(settings.BASE_DIR, 'samples')
            requested = os.path.realpath(os.path.join(base_dir, filename))
            base_real = os.path.realpath(base_dir)
            if not requested.startswith(base_real + os.sep):
                content = '허용되지 않은 경로입니다.'
            else:
                with open(requested, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
        except Exception as e:
            content = '파일을 읽을 수 없습니다.'
    return render(request, 'path_safe.html', {
        'filename': filename,
        'content': content,
    })

    
def path_list(request):
    base_dir = os.path.join(settings.BASE_DIR, 'samples')
    files = []
    if os.path.isdir(base_dir):
        for name in os.listdir(base_dir):
            full = os.path.join(base_dir, name)
            if os.path.isfile(full):
                size = os.path.getsize(full)
                files.append({'name': name, 'size': size})
    return render(request, 'path_list.html', {'files': files})