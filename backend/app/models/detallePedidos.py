from app.models import db
from app.models.basemodel import BaseModel

class DetallePedido(BaseModel):
    
    __tablename__= 'detalle_pedidos'
    cantidad = db.Column(db.Integer, nullable=False)
    precio_unitario = db.Column(db.Numeric(10,2), nullable=False)
    pedido_id = db.Column(db.Integer, db.ForeignKey('pedidos.id'), nullable=False)
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'), nullable=False)
    pedidos = db.relationship('Pedido', back_populates='detalles')
    producto = db.relationship('Producto', back_populates='detalles')
    
    def to_dict(self, incluye_pedido = True, incluye_producto = True):
      data = super().to_dict()
      data.update(
        {
          'cantidad': self.cantidad,
          'precio_unitario': float(self.precio_unitario),
          'pedido_id': self.pedido_id,
          'producto_id': self.producto_id
        }
      )
      if incluye_pedido and self.pedidos:
        try:
          data['pedido'] = self.pedidos.to_dict(incluye_usuario=False)
        except TypeError:
          data['pedido'] = self.pedidos.to_dict()
      if incluye_producto and self.producto:
        try:
          data['producto'] = self.producto.to_dict(incluye_categoria=True)
        except TypeError:
          data['producto'] = self.producto.to_dict()
      return data