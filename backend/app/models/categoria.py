from app.models import db
from app.models.basemodel import BaseModel

class Categoria(BaseModel):
    
  __tablename__= 'categorias'
  nombre = db.Column(db.String(50), nullable=False, unique=True)
  imagen = db.Column(db.String(255), nullable=True)
  productos = db.relationship('Producto', back_populates='categorias')
    
  def to_dict(self, incluye_productos = True):
    data = super().to_dict()
    data.update(
      {
        'id':self.id,
        'nombre':self.nombre,
        'imagen':self.imagen
      })
    if incluye_productos:
      data.update({'productos':[producto.to_dict(incluye_categoria = False) for producto in self.productos]})
    return data