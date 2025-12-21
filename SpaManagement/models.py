from SpaManagement import db, app
from enum import Enum
from datetime import datetime
from flask_login import UserMixin
import hashlib


class UserRole(Enum):
    CUSTOMER = 1
    STAFF = 2
    ADMIN = 3


class BaseModel(db.Model):
    __abstract__ = True
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)


class User(BaseModel, UserMixin):
    __tablename__ = 'user'
    extend_existing = True

    name = db.Column(db.String(100), nullable=False)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.Enum(UserRole), nullable=False)
    active = db.Column(db.Boolean, default=True)


class Service(BaseModel):
    __tablename__ = 'service'

    ten_dich_vu = db.Column(db.String(100), nullable=False)
    gia = db.Column(db.Float, nullable=False)
    mo_ta = db.Column(db.String(255))


class Appointment(BaseModel):  # lich hen
    __tablename__ = 'appointment'

    thoi_gian = db.Column(db.DateTime, nullable=False)
    trang_thai = db.Column(db.String(50), default='Chờ xử lý')

    customer_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    customer_name = db.Column(db.String(100))
    staff_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)

    customer = db.relationship('User', foreign_keys=[customer_id], backref='appointments_as_customer')
    staff = db.relationship('User', foreign_keys=[staff_id], backref='appointments_as_staff')

    services = db.relationship('AppointmentService', backref='appointment', lazy=True)
class AppointmentService(BaseModel):
    __tablename__ = 'appointment_service'

    appointment_id = db.Column(
        db.Integer,
        db.ForeignKey('appointment.id'),
        nullable=False
    )

    service_id = db.Column(
        db.Integer,
        db.ForeignKey('service.id'),
        nullable=False
    )
    service = db.relationship('Service')
class ServiceForm(BaseModel):
    __tablename__ = 'service_form'

    duration = db.Column(db.String(50), nullable=False)
    ghi_chu = db.Column(db.String(255))
    appointment_id = db.Column(db.Integer, db.ForeignKey('appointment.id'), nullable=False)


class Invoice(BaseModel):  # hoadon
    __tablename__ = 'invoice'

    vat = db.Column(db.Float, nullable=False)
    tong_tien = db.Column(db.Float, nullable=False)
    giam_gia =db.Column(db.Float, nullable=False)
    service_form_id = db.Column(db.Integer, db.ForeignKey('service_form.id'), nullable=False)


class Regulation(BaseModel):
    __tablename__ = 'regulation'

    max_khach_moi_nv = db.Column(db.Integer)
    giam_gia_mac_dinh = db.Column(db.Float)
    vat_mac_dinh = db.Column(db.Float)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)