import hashlib

from SpaManagement.models import User, Appointment, db, UserRole, Service


def get_user_by_id(user_id):
    return User.query.get(user_id)


def get_all_services():
    return Service.query.all()


def get_all_staffs():
    return User.query.filter(User.role == UserRole.STAFF, User.active == True).all()


def auth_user(username, password):
    password = str(hashlib.md5(password.strip().encode('utf-8')).hexdigest())

    return User.query.filter(User.username.__eq__(username.strip()),
                             User.password.__eq__(password)).first()


def count_appoinment_by_employee(staff_id, thoi_gian):
    return Appointment.query.filter(
        Appointment.staff_id == staff_id,
        Appointment.thoi_gian == thoi_gian
    ).count()


def check_duplicate_time(staff_id, thoi_gian):
    return Appointment.query.filter(
        Appointment.staff_id == staff_id,
        Appointment.thoi_gian == thoi_gian
    ).first() is not None


def create_appointment(customer_id, staff_id, thoi_gian,trang_thai,customer_name):
    appointment = Appointment(
        customer_id=customer_id,
        staff_id=staff_id,
        thoi_gian=thoi_gian,
        trang_thai="đã xác nhận",
        customer_name=customer_name
    )


def get_all_appointments():
    return Appointment.query.order_by(
        Appointment.thoi_gian.desc()
    ).all()


def update_appointment_status(appointment_id, status):
    appointment = Appointment.query.get(appointment_id)
    if appointment:
        appointment.trang_thai = status
        db.session.commit()

    return appointment
