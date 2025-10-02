from app import db

class Teachers(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    roll_no=db.Column(db.Integer,unique=True,nullable=True)
    name=db.Column(db.String(100),nullable=True)
    phone=db.Column(db.String(10),nullable=True)
    email=db.Column(db.String(50),nullable=True)
    class_name=db.Column(db.String(25),nullable=True)
    password=db.Column(db.String(100),nullable=True)

class Students(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    roll_no=db.Column(db.Integer,unique=True,nullable=True)
    name=db.Column(db.String(100),nullable=True)
    phone=db.Column(db.String(10),nullable=True)
    email=db.Column(db.String(50),nullable=True)
    class_name=db.Column(db.String(25),nullable=True)

