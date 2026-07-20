from typing import Literal
from sqlalchemy.exc import IntegrityError
from app.models.favoritos import Favoritos
from app.models import db
from flask import Response, jsonify
from app.controllers import Controller
from flask_jwt_extended import get_jwt_identity

class FavoritosController (Controller):
    @staticmethod
    def get_mis_favoritos(usuario_id) -> tuple[Response, int]:
        favoritos = Favoritos.query.filter_by(id_usuarios=usuario_id, activo='S').all()
    
        if not favoritos:
            return jsonify({'message': "productos favoritos no encontrados"}), 404
        return jsonify([fav.to_dict() for fav in favoritos]), 200
    
    @staticmethod
    def show(id, usuario_id)->tuple[Response, int]:
        favorito = db.session.execute(
            db.select(Favoritos).filter_by(id=id, id_usuarios=usuario_id)
        ).scalar_one_none()
        if favorito:
            return jsonify(favorito.to_dict()), 200
        return jsonify({"message": 'producto favorito no encontrada'}), 404
    
    @staticmethod
    def create(request) -> tuple[Response, int]:
        id_usuarios = get_jwt_identity() 
        descripcion: str = request.get('descripcion')
        id_productos: str = request.get('id_productos')

        error :str | None = None
        if id_productos is None:
            error = 'El id_producto es requerido'
        if id_usuarios is None:
            error = 'El id_usuario es requerido o no inició sesión'
        
        if error is None:
            try:
                nuevo_favorito = Favoritos(
                    descripcion = descripcion,
                    id_productos = id_productos, 
                    id_usuarios = id_usuarios
                )
                db.session.add(nuevo_favorito)
                db.session.commit()
                return jsonify({'message': "favorito creado con exito"}), 201
            except IntegrityError:
                db.session.rollback()
                return jsonify({'message': "favorito ya registrado"}), 409
        return jsonify ({'message': error}), 422
        
    @staticmethod
    def destroy(id, usuario_id) -> tuple[Response, int]:
        favorito = db.session.execute(
            db.select(Favoritos).filter_by(id=id, id_usuarios=usuario_id)
        ).scalar_one_or_none()
        if favorito:
            db.session.delete(favorito)
            db.session.commit()
            return jsonify({'message':'El favorito fue eliminado con exito'}), 200
        return jsonify({'message': 'favorito no encontrado'}), 404