# database_schema.py
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_restful import Api
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
api = Api(app)

class UserModel(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    current_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    number = db.Column(db.String(15), nullable=False)
    gmail = db.Column(db.String(120), unique=True, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    disease = db.Column(db.String(50), nullable=False)

    heart_disease_records = db.relationship('HeartDiseaseModel', backref='user', lazy=True)
    lung_infection_records = db.relationship('LungInfectionModel', backref='user', lazy=True)
    hypertension_records = db.relationship('HypertensionModel', backref='user', lazy=True)
    billings = db.relationship('BillingModel', backref='user', lazy=True) 

    def __repr__(self):
        return f"User(name={self.name}, gmail={self.gmail}, disease={self.disease})"

class HeartDiseaseModel(db.Model):
    __tablename__ = 'heart_disease'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    test_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    number = db.Column(db.String(15), nullable=False)
    gmail = db.Column(db.String(120), nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    result = db.Column(db.String(200), nullable=True)

    def __repr__(self):
        return f"Heart Disease(name={self.name}, result={self.result})"

class LungInfectionModel(db.Model):
    __tablename__ = 'lung_infection'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    test_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    number = db.Column(db.String(15), nullable=False)
    gmail = db.Column(db.String(120), nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    result = db.Column(db.String(200), nullable=True)  

    def __repr__(self):
        return f"Lung Infection(name={self.name}, result={self.result})"

class HypertensionModel(db.Model):
    __tablename__ = 'hypertension'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    test_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    number = db.Column(db.String(15), nullable=False)
    gmail = db.Column(db.String(120), nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    systolic = db.Column(db.Integer, nullable=True)
    diastolic = db.Column(db.Integer, nullable=True)

    def __repr__(self):
        return f"Hypertension(name={self.name}, systolic={self.systolic}, diastolic={self.diastolic})"

class BillingModel(db.Model):
    __tablename__ = 'billing'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    joined_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    disease = db.Column(db.String(50), nullable=False)
    discharge_date = db.Column(db.DateTime, nullable=True)
    amount = db.Column(db.Float, nullable=False)

    def __repr__(self):
        return f"Billing(name={self.name}, disease={self.disease}, amount={self.amount})"

with app.app_context():
    db.create_all()