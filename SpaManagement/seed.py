from SpaManagement import app, db
from SpaManagement.models import User, UserRole,Service,Regulation
import hashlib

def seed_data():
    if not User.query.filter_by(username='admin').first():
        admin = User(
            name='Admin',
            username='admin',
            password=hashlib.md5('123456'.encode()).hexdigest(),
            role=UserRole.ADMIN
        )
        db.session.add(admin)


    staffs = [
        ('Nguyễn Văn A', 'staff01'),
        ('Trần Văn B', 'staff02'),
        ('Lê Văn C', 'staff03'),
        ('Phạm Văn D', 'staff04'),
        ('Hoàng Văn E', 'staff05'),
        ('Đỗ Văn F', 'staff06'),
    ]

    for name, username in staffs:
        if not User.query.filter_by(username=username).first():
            staff = User(
                name=name,
                username=username,
                password=hashlib.md5('123456'.encode()).hexdigest(),
                role=UserRole.STAFF
            )
            db.session.add(staff)

    services = [
        ('Massage Body', 300000, 'Massage thư giãn toàn thân'),
        ('Chăm sóc da mặt', 250000, 'Làm sạch và dưỡng da'),
        ('Gội đầu dưỡng sinh', 150000, 'Thư giãn da đầu'),
        ('Tẩy tế bào chết', 200000, 'Làm sạch da toàn thân'),
        ('Xông hơi thảo dược', 180000, 'Giải độc cơ thể')
    ]

    for ten, gia, mo_ta in services:
        if not Service.query.filter_by(ten_dich_vu=ten).first():
            service = Service(
                ten_dich_vu=ten,
                gia=gia,
                mo_ta=mo_ta
            )
            db.session.add(service)

    if not Regulation.query.first():
        rule = Regulation(
            max_khach_moi_nv=5,
            giam_gia_mac_dinh=0.0,
            vat_mac_dinh=0.1
        )
        db.session.add(rule)

    db.session.commit()
    print(" Seed data thành công!")

if __name__ == '__main__':
    with app.app_context():
        seed_data()
