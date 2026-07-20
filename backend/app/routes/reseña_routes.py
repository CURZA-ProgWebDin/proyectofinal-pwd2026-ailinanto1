from app.controllers.reseña_controller import ReseñasController
from flask import request, Blueprint
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.decorators.rol_access import rol_access

reseñas = Blueprint('reseñas', __name__)

@reseñas.route('/')
def get_all():
    return ReseñasController.get_all()

@reseñas.route('/<int:id>')
def show(id):
    return ReseñasController.show(id)

@reseñas.route("/", methods=['POST'])
@jwt_required()
def create():
    return ReseñasController.create(request.get_json())

@reseñas.route("/<int:id>", methods=['PUT'])
@jwt_required()
def update(id):
    usuario_id = get_jwt_identity()
    return ReseñasController.update(request.get_json(), id, usuario_id)

@reseñas.route("/<int:id>", methods=['DELETE'])
@jwt_required()
def destroy(id):
    usuario_id = get_jwt_identity()
    return ReseñasController.destroy(id, usuario_id)