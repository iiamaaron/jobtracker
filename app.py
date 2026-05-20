from flask import Flask, render_template
from dotenv import load_dotenv
from extensions import db, jwt
import os

import models
from models import UserTable, ApplicationTable
# from routes import api
# from routes import applications
# from routes import auth

load_dotenv()

app = Flask(__name__)

#Configuration of database
database_url = os.getenv('DATABASE_URL', 'sqlite:///jobtracker.db')
if database_url.startswith('postgres://'):
    database_url = database_url.replace('postgres://', 'postgresql://', 1)


#Configuring JWT and Secret key
app.config['SQLALCHEMY_DATABASE_URI'] = database_url
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY')
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

#Initialisation of db and jwt
db  .init_app(app)
jwt.init_app(app)


@app.route('/')
def index():
    return render_template('dashboard.html')

# Register blueprints



with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)