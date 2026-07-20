from typing import Literal
from sqlalchemy.exc import IntegrityError
from app.models.producto import Producto
from app.models import db
from flask import Response, jsonify
from app.controllers import Controller
from datetime import datetime

class ProductoController (Controller):
    @staticmethod
    def get_all() -> tuple[Response, int]:
        productos_list = db.session.execute(db.select(Producto).order_by(db.desc(Producto.id))).scalars().all()
        if len(productos_list) > 0:
            Productos_to_dict = [producto.to_dict() for producto in productos_list ]
            return jsonify(Productos_to_dict), 200 
        return jsonify({"message": 'datos no encontrados'}), 404
    
    @staticmethod
    def show(id)->tuple[Response, int]:
        producto = db.session.get(Producto, id)
        if producto:
            return jsonify(producto.to_dict()), 200
        return jsonify({"message": 'producto no encontrado'}), 404
    
    @staticmethod
    def create(request) -> tuple[Response, int]:
        id_categoria: int = request.get('id_categoria')
        nombre: str = request.get('nombre')
        precio: float = request.get('precio')
        stock: float = request.get('stock')
        descripcion: str = request.get('descripcion')
        imagen: str = request.get('imagen')

        error :str | None = None
        if id_categoria is None:
            error = 'La categoría es requerida'
        if nombre is None:
            error = 'El nombre es requerido'
        if precio is None:
            error = 'El precio es requerido'
        if stock is None:
            error = 'El stock es requerido'
        if descripcion is None:
            error = 'La descripcion es requerida'
        
        from app.models.categoria import Categoria
        cat = db.session.get(Categoria, id_categoria)
        if not cat:
            error = 'La categoría no existe, no podés crear el producto'
        if error is None:
            try:
                nuevo_producto = Producto(
                    id_categoria=id_categoria,
                    nombre = nombre,
                    precio = precio,
                    stock = stock,
                    descripcion = descripcion,
                    imagen = imagen
                )
                db.session.add(nuevo_producto)
                db.session.commit()
                return jsonify({'message': "producto creado con exito"}), 201
            except IntegrityError:
                db.session.rollback()
                return jsonify({'message': "producto ya registrado"}), 409
        return jsonify ({'message': error}), 422
        
    @staticmethod
    def update(request, id) -> tuple[Response, int]:
        producto = db.session.get(Producto, id)
        if not producto:
            return jsonify({'message': 'producto no encontrado'}), 404

        id_categoria = request.get('id_categoria', producto.id_categoria)
        nombre = request.get('nombre', producto.nombre)
        precio = request.get('precio', producto.precio)
        stock = request.get('stock', producto.stock)
        descripcion = request.get('descripcion', producto.descripcion)
        imagen = request.get('imagen', producto.imagen)
        
        try:
            producto.id_categoria = id_categoria
            producto.nombre = nombre
            producto.precio = precio
            producto.stock = stock
            producto.descripcion = descripcion
            producto.imagen = imagen
            
            db.session.commit()
            return jsonify({'message': 'producto modificado con éxito'}), 200
            
        except IntegrityError:
            db.session.rollback() 
            error = 'alguno de los datos ya existe o la categoría es inválida' 
            return jsonify({'message': error}), 409   
        
    @staticmethod
    def destroy(id) -> tuple[Response, int]:
        producto = db.session.get(Producto, id)
        error = None
        if producto:
            db.session.delete(producto)
            db.session.commit()
            return jsonify({'message':'el producto fue eliminado con exito'}), 200
        else:
            error = 'producto no encontrado'
        return jsonify({'message':error}), 404