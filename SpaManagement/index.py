from SpaManagement import app, login,controllers,db
from SpaManagement.models import User

app.add_url_rule('/', 'index', controllers.index)
app.add_url_rule('/login', 'login-user', controllers.login_my_user, methods=['get', 'post'])
app.add_url_rule('/register', 'register', controllers.register_user, methods=['get', 'post'])
app.add_url_rule('/logout', 'logout', controllers.logout_my_user)
app.add_url_rule('/appointments/create','create_appointment',controllers.create_appointment,methods=['GET', 'POST'])
app.add_url_rule('/appointments','viewAppointment',controllers.view_appointments)

@login.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


if __name__ == '__main__':
    app.run(debug=True)


