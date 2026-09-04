from typing import Literal
from sqlalchemy.exc import IntegrityError
from app.models.producto import Producto
from app.models.categoria import Categoria
from app.models import db
from flask import Response, jsonify
from app.controllers import Controller

class CategoriaController (Controller):
    @staticmethod
    def get_all() -> tuple[Response, int]:
        categoria_list = db.session.execute(db.select(Categoria).order_by(db.desc(Categoria.id))).scalars().all()
        if len(categoria_list) > 0:
            categoria_to_dict = [categoria.to_dict() for categoria in categoria_list ]
            return jsonify(categoria_to_dict), 200 
        return jsonify({"message": 'datos no encontrados'}), 404
    
    @staticmethod
    def show(id)->tuple[Response, int]:
        categoria = db.session.get(Categoria, id)
        if categoria:
            return jsonify(categoria.to_dict()), 200
        return jsonify({"message": 'categoria no encontrada'}), 404
    
    @staticmethod
    def create(request) -> tuple[Response, int]:
        nombre:str = request.get('nombre')
        imagen:str = request.get('imagen')

        error :str | None = None
        if nombre is None:
            error = 'El nombre es requerido'
        
        if error is None:
            try:
                nueva_categoria = Categoria(
                    nombre = nombre, 
                    imagen = imagen)
                db.session.add(nueva_categoria)
                db.session.commit()
                return jsonify({'message': "Categoria creada con exito"}), 201
            except IntegrityError:
                db.session.rollback()
                return jsonify({'message': "Categoria ya registrada"}), 409
        return jsonify ({'message': error}), 422
        
    @staticmethod
    def update(request, id)->tuple[Response, int]:
        nombre:str = request.get('nombre')
        imagen:str = request.get('imagen')

        error :str | None = None
        if nombre is None:
            error = 'El nombre es requerido'
        
        categoria = db.session.get(Categoria, id)
        if categoria:
            try:
                categoria.nombre = nombre
                categoria.imagen = imagen
                db.session.commit()
                return jsonify({'message':'categoria modificada con exito'}), 200
            except IntegrityError:
                db.session.rollback()
                return jsonify({'message':'alguno de los datos ya existe'}), 409
        else:     
            return jsonify({'message': 'categoria no encontrada'}), 404

    @staticmethod
    def destroy(id) -> tuple[Response, int]:
        categoria = db.session.get(Categoria, id)
        if not categoria: 
            return jsonify({"message": "no encontrado"}), 404
        asociado = db.session.execute(db.select(Producto).filter_by(id_categoria=id)).first()
        if asociado:
            return jsonify({'message': 'No se puede eliminar la categoria porque tiene productos asociados'}), 409
        db.session.delete(categoria)
        db.session.commit()
        return jsonify({'message':'La categoria fue eliminada con exito'}), 200