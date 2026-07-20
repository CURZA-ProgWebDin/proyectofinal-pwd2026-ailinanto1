from typing import Literal
from sqlalchemy.exc import IntegrityError
from app.models.usuario import Usuario
from app.models import db
from flask import Response, jsonify
from app.models.rol import Rol
from app.controllers import Controller

class UsuarioController (Controller):
    @staticmethod
    def get_all() -> tuple[Response, int]:
        usuarios_list = db.session.execute(
            db.select(Usuario).filter_by(activo='S').order_by(db.desc(Usuario.id))
        ).scalars().all()
        if len(usuarios_list) > 0:
            usuarios_to_dict = [
                usuario.to_dict(incluye_pedidos=False, incluye_favoritos=False, incluye_reseñas=False) 
                for usuario in usuarios_list 
            ]
            return jsonify(usuarios_to_dict), 200 
        return jsonify({"message": 'datos no encontrados'}), 404
        
    @staticmethod
    def show(id)->tuple[Response, int]:
        usuario = db.session.get(Usuario, id)
        if usuario and usuario.activo == 'S':
            return jsonify(usuario.to_dict(incluye_pedidos=True, incluye_favoritos=True, incluye_reseñas=True)), 200
        return jsonify({"message": 'usuario no encontrado'}), 404

    @staticmethod
    def create(request) -> tuple[Response, int]:
        nombre_usuario: str = request.get('nombre_usuario')
        dni: int = request.get('dni')
        email: str = request.get('email')
        telefono: str = request.get('telefono')
        contrasenia: str = request.get('contrasenia')
        rol_solicitado = request.get('rol_id') 

        try:
            id_rol_final = None
            if rol_solicitado:
                if isinstance(rol_solicitado, str):
                    rol_db = db.session.execute(
                        db.select(Rol).filter(Rol.nombre.ilike(rol_solicitado))
                    ).scalars().first()
                else:
                    rol_db = db.session.get(Rol, rol_solicitado)
                if rol_db:
                    id_rol_final = rol_db.id
                else:
                    return jsonify({'message': f'El rol "{rol_solicitado}" especificado no existe.'}), 400
            else:
                rol_cliente = db.session.execute(
                    db.select(Rol).filter(Rol.nombre.ilike('cliente'))
                ).scalars().first()
                if not rol_cliente:
                    return jsonify({'message': 'El rol "cliente" por defecto no existe en la BD.'}), 500
                id_rol_final = rol_cliente.id
            user = Usuario(
                nombre_usuario = nombre_usuario,
                dni = dni,
                email = email,
                telefono = telefono,
                rol_id = id_rol_final
            )
            user.generate_contrasenia(contrasenia)
            db.session.add(user)
            db.session.commit()
            return jsonify({'message': "usuario creado con exito"}), 201
        except IntegrityError:
            db.session.rollback()
            return jsonify({'message': "Usuario ya registrado"}), 409
                 
    @staticmethod
    @staticmethod
    def update(request, id) -> tuple[Response, int]:
        usuario = db.session.get(Usuario, id)
        if not usuario or usuario.activo != 'S':
            return jsonify({'message': 'usuario no encontrado'}), 404

        nombre_usuario = request.get('nombre_usuario')
        dni = request.get('dni')
        email = request.get('email')
        telefono = request.get('telefono')
        contrasenia = request.get('contrasenia')

        try:
            if nombre_usuario is not None:
                usuario.nombre_usuario = nombre_usuario
            if dni is not None:
                usuario.dni = dni   
            if email is not None:
                usuario.email = email  
            if telefono is not None:
                usuario.telefono = telefono 
            if contrasenia is not None:
                usuario.generate_contrasenia(contrasenia)
            db.session.commit()
            return jsonify({'message': 'usuario modificado con exito'}), 200

        except IntegrityError:
            db.session.rollback()
            return jsonify({'message': 'Algunos de los datos ya pertenecen a otro usuario'}), 409
        
    @staticmethod
    def destroy(id) -> tuple[Response, int]:
        usuario = db.session.get(Usuario, id)
        if usuario and usuario.activo == 'S':
            usuario.activo = 'N'
            db.session.commit()
            return jsonify({'message':'el usuario fue eliminado con exito'}), 200
        else:
            error = 'usuario no encontrado'
        return jsonify({'message':error}), 404