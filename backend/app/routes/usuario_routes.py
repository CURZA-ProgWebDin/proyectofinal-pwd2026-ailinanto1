from app.controllers.usuario_controller import UsuarioController
from flask import request, Blueprint
from flask_jwt_extended import jwt_required
from app.decorators.rol_access import rol_access

Usuarios = Blueprint('usuarios', __name__)

@Usuarios.route('/')
@jwt_required()
@rol_access(['admin'])
def get_all():
    return UsuarioController.get_all()

@Usuarios.route('/<int:id>')
@jwt_required()
@rol_access(['admin'])
def show(id):
    return UsuarioController.show(id)

@Usuarios.route("/", methods=['POST'])
@jwt_required()
@rol_access(['admin'])
def create():
    return UsuarioController.create(request.get_json())

@Usuarios.route("/<int:id>", methods=['PUT'])
@jwt_required()
@rol_access(['admin'])
def update(id):
    return  UsuarioController.update(request=request.get_json(), id=id)
    

@Usuarios.route("/<int:id>", methods=['DELETE'])
@jwt_required()
@rol_access(['admin'])
def destroy(id):
    return UsuarioController.destroy( id)
