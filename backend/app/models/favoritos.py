from app.models import db
from app.models.basemodel import BaseModel

class Favoritos(BaseModel):
    
    __tablename__= 'favoritos'
    descripcion = db.Column(db.String, nullable = True)
    id_productos = db.Column(db.Integer, db.ForeignKey('productos.id'), nullable=False)
    id_usuarios = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    productos = db.relationship('Producto', back_populates='favoritos')
    usuario = db.relationship('Usuario', back_populates='favoritos')
    
    def to_dict(self, incluye_producto = True, incluye_usuario = False):
      data = super().to_dict()
      data.update(
        {
          'id':self.id,
          'descripcion':self.descripcion, 
          'id_productos':self.productos.id,
          'id_usuarios':self.usuario.id
        }
      )
    
      if incluye_producto and self.productos:
        data.update({
          'producto': self.productos.to_dict(incluye_favoritos=False)
        })
      if incluye_usuario and self.usuario:
        data.update({
          'usuario': self.usuario.to_dict(
            incluye_pedidos=False, 
            incluye_favoritos=False, 
            incluye_reseñas=False
          )
        })
      return data