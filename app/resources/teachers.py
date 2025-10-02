from flask import jsonify, request
from flask_restful import Resource
from app.models import Teachers
from app import db

class Teachers_details(Resource):
    def get(self):
        data = Teachers.query.all()
        output = []
        for i in data:
            output.append({
                "roll_no": i.roll_no,
                "name": i.name,
                "phone": i.phone,
                "email": i.email,
                "class_name": i.class_name
            })
        return jsonify({"teachers": output}), 200

    def post(self):
        data = request.get_json()
        required_fields = ["roll_no", "name", "phone", "email", "class_name"]

        if not data or not all(field in data for field in required_fields):
            return jsonify({"message": "Missing required fields"}), 400

        roll_no = data["roll_no"]

        rec = Teachers.query.filter_by(roll_no=roll_no).first()
        if rec:
            return jsonify({"message": "Data already exists"}), 409
        else:
            inserting_data = Teachers(
                roll_no=roll_no,
                name=data["name"],
                phone=data["phone"],
                email=data["email"],
                class_name=data["class_name"]
            )
            db.session.add(inserting_data)
            db.session.commit()
            return jsonify({"message": "Record Inserted Successfully"}), 200

    def delete(self):
        data = request.get_json()
        if not data or "roll_no" not in data:
            return jsonify({"message": "roll_no is required"}), 400

        roll_no = data["roll_no"]
        deleting_data = Teachers.query.filter_by(roll_no=roll_no).first()
        if not deleting_data:
            return jsonify({"message": "Data Not Found"}), 404
        else:
            db.session.delete(deleting_data)
            db.session.commit()
            return jsonify({"message": "Record Deleted Successfully"}), 200

    def put(self):
        data = request.get_json()
        if not data or "roll_no" not in data:
            return jsonify({"message": "roll_no is required"}), 400

        roll_no = data["roll_no"]
        tec_rec = Teachers.query.filter_by(roll_no=roll_no).first()
        if not tec_rec:
            return jsonify({"message": "Data Not Found"}), 404
        else:
            tec_rec.name = data.get("name", tec_rec.name)
            tec_rec.phone = data.get("phone", tec_rec.phone)
            tec_rec.email = data.get("email", tec_rec.email)
            tec_rec.class_name = data.get("class_name", tec_rec.class_name)
            db.session.commit()
            return jsonify({"message": "Record Updated Successfully"}), 200
