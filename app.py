from flask import Flask,request,jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_restful import Api,Resource
from config import Development
app=Flask(__name__)
db=SQLAlchemy(app)
api=Api(app)

app.config.from_object(Development)

class Students(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    roll_no=db.Column(db.Integer,unique=True)
    name=db.Column(db.String(100),nullable=True)
    phone=db.Column(db.String(10),nullable=True)
    email=db.Column(db.String(50),nullable=True)
    class_name=db.Column(db.String(25),nullable=True)

with app.app_context():
    db.create_all()

class students_details(Resource):
    def get(self):
        data=Students.query.all()
        output=[]
        for i in data:
            output.append({"roll_no":i.roll_no,
                         "name":i.name,
                         "phone":i.phone,
                         "email":i.email,
                         "class_name":i.class_name})
        
        return jsonify({"students":output}),200
    def post(self):
        data=request.get_json()
        roll_no=data["roll_no"]
        name=data["name"]
        phone=data["phone"]
        email=data["email"]
        class_name=data["class_name"]
        rec=Students.query.filter_by(roll_no=roll_no).firts()
        if not rec:
            return jsonify({"message":"data alredy exists"})
        else:
            inserting_data=Students(roll_no=roll_no,name=name,phone=phone,email=email,class_name=class_name)
            db.session.add(inserting_data)
            db.session.commit()
            return jsonify({"message":"Record Inserted Successfully"}),200
    def delete(self):
        data=request.get_json( )
        roll_no=data["roll_no"]
        deleting_data=Students.query.filter_by(roll_no=roll_no).first()
        if not deleting_data:
            return jsonify({"message":"Data Not Found"}),404
        else:
            db.session.delete(deleting_data)
            db.session.commit()
            return jsonify({"message":"Record Deleted Scucessfully"}),200
    def put(self):
        data=request.get_json( )
        roll_no=data["roll_no"]
        stud_rec=Students.query.filter_by(roll_no=roll_no).first()
        if not stud_rec:
            return jsonify({"message":"data not found"}),404
        else:
            stud_rec.name=data["name"]
            stud_rec.phone=data["phone"]
            stud_rec.email=data["email"]
            stud_rec.class_name=data["class_name"]
            db.session.commit()
            return jsonify({"message":"Record updated Successfully"}),200


        
api.add_resource(students_details,'/student')
if __name__=="__main__":
    app.run()
    





