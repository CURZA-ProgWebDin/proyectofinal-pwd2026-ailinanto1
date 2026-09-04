from app.controllers.categoria_controller import CategoriaController
from flask import request, Blueprint
from flask_jwt_extended import jwt_required
from app.decorators.rol_access import rol_access


categorias = Blueprint('categorias', __name__)

@categorias.route('/')
def get_all():
    return CategoriaController.get_all()

@categorias.route('/<int:id>')
def show(id):
    return CategoriaController.show(id)

@categorias.route("/", methods=['POST'])
@jwt_required()
@rol_access(['admin'])
def create():
    return CategoriaController.create(request.get_json())

@categorias.route("/<int:id>", methods=['PUT'])
@jwt_required()
@rol_access(['admin'])
def update(id):
    return  CategoriaController.update(request=request.get_json(), id=id)

@categorias.route("/<int:id>", methods=['DELETE'])
@jwt_required()
@rol_access(['admin'])
def destroy(id):
    return CategoriaController.destroy( id)