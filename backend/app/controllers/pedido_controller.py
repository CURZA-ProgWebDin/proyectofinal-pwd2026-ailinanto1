from typing import Literal
from sqlalchemy.exc import IntegrityError
from app.models.pedido import Pedido
from app.models.producto import Producto 
from app.models.detallePedidos import DetallePedido
from flask_jwt_extended import get_jwt_identity, get_jwt
from app.models import db
from flask import Response, jsonify
from app.controllers import Controller

class PedidoController(Controller):

    @staticmethod
    def get_all() -> tuple[Response, int]:
        pedidos_list = db.session.execute(db.select(Pedido).order_by(db.desc(Pedido.id))).scalars().all()
        if len(pedidos_list) > 0:
            pedidos_to_dict = [pedido.to_dict() for pedido in pedidos_list ]
            return jsonify(pedidos_to_dict), 200 
        return jsonify({"message": 'pedidos no encontrados'}), 404
    
    @staticmethod
    def get_mis_pedidos(id) -> tuple[Response, int]:
        pedido_list = db.session.execute(
            db.select(Pedido)
            .filter_by(id_usuario=id)
            .order_by(db.desc(Pedido.id))
        ).scalars().all()        
        if len(pedido_list) > 0:
            pedido_to_dict = [pedido.to_dict() for pedido in pedido_list ]
            return jsonify(pedido_to_dict), 200 
        return jsonify({"message": 'pedidos no encontrados'}), 404
    
    @staticmethod
    def get_by_id(id: int) -> tuple[Response, int]:
        pedido = db.session.get(Pedido, id)
        if not pedido:
            return jsonify({'message': 'Pedido no encontrado'}), 404
        
        usuario_id = int(get_jwt_identity())
        claims = get_jwt()
        rol_usuario = claims.get('roles', []) 

        if 'admin' not in rol_usuario and pedido.id_usuario != usuario_id:
            return jsonify({'message': 'No tienes permisos para ver este pedido'}), 403
        return jsonify(pedido.to_dict()), 200
    
    @staticmethod
    def show(id)->tuple[Response, int]:
        pedido = db.session.get(Pedido, id)
        if pedido:
            return jsonify(pedido.to_dict()), 200
        return jsonify({"message": 'Pedido no encontrado'}), 404

    @staticmethod
    def create(request) -> tuple[Response, int]:
        id_usuario = get_jwt_identity()
        
        metodo_pago: str = request.get('metodo_pago')
        productos_solicitados: list = request.get('productos', [])

        error: str | None = None
        if metodo_pago is None:
            error = 'El metodo de pago es requerido'
        if not productos_solicitados:
            error = 'Debe incluir al menos un producto en el pedido'
        
        if error:
            return jsonify({'message': error}), 422

        try:
            nuevo_pedido = Pedido(
                id_usuario=id_usuario,
                metodo_pago=metodo_pago,
                total=0.0  
            )
            
            db.session.add(nuevo_pedido)
            db.session.flush()
            total_calculado = 0
            
            for item in productos_solicitados:
                prod_id = item.get('id_producto')
                cantidad = item.get('cantidad')
                
                producto = db.session.get(Producto, prod_id)
                if not producto:
                    db.session.rollback()
                    return jsonify({'message': f'El producto con ID {prod_id} no existe'}), 404
                
                precio_unitario = producto.precio
                total_calculado += (precio_unitario * cantidad)
                
                nuevo_detalle = DetallePedido(
                    pedido_id=nuevo_pedido.id,
                    producto_id=prod_id,
                    precio_unitario=precio_unitario,
                    cantidad=cantidad
                )
                db.session.add(nuevo_detalle)
                nuevo_pedido.total = total_calculado
                db.session.commit()
            return jsonify({
                'message': "Pedido creado con éxito", 
                'id_pedido': nuevo_pedido.id,
                'total_pedido': total_calculado
            }), 201   
        except IntegrityError:
            db.session.rollback()
            return jsonify({'message': "Verifique que el usuario o los datos existan"}), 409
            
    @staticmethod
    def update(request, id) -> tuple[Response, int]:
        metodo_pago: str = request.get('metodo_pago')

        if metodo_pago is None:
            error = 'El metodo de pago es requerido'
            
        pedido = db.session.get(Pedido, id)
        if pedido:
            try:
                pedido.metodo_pago = metodo_pago
                db.session.commit()
                return jsonify({'message': 'pedido modificado con exito'}), 200
            except IntegrityError:
                db.session.rollback()
                return jsonify({'message': 'Error al actualizar el estado'}), 409
        else:     
            return jsonify({'message': 'Pedido no encontrado'}), 404
    
    @staticmethod
    def destroy(id) -> tuple[Response, int]:
        pedido = db.session.get(Pedido, id)
        if pedido:
            db.session.delete(pedido)
            db.session.commit()
            return jsonify({'message': 'el pedido fue eliminado con éxito'}), 200
        return jsonify({'message': 'pedido no encontrado'}), 404