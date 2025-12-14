from SpaManagement import app, login  # Dùng app và login từ SpaManagement
from SpaManagement.models import User
from flask import render_template
import controllers


@login.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@app.route('/')
def index():
    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)




if __name__ == '__main__':
    app.run(debug=True)
