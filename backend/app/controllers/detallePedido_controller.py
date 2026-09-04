from typing import Literal
from sqlalchemy.exc import IntegrityError
from app.models.detallePedidos import DetallePedido
from app.models import db
from flask import Response, jsonify
from app.models.producto import Producto
from app.controllers import Controller

class DetallePedidoController (Controller):
    @staticmethod
    def get_all() -> tuple[Response, int]:
        detalles_list = db.session.execute(db.select(DetallePedido).order_by(db.desc(DetallePedido.id))).scalars().all()
        if len(detalles_list) > 0:
            detalle_to_dict = [detalle.to_dict() for detalle in detalles_list ]
            return jsonify(detalle_to_dict), 200 
        return jsonify({"message": 'detalles no encontrados'}), 404
    
    @staticmethod
    def show(id)->tuple[Response, int]:
        detalle = db.session.get(DetallePedido, id)
        if detalle:
            return jsonify(detalle.to_dict()), 200
        return jsonify({"message": 'detalle no encontrado'}), 404
    
    @staticmethod
    def create(request) -> tuple[Response, int]:
        producto_id: str = request.get('producto_id')
        pedido_id: str = request.get('pedido_id')
        cantidad: str = request.get('cantidad')

        error: str | None = None
        
        if producto_id is None:
            error = 'El producto_id es requerido'
        if pedido_id is None:
            error = 'El pedido_id es requerido'
        if cantidad is None or int(cantidad) <= 0:
            error = 'La cantidad es requerida y debe ser mayor a 0'
            
        if error is None:
            try:
                producto = db.session.get(Producto, producto_id)
                if not producto:
                    return jsonify({'message': 'El producto especificado no existe'}), 404
                if producto.stock < int(cantidad):
                    return jsonify({
                    'message': f'Stock insuficiente. Stock disponible: {producto.stock}'
                }), 400
                precio_unitario_real = producto.precio

                nuevo_detalle = DetallePedido(
                    producto_id = producto_id,
                    pedido_id = pedido_id,
                    precio_unitario = precio_unitario_real,
                    cantidad = cantidad
                )
                producto.stock -= int(cantidad)
                db.session.add(nuevo_detalle)
                db.session.commit()
                return jsonify({'message': "detalle creado con exito"}), 201
            except IntegrityError:
                db.session.rollback()
                return jsonify({'message': "Detalle ya registrado o error de clave foránea"}), 409
            except Exception as e:
                db.session.rollback()
                return jsonify({'message': f"Ocurrió un error inesperado: {str(e)}"}), 500
        
        
    @staticmethod
    def update(request, id)->tuple[Response, int]:
        cantidad_nueva = request.get('cantidad')
        error: str | None = None

        if cantidad_nueva is None or int(cantidad_nueva) <= 0:
            error = 'La cantidad es requerida y debe ser mayor a 0'
            return jsonify({'message': error}), 400
        
        detalle = db.session.get(DetallePedido, id)

        if not detalle:
            return jsonify({'message': 'Detalle no encontrado'}), 404  
        try:
            producto = detalle.producto 
            if not producto:
                return jsonify({'message': 'El producto asociado no existe'}), 404
            cantidad_nueva_int = int(cantidad_nueva)
            cantidad_anterior = detalle.cantidad
            
            diferencia = cantidad_nueva_int - cantidad_anterior
            
            if diferencia > 0:
                if producto.stock < diferencia:
                    return jsonify({'message': f'Stock insuficiente para aumentar la cantidad. Stock disponible: {producto.stock}'}), 400
            producto.stock -= diferencia
            detalle.cantidad = cantidad_nueva_int
            db.session.commit()
            return jsonify({'message': 'Detalle modificado con éxito y stock actualizado'}), 200
        except IntegrityError:
            db.session.rollback()
            return jsonify({'message': 'Error de integridad en la base de datos'}), 409
        except Exception as e:
            db.session.rollback()
            return jsonify({'message': f'Ocurrió un error inesperado: {str(e)}'}), 500
        
    @staticmethod
    def destroy(id) -> tuple[Response, int]:
        detalle = db.session.get(DetallePedido, id)
        error = None
        if detalle:
            db.session.delete(detalle)
            db.session.commit()
            return jsonify({'message':'el detalle fue eliminado con exito'}), 200
        else:
            error = 'detalle no encontrado'
        return jsonify({'message':error}), 404