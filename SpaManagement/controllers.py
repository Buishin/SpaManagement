from flask import render_template, request, redirect
from flask_login import login_user, logout_user, login_required, current_user
from SpaManagement import app, db, login
from SpaManagement.models import User, UserRole
import hashlib


@login.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def auth_user(username, password):
    password_hash = hashlib.md5(password.strip().encode('utf-8')).hexdigest()
    return User.query.filter_by(username=username.strip(), password=password_hash).first()



@app.route('/login', methods=['GET', 'POST'])
def login_my_user():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = auth_user(username, password)
        if user:
            login_user(user)
            return redirect('/')
        else:
            return render_template('login.html', err_msg='Tên đăng nhập hoặc mật khẩu không đúng')
    return render_template('login.html')



@app.route('/register', methods=['GET', 'POST'])
def register_user():
    if request.method == 'POST':
        name = request.form['name']
        username = request.form['username']
        password = request.form['password']

        if User.query.filter_by(username=username).first():
            return render_template('register.html', err_msg='Username đã tồn tại')

        new_user = User(
            name=name,
            username=username,
            password=hashlib.md5(password.encode()).hexdigest(),
            role=UserRole.CUSTOMER
        )
        db.session.add(new_user)
        db.session.commit()
        return redirect('/login')

    return render_template('register.html')


@app.route('/logout')
@login_required
def logout_route():
    logout_user()
    return redirect('/login')
