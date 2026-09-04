from app.models import db
from app.models.basemodel import BaseModel

class Producto(BaseModel):
    
  __tablename__= 'productos'
  nombre = db.Column(db.String(100),unique=True , nullable=False)
  precio = db.Column(db.Numeric(10,2), nullable=False)
  stock = db.Column(db.Integer, nullable=False, default=0)
  descripcion = db.Column(db.Text, nullable = False)
  imagen = db.Column(db.String(255), nullable=True)
  id_categoria = db.Column(db.Integer, db.ForeignKey('categorias.id'), nullable=False)
  categorias = db.relationship('Categoria', back_populates='productos')
  detalles = db.relationship('DetallePedido', back_populates='producto')
  favoritos = db.relationship('Favoritos', back_populates='productos')
    
  def to_dict(self, incluye_categoria = True, incluye_detalles = True, incluye_favoritos = True):
    data = super().to_dict()
    data.update(
      {
        'id':self.id,
        'nombre':self.nombre,
        'precio':float(self.precio),
        'stock':self.stock,
        'descripcion':self.descripcion,
        'imagen':self.imagen,
        'categoria_id':self.id_categoria
      }
    )
    if incluye_categoria:
      data.update({'categoria':self.categorias.to_dict(incluye_productos = False)})
    if incluye_detalles:
      data.update({'detalles': [detalle.to_dict(incluye_producto=False, incluye_pedido=False) for detalle in self.detalles]})
    if incluye_favoritos:
      data.update({'favoritos': [self.favoritos.to_dict() for favorito in self.favoritos]})
    return data