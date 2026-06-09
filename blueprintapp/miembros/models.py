from blueprintapp.app import db
from flask_login import UserMixin

class Miembro(db.Model, UserMixin):
    __tablename__ = "miembros"
    
    id = db.Column(db.Integer,primary_key=True)
    nombre = db.Column(db.String,nullable=False)
    email = db.Column(db.String,nullable=False)
    password = db.Column(db.String(200), nullable=True)

    def __repr__(self):
        return f"<MIEMBRO: {self.nombre} - {self.email}>"
    pass