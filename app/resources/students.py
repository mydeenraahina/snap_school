from flask import jsonify,request
from flask_restful import Resource
from app.models import Students
from app import db


class Students_details(Resource):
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
        rec=Students.query.filter_by(roll_no=roll_no).first()
        if rec:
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


        