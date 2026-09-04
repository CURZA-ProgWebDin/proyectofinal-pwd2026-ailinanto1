from app.models import db
from app.models.basemodel import BaseModel

class Reseña(BaseModel):
    
    __tablename__= 'reseñas'
    estrellas = db.Column(db.Integer, nullable=True)
    comentario = db.Column(db.String(255), nullable=False)
    imagen = db.Column(db.String(255), nullable=True)    
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    usuario = db.relationship('Usuario', back_populates='reseñas')
    
    def to_dict(self, incluye_usuario = True):
        data = super().to_dict()
        data.update(
            {
                'id':self.id,
                'estrellas':self.estrellas,
                'comentario':self.comentario,
                'imagen':self.imagen,
                'id_usuario':self.id_usuario
            }
        )

        if incluye_usuario and self.usuario:
            data.update({
                'usuario': self.usuario.to_dict(
                    incluye_pedidos=False, 
                    incluye_favoritos=False, 
                    incluye_reseñas=False
                )
            })
        return data