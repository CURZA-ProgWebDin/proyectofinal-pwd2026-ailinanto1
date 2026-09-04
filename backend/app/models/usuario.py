from app.models.basemodel import BaseModel
from app.models import db
from werkzeug.security import generate_password_hash, check_password_hash

class Usuario(BaseModel):
    
    __tablename__= 'usuarios'
    nombre_usuario = db.Column(db.String(50), nullable=False)
    dni = db.Column(db.Integer, nullable=False, unique=True)
    email = db.Column(db.String(50), nullable=False, unique=True)
    contrasenia = db.Column(db.String(255), nullable=False)
    telefono = db.Column(db.String(20), nullable=False, unique=True)
    rol_id = db.Column(db.Integer, db.ForeignKey('roles.id'), nullable=False)
    pedidos = db.relationship('Pedido', back_populates='usuario')
    rol = db.relationship('Rol', back_populates='usuarios')
    favoritos = db.relationship('Favoritos', back_populates='usuario')
    reseñas = db.relationship('Reseña', back_populates='usuario')
    
    def to_dict(self, incluye_rol = True, incluye_pedidos = True, incluye_favoritos = True, incluye_reseñas = True):
      data = super().to_dict()
      data.update(
        {
          'id': self.id,
          'nombre_usuario':self.nombre_usuario,
          'dni':self.dni,
          'email':self.email,
          'telefono':self.telefono,
          'rol': self.rol.nombre if self.rol else None
        }
      )
      if incluye_pedidos:
        data['pedidos'] = [pedido.to_dict(incluye_usuario=False) for pedido in self.pedidos]
      if incluye_favoritos:
        data['favoritos'] = [favorito.to_dict(incluye_usuario=False) for favorito in self.favoritos]      
      if incluye_reseñas:
        data['reseñas'] = [reseña.to_dict(incluye_usuario=False) for reseña in self.reseñas]
      return data
        
    def validate_password(self, contrasenia:str) -> bool:
      return check_password_hash(self.contrasenia, contrasenia)
    
    def generate_contrasenia(self, contrasenia:str):
      self.contrasenia = generate_password_hash(contrasenia)