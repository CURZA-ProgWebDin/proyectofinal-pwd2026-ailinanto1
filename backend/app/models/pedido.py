from app.models import db
from app.models.basemodel import BaseModel

class Pedido(BaseModel):
    
  __tablename__= 'pedidos'
  metodo_pago = db.Column(db.String, nullable=False)
  total = db.Column(db.Numeric(10,2), nullable=False, default=0.00)
  id_usuario = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
  usuario = db.relationship('Usuario', back_populates='pedidos')
  detalles = db.relationship('DetallePedido', back_populates='pedidos')
    
  def to_dict(self, incluye_usuario = True, incluye_detalles = True):
    data = super().to_dict()
    data.update(
      {
        'id':self.id,
        'id_usuario':self.id_usuario,
        'metodo_pago':self.metodo_pago,
        'total':float(self.total)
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
    if incluye_detalles:
      data['detalles'] = [detalle.to_dict(incluye_pedido=False, incluye_producto=False) for detalle in self.detalles]
    return data