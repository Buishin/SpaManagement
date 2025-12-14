from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_babel import Babel
from urllib.parse import quote

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = (
    'mysql+pymysql://root:%s@localhost/spa?charset=utf8mb4'
    % quote('ADSH@76ad')
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'secret123'

db = SQLAlchemy(app=app)
login = LoginManager()
login.init_app(app)
babel = Babel(app=app)
