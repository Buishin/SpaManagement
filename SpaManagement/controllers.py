from datetime import datetime
from flask import render_template, request, redirect, url_for
from flask_login import login_user, logout_user, login_required, current_user
from SpaManagement import app, db, login, dao
from SpaManagement.models import User, UserRole, AppointmentService, Service, Appointment,ServiceForm
import hashlib


@login.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def auth_user(username, password):
    password_hash = hashlib.md5(password.strip().encode('utf-8')).hexdigest()
    return User.query.filter_by(username=username.strip(), password=password_hash).first()


@app.route('/')
def index():
    return render_template('index.html')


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

        new_user = User(name=name,username=username,password=hashlib.md5(password.encode()).hexdigest(), role=UserRole.CUSTOMER)
        db.session.add(new_user)
        db.session.commit()
        return redirect('/login')

    return render_template('register.html')


@app.route('/logout')
@login_required
def logout_my_user():
    logout_user()
    return redirect('/login')


@app.route('/appointments/create', methods=['GET', 'POST'])
@login_required
def create_appointment():
    staffs = dao.get_all_staffs()
    services = dao.get_all_services()

    if request.method == 'POST':
        time_str = request.form.get('time')
        service_ids = request.form.getlist('service_ids[]')
        thoi_gian = datetime.strptime(time_str, '%Y-%m-%dT%H:%M')

        if current_user.role == UserRole.CUSTOMER:
            customer_id = current_user.id
            customer_name = None
        else:
            customer_id = None
            customer_name = request.form.get('customer_name')
        if current_user.role == UserRole.CUSTOMER:
            staff_id = None
        else:
            staff_id_raw = request.form.get('staff_id')

            if not staff_id_raw:
                return render_template('create_appointment.html', err_msg="Chọn nhân viên!", staffs=staffs,
                                       services=services)
            staff_id = int(staff_id_raw)

            if dao.count_appoinment_by_employee(staff_id, thoi_gian) >= 5:
                return render_template('create_appointment.html', err_msg="Nhân viên đã đủ 5 khách/ngày", staffs=staffs,
                                       services=services)

            if dao.check_duplicate_time(staff_id, thoi_gian):
                return render_template('create_appointment.html', err_msg="Trùng giờ", staffs=staffs, services=services)

        # Tạo appointment
        appointment = dao.create_appointment(
            customer_id=customer_id,
            staff_id=staff_id,
            thoi_gian=thoi_gian,
            trang_thai="đã xác nhận",
            customer_name=customer_name
        )
        db.session.add(appointment)
        db.session.flush()

        for sid in service_ids:
            aps = AppointmentService(
                appointment_id=appointment.id,
                service_id=int(sid)
            )
            db.session.add(aps)

        db.session.commit()
        return redirect('/')

    return render_template('create_appointment.html', staffs=staffs, services=services)


@app.route('/appointments')
@login_required
def view_appointments():

    staffs = []
    if current_user.role in [UserRole.STAFF, UserRole.ADMIN]:
        appointments = Appointment.query.all()
        staffs = User.query.filter(User.role == UserRole.STAFF).all()
    else:
        appointments = Appointment.query.filter_by(customer_id=current_user.id).all()

    return render_template('appointments.html', appointments=appointments,staffs=staffs)


@app.route('/appointments/<appointment_id>/update', methods=['POST'])
@login_required
def update_appointment_status(appointment_id):
    appointments = Appointment.query.get(appointment_id)
    staff_id = request.form.get('staff_id')
    new_status = request.form.get('trang_thai')
    appointments.trang_thai = new_status

    appointments.staff_id = int(staff_id) if staff_id else None
    db.session.commit()

    return redirect(url_for('view_appointments'))

@app.route('/appointments/<int:appointment_id>/service-form', methods=['GET', 'POST'])
@login_required
def create_service_form(appointment_id):
    appointment = Appointment.query.get(appointment_id)

    if current_user.role not in [UserRole.STAFF, UserRole.ADMIN]:
        return redirect('/')

    if request.method == 'POST':
        duration = request.form.get('duration')
        ghi_chu = request.form.get('ghi_chu')

        service_form = ServiceForm(duration=duration, ghi_chu=ghi_chu, appointment_id=appointment.id )
        db.session.add(service_form)

        # cập nhật trạng thái lịch hẹn
        appointment.trang_thai = 'hoàn thành'
        db.session.commit()
        return redirect(url_for('view_appointments'))

    return render_template('service.html',appointment=appointment)


@app.route('/appointments/<int:appointment_id>/service-form/view')
@login_required
def view_service_form(appointment_id):
    appointment = Appointment.query.get(appointment_id)
    service_form = ServiceForm.query.filter_by(appointment_id=appointment.id).first()
    services = []
    if appointment.services:
        for aps in appointment.services:
            if aps.service:
                services.append({
                    "ten_dich_vu": aps.service.ten_dich_vu,
                    "gia": aps.service.gia,
                    "duration": service_form.duration if service_form else "Chưa có",
                    "ghi_chu": service_form.ghi_chu if service_form else ""
                })

    if not services:
        return "Phiếu dịch vụ trống",

    return render_template('view_serviceform.html',appointment=appointment,services=services,service_form=service_form)
