# app.py
from flask import Flask
from flask_restful import Resource, Api, reqparse, fields, marshal_with, abort
from datetime import datetime
from database_schema import app, db, api, UserModel, HeartDiseaseModel, LungInfectionModel, HypertensionModel, BillingModel

# --- Field Definitions for Serialization ---
user_fields = {
    "id": fields.Integer,
    "current_date": fields.DateTime,
    "name": fields.String,
    "age": fields.Integer,
    "number": fields.String,
    "gmail": fields.String,
    "gender": fields.String,
    "disease": fields.String
}

heart_disease_fields = {
    "id": fields.Integer,
    "user_id": fields.Integer,
    "test_date": fields.DateTime,
    "name": fields.String,
    "age": fields.Integer,
    "number": fields.String,
    "gmail": fields.String,
    "gender": fields.String,
    "result": fields.String
}

lung_infection_fields = {
    "id": fields.Integer,
    "user_id": fields.Integer,
    "test_date": fields.DateTime,
    "name": fields.String,
    "age": fields.Integer,
    "number": fields.String,
    "gmail": fields.String,
    "gender": fields.String,
    "result": fields.String
}

hypertension_fields = {
    "id": fields.Integer,
    "user_id": fields.Integer,
    "test_date": fields.DateTime,
    "name": fields.String,
    "age": fields.Integer,
    "number": fields.String,
    "gmail": fields.String,
    "gender": fields.String,
    "systolic": fields.Integer,
    "diastolic": fields.Integer
}

billing_fields = {
    "id": fields.Integer,
    "user_id": fields.Integer,
    "joined_date": fields.DateTime,
    "name": fields.String,
    "disease": fields.String,
    "discharge_date": fields.DateTime,
    "amount": fields.Float
}

# --- Request Parsers ---
user_args = reqparse.RequestParser()
user_args.add_argument("name", type=str, required=True, help="Name is required!")
user_args.add_argument("age", type=int, required=True, help="Age is required!")
user_args.add_argument("number", type=str, required=True, help="Number is required!")
user_args.add_argument("gmail", type=str, required=True, help="Email is required!")
user_args.add_argument("gender", type=str, required=True, help="Gender is required!")
user_args.add_argument("disease", type=str, required=True, help="Disease is required!")

heart_disease_args = reqparse.RequestParser()
heart_disease_args.add_argument("user_id", type=int, required=True, help="User ID is required!")
heart_disease_args.add_argument("name", type=str, required=True, help="Name is required!")
heart_disease_args.add_argument("age", type=int, required=True, help="Age is required!")
heart_disease_args.add_argument("number", type=str, required=True, help="Number is required!")
heart_disease_args.add_argument("gmail", type=str, required=True, help="Email is required!")
heart_disease_args.add_argument("gender", type=str, required=True, help="Gender is required!")
heart_disease_args.add_argument("result", type=str, required=False)

lung_infection_args = reqparse.RequestParser()
lung_infection_args.add_argument("user_id", type=int, required=True, help="User ID is required!")
lung_infection_args.add_argument("name", type=str, required=True, help="Name is required!")
lung_infection_args.add_argument("age", type=int, required=True, help="Age is required!")
lung_infection_args.add_argument("number", type=str, required=True, help="Number is required!")
lung_infection_args.add_argument("gmail", type=str, required=True, help="Email is required!")
lung_infection_args.add_argument("gender", type=str, required=True, help="Gender is required!")
lung_infection_args.add_argument("result", type=str, required=False)

hypertension_args = reqparse.RequestParser()
hypertension_args.add_argument("user_id", type=int, required=True, help="User ID is required!")
hypertension_args.add_argument("name", type=str, required=True, help="Name is required!")
hypertension_args.add_argument("age", type=int, required=True, help="Age is required!")
hypertension_args.add_argument("number", type=str, required=True, help="Number is required!")
hypertension_args.add_argument("gmail", type=str, required=True, help="Email is required!")
hypertension_args.add_argument("gender", type=str, required=True, help="Gender is required!")
hypertension_args.add_argument("systolic", type=int, required=False)
hypertension_args.add_argument("diastolic", type=int, required=False)

billing_args = reqparse.RequestParser()
billing_args.add_argument("user_id", type=int, required=True, help="User ID is required!")
billing_args.add_argument("name", type=str, required=True, help="Name is required!")
billing_args.add_argument("disease", type=str, required=True, help="Disease is required!")
billing_args.add_argument("discharge_date", type=str, required=False)  # Accepts ISO format date
billing_args.add_argument("amount", type=float, required=True, help="Amount is required!")

# --- Resources ---
class Users(Resource):
    @marshal_with(user_fields)
    def get(self):
        users = UserModel.query.all()
        return users

    @marshal_with(user_fields)
    def post(self):
        args = user_args.parse_args()
        user = UserModel(
            name=args['name'],
            age=args['age'],
            number=args['number'],
            gmail=args['gmail'],
            gender=args['gender'],
            disease=args['disease']
        )
        db.session.add(user)
        db.session.commit()
        users = UserModel.query.all()
        return users, 201

class User(Resource):
    @marshal_with(user_fields)
    def get(self, id):
        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")
        return user

    @marshal_with(user_fields)
    def patch(self, id):
        args = user_args.parse_args()
        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")
        user.name = args['name']
        user.age = args['age']
        user.number = args['number']
        user.gmail = args['gmail']
        user.gender = args['gender']
        user.disease = args['disease']
        db.session.commit()
        return user

    @marshal_with(user_fields)
    def delete(self, id):
        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")
        db.session.delete(user)
        db.session.commit()
        users = UserModel.query.all()
        return users

class HeartDiseases(Resource):
    @marshal_with(heart_disease_fields)
    def get(self):
        records = HeartDiseaseModel.query.all()
        return records

    @marshal_with(heart_disease_fields)
    def post(self):
        args = heart_disease_args.parse_args()
        user = UserModel.query.filter_by(id=args['user_id']).first()
        if not user:
            abort(404, message="User not found")
        record = HeartDiseaseModel(
            user_id=args['user_id'],
            name=args['name'],
            age=args['age'],
            number=args['number'],
            gmail=args['gmail'],
            gender=args['gender'],
            result=args['result']
        )
        db.session.add(record)
        db.session.commit()
        records = HeartDiseaseModel.query.all()
        return records, 201

class HeartDisease(Resource):
    @marshal_with(heart_disease_fields)
    def get(self, id):
        record = HeartDiseaseModel.query.filter_by(id=id).first()
        if not record:
            abort(404, message="Heart Disease record not found")
        return record

    @marshal_with(heart_disease_fields)
    def patch(self, id):
        args = heart_disease_args.parse_args()
        user = UserModel.query.filter_by(id=args['user_id']).first()
        if not user:
            abort(404, message="User not found")
        record = HeartDiseaseModel.query.filter_by(id=id).first()
        if not record:
            abort(404, message="Heart Disease record not found")
        record.user_id = args['user_id']
        record.name = args['name']
        record.age = args['age']
        record.number = args['number']
        record.gmail = args['gmail']
        record.gender = args['gender']
        record.result = args['result']
        db.session.commit()
        return record

    @marshal_with(heart_disease_fields)
    def delete(self, id):
        record = HeartDiseaseModel.query.filter_by(id=id).first()
        if not record:
            abort(404, message="Heart Disease record not found")
        db.session.delete(record)
        db.session.commit()
        records = HeartDiseaseModel.query.all()
        return records

class LungInfections(Resource):
    @marshal_with(lung_infection_fields)
    def get(self):
        records = LungInfectionModel.query.all()
        return records

    @marshal_with(lung_infection_fields)
    def post(self):
        args = lung_infection_args.parse_args()
        user = UserModel.query.filter_by(id=args['user_id']).first()
        if not user:
            abort(404, message="User not found")
        record = LungInfectionModel(
            user_id=args['user_id'],
            name=args['name'],
            age=args['age'],
            number=args['number'],
            gmail=args['gmail'],
            gender=args['gender'],
            result=args['result']
        )
        db.session.add(record)
        db.session.commit()
        records = LungInfectionModel.query.all()
        return records, 201

class LungInfection(Resource):
    @marshal_with(lung_infection_fields)
    def get(self, id):
        record = LungInfectionModel.query.filter_by(id=id).first()
        if not record:
            abort(404, message="Lung Infection record not found")
        return record

    @marshal_with(lung_infection_fields)
    def patch(self, id):
        args = lung_infection_args.parse_args()
        user = UserModel.query.filter_by(id=args['user_id']).first()
        if not user:
            abort(404, message="User not found")
        record = LungInfectionModel.query.filter_by(id=id).first()
        if not record:
            abort(404, message="Lung Infection record not found")
        record.user_id = args['user_id']
        record.name = args['name']
        record.age = args['age']
        record.number = args['number']
        record.gmail = args['gmail']
        record.gender = args['gender']
        record.result = args['result']
        db.session.commit()
        return record

    @marshal_with(lung_infection_fields)
    def delete(self, id):
        record = LungInfectionModel.query.filter_by(id=id).first()
        if not record:
            abort(404, message="Lung Infection record not found")
        db.session.delete(record)
        db.session.commit()
        records = LungInfectionModel.query.all()
        return records

class Hypertensions(Resource):
    @marshal_with(hypertension_fields)
    def get(self):
        records = HypertensionModel.query.all()
        return records

    @marshal_with(hypertension_fields)
    def post(self):
        args = hypertension_args.parse_args()
        user = UserModel.query.filter_by(id=args['user_id']).first()
        if not user:
            abort(404, message="User not found")
        record = HypertensionModel(
            user_id=args['user_id'],
            name=args['name'],
            age=args['age'],
            number=args['number'],
            gmail=args['gmail'],
            gender=args['gender'],
            systolic=args['systolic'],
            diastolic=args['diastolic']
        )
        db.session.add(record)
        db.session.commit()
        records = HypertensionModel.query.all()
        return records, 201

class Hypertension(Resource):
    @marshal_with(hypertension_fields)
    def get(self, id):
        record = HypertensionModel.query.filter_by(id=id).first()
        if not record:
            abort(404, message="Hypertension record not found")
        return record

    @marshal_with(hypertension_fields)
    def patch(self, id):
        args = hypertension_args.parse_args()
        user = UserModel.query.filter_by(id=args['user_id']).first()
        if not user:
            abort(404, message="User not found")
        record = HypertensionModel.query.filter_by(id=id).first()
        if not record:
            abort(404, message="Hypertension record not found")
        record.user_id = args['user_id']
        record.name = args['name']
        record.age = args['age']
        record.number = args['number']
        record.gmail = args['gmail']
        record.gender = args['gender']
        record.systolic = args['systolic']
        record.diastolic = args['diastolic']
        db.session.commit()
        return record

    @marshal_with(hypertension_fields)
    def delete(self, id):
        record = HypertensionModel.query.filter_by(id=id).first()
        if not record:
            abort(404, message="Hypertension record not found")
        db.session.delete(record)
        db.session.commit()
        records = HypertensionModel.query.all()
        return records

class Billings(Resource):
    @marshal_with(billing_fields)
    def get(self):
        records = BillingModel.query.all()
        return records

    @marshal_with(billing_fields)
    def post(self):
        args = billing_args.parse_args()
        user = UserModel.query.filter_by(id=args['user_id']).first()
        if not user:
            abort(404, message="User not found")
        discharge_date = datetime.fromisoformat(args['discharge_date']) if args['discharge_date'] else None
        record = BillingModel(
            user_id=args['user_id'],
            name=args['name'],
            disease=args['disease'],
            discharge_date=discharge_date,
            amount=args['amount']
        )
        db.session.add(record)
        db.session.commit()
        records = BillingModel.query.all()
        return records, 201

class Billing(Resource):
    @marshal_with(billing_fields)
    def get(self, id):
        record = BillingModel.query.filter_by(id=id).first()
        if not record:
            abort(404, message="Billing record not found")
        return record

    @marshal_with(billing_fields)
    def patch(self, id):
        args = billing_args.parse_args()
        user = UserModel.query.filter_by(id=args['user_id']).first()
        if not user:
            abort(404, message="User not found")
        record = BillingModel.query.filter_by(id=id).first()
        if not record:
            abort(404, message="Billing record not found")
        record.user_id = args['user_id']
        record.name = args['name']
        record.disease = args['disease']
        record.discharge_date = datetime.fromisoformat(args['discharge_date']) if args['discharge_date'] else None
        record.amount = args['amount']
        db.session.commit()
        return record

    @marshal_with(billing_fields)
    def delete(self, id):
        record = BillingModel.query.filter_by(id=id).first()
        if not record:
            abort(404, message="Billing record not found")
        db.session.delete(record)
        db.session.commit()
        records = BillingModel.query.all()
        return records

# --- API Routes ---
api.add_resource(Users, '/api/users/')
api.add_resource(User, '/api/users/<int:id>')
api.add_resource(HeartDiseases, '/api/heart_diseases/')
api.add_resource(HeartDisease, '/api/heart_diseases/<int:id>')
api.add_resource(LungInfections, '/api/lung_infections/')
api.add_resource(LungInfection, '/api/lung_infections/<int:id>')
api.add_resource(Hypertensions, '/api/hypertensions/')
api.add_resource(Hypertension, '/api/hypertensions/<int:id>')
api.add_resource(Billings, '/api/billings/')
api.add_resource(Billing, '/api/billings/<int:id>')

if __name__ == "__main__":
    app.run(debug=True)