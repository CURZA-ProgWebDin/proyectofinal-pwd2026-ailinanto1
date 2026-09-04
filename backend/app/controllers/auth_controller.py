from app.models import db
from app.models.usuario import Usuario
from app.models.rol import Rol
from flask import Response, jsonify
from flask_jwt_extended import create_access_token, get_jwt_identity
from sqlalchemy.exc import IntegrityError

class AuthController:
    @staticmethod
    def Register(request:dict) -> tuple[Response, int]:
        nombre_usuario: str | None = request.get('nombre_usuario')
        dni: int | None = request.get('dni')
        email: str | None = request.get('email')
        contrasenia: str | None = request.get('contrasenia')
        telefono: str | None = request.get('telefono')
        
        error :str | None = None
        if nombre_usuario is None:
            error = 'El nombre de usuario es requerido'
        if dni is None:
            error = 'El dni es requerido'
        if email is None:
            error = 'El email es requerido'
        if contrasenia is None:
            error = 'La contraseña es requerida'
        if telefono is None:
            error = 'El telefono es requerido'

        if error is None:
            try:
                rol_cliente = db.session.execute(db.select(Rol).filter_by(nombre='cliente')).scalar_one_or_none()
                if rol_cliente and nombre_usuario and dni and email and contrasenia and telefono is not None:
                    user = Usuario(
                        nombre_usuario=nombre_usuario,
                        dni=int(dni),
                        email=email,
                        rol_id=rol_cliente.id, 
                        contrasenia=contrasenia, 
                        telefono=telefono
                    )    
                    user.generate_contrasenia(contrasenia)
                    db.session.add(user)
                    db.session.commit()
                return jsonify({'message': "usuario creado con exito"}), 201               
            except IntegrityError:
                db.session.rollback()
                return jsonify({'message': "Usuario ya registrado"}), 409
        return jsonify ({'message': error}), 422   
     
    @staticmethod
    def login(request : dict) -> tuple[Response, int]:
        nombre_usuario: str | None = request.get('nombre_usuario')
        contrasenia: str | None = request.get('contrasenia')
        
        if not nombre_usuario or not contrasenia:
            return jsonify({'message': 'Nombre de usuario y contraseña son requeridos'}), 400
            
        user = db.session.execute(db.select(Usuario).filter_by(nombre_usuario=nombre_usuario)).scalar_one_or_none()
        if user and user.validate_password(contrasenia):
            rol_nombre = user.rol.nombre if user.rol else None
            
            access_token = create_access_token(
                identity=str(user.id), 
                additional_claims={'rol': rol_nombre}
            )
            return jsonify({
                'access_token': access_token, 
                'rol': rol_nombre, 
                'nombre': user.nombre_usuario,
                'email': user.email,
                'id': user.id
            }), 200
        return jsonify({'message': "Credenciales inválidas"}), 401

    @staticmethod
    def me() -> tuple[Response, int]:
        user_id = get_jwt_identity()
        user = db.session.get(Usuario, user_id)
        
        if user:
            return jsonify(user.to_dict()), 200
        return jsonify({"message": "Usuario no encontrado"}), 404