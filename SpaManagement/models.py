
from SpaManagement import db , app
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


class Appointment(BaseModel):
    __tablename__ = 'appointment'

    thoi_gian = db.Column(db.DateTime, nullable=False)
    trang_thai = db.Column(db.String(50), default='Chờ xử lý')

    customer_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    staff_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)


class ServiceForm(BaseModel):
    __tablename__ = 'service_form'

    ghi_chu = db.Column(db.String(255))
    phan_hoi = db.Column(db.String(255))

    appointment_id = db.Column(db.Integer, db.ForeignKey('appointment.id'), nullable=False)


class Invoice(BaseModel):
    __tablename__ = 'invoice'

    gia_mua = db.Column(db.Float, nullable=False)
    vat = db.Column(db.Float, nullable=False)
    tong_tien = db.Column(db.Float, nullable=False)
    ngay_lap = db.Column(db.DateTime, default=datetime.now)

    service_form_id = db.Column(db.Integer, db.ForeignKey('service_form.id'), nullable=False)


class Regulation(BaseModel):
    __tablename__ = 'regulation'

    max_khach_moi_nv = db.Column(db.Integer)
    giam_gia_mac_dinh = db.Column(db.Float)
    vat_mac_dinh = db.Column(db.Float)


# if __name__ == '__main__':
#     with app.app_context():
#         db.create_all()
#
#         if not User.query.first():
#             admin = User(
#                 name='Admin',
#                 username='admin',
#                 password=hashlib.md5('123456'.encode()).hexdigest(),
#                 role=UserRole.ADMIN
#             )
#
#             staff = User(
#                 name='Nguyễn Hồng',
#                 username='staff01',
#                 password=hashlib.md5('123456'.encode()).hexdigest(),
#                 role=UserRole.STAFF
#             )
#
#             customer = User(
#                 name='Trần Thu Hằng',
#                 username='customer01',
#                 password=hashlib.md5('123456'.encode()).hexdigest(),
#                 role=UserRole.CUSTOMER
#             )
#
#             rule = Regulation()
#
#             db.session.add_all([admin, staff, customer, rule])
#             db.session.commit()
