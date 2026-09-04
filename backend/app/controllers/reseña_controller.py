from typing import Literal
from sqlalchemy.exc import IntegrityError
from app.models.reseñas import Reseña
from app.models import db
from flask import Response, jsonify
from flask_jwt_extended import get_jwt_identity
from app.controllers import Controller

class ReseñasController (Controller):
    @staticmethod
    def get_all() -> tuple[Response, int]:
        reseña_list = db.session.execute(db.select(Reseña).order_by(db.desc(Reseña.id))).scalars().all()
        if len(reseña_list) > 0:
            reseña_to_dict = [reseña.to_dict() for reseña in reseña_list ]
            return jsonify(reseña_to_dict), 200 
        return jsonify({"message": 'reseña no encontrada'}), 404
    
    @staticmethod
    def show(id)->tuple[Response, int]:
        reseña = db.session.get(Reseña, id)
        if reseña:
            return jsonify(reseña.to_dict()), 200
        return jsonify({"message": 'reseña no encontrada'}), 404
    
    @staticmethod
    def create(request) -> tuple[Response, int]:
        id_usuario = get_jwt_identity()
        estrellas:str = request.get('estrellas')
        comentario:str = request.get('comentario')
        imagen:str = request.get('imagen')

        error :str | None = None
        if id_usuario is None:
            error = 'El id_usuario es requerido'
        if comentario is None:
            error = 'El comentario es requerido'
        
        if error is None:
            try:
                nueva_reseña = Reseña(
                    id_usuario = id_usuario,
                    estrellas = estrellas,
                    comentario = comentario,
                    imagen = imagen
                )
                db.session.add(nueva_reseña)
                db.session.commit()
                return jsonify({'message': "reseña creada con exito"}), 201
            except IntegrityError:
                db.session.rollback()
                return jsonify({'message': "reseña ya registrada"}), 409
        return jsonify ({'message': error}), 422
        
    @staticmethod
    def update(request, id, usuario_id)->tuple[Response, int]:
        id_usuario:str = request.get('id_usuario')
        estrellas:str = request.get('estrellas')
        comentario:str = request.get('comentario')
        imagen:str = request.get('imagen')

        error :str | None = None
        if comentario is None:
            error = 'El comentario es requerido'
        
        reseña = db.session.execute(
            db.select(Reseña).filter_by(id=id, id_usuario=usuario_id)
        ).scalar_one_or_none()

        if reseña:
            try:
                reseña.estrellas = estrellas
                reseña.comentario = comentario
                reseña.imagen = imagen
                db.session.commit()
                return jsonify({'message': 'reseña modificada con exito'}), 200
            except IntegrityError:
                db.session.rollback()
                return jsonify({'message': 'Error al intentar guardar los datos'}), 409
        return jsonify({'message': 'Reseña no encontrada o no tenés permisos para editarla'}), 404
    
    @staticmethod
    def destroy(id, usuario_id) -> tuple[Response, int]:
        reseña = db.session.execute(
            db.select(Reseña).filter_by(id=id, id_usuario=usuario_id)
        ).scalar_one_or_none()
        
        if reseña:
            db.session.delete(reseña)
            db.session.commit()
            return jsonify({'message': 'La reseña fue eliminada con exito'}), 200
        return jsonify({'message': 'Reseña no encontrada o no tenés permisos para eliminarla'}), 404