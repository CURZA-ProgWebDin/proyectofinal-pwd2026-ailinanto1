from app.models.basemodel import BaseModel
from app.models import db

class Rol(BaseModel):
    __tablename__="roles"
    nombre = db.Column(db.String(20), unique = True, nullable=False)
    usuarios = db.relationship('Usuario', back_populates='rol')
        
    def to_dict(self):
        data = super().to_dict()
        data.update(
            {
                'id': self.id,
                'nombre': self.nombre
            }
        )
        return data
    