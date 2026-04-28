from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']  = 'sqlite:///data.db'

db = SQLAlchemy(app)

class Talabalar(db.Model):
    __tablename__ = 'talabalar_jadvali'
    id = db.Column(db.Integer, primary_key=True)
    ism = db.Column(db.String(100))
    familiya = db.Column(db.String(100))
    yosh = db.Column(db.Integer)
    kurs = db.Column(db.Integer)

class Fanlar(db.Model):
    __tablename__ = 'fanlar_jadvali'
    id = db.Column(db.Integer, primary_key=True)
    fan_nomi = db.Column(db.String(100))
    oqituvchi = db.Column(db.String(100))
    kredit = db.Column(db.Integer)

class Buyurtmalar(db.Model):
    __tablename__ = 'buyurtmalar_jadvali'
    id = db.Column(db.Integer, primary_key=True)
    mijoz_ismi = db.Column(db.String(50))
    mahsulot = db.Column(db.String(100))
    narx = db.Column(db.Integer)
    sana = db.Column(db.DateTime, default = datetime.now)

class Kitoblar(db.Model):
    __tablkename__ = 'fanlar_jadvali'
    id = db.Column(db.Integer, primary_key=True)
    kitob_nomi = db.Column(db.String(100))
    muallif = db.Column(db.String(100))
    yil = db.Column(db.Integer)
    sahifa = db.Column(db.Integer)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
