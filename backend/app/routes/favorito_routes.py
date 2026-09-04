from app.controllers.favoritos_controller import FavoritosController
from flask import request, Blueprint
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.decorators.rol_access import rol_access

favoritos = Blueprint('favoritos', __name__)

@favoritos.route('/mis-favoritos', methods=['GET'])
@jwt_required()
def get_mis_favoritos():
    usuario_id = get_jwt_identity()
    return FavoritosController.get_mis_favoritos(usuario_id)

@favoritos.route("/", methods=['POST'])
@jwt_required()
def create():
    return FavoritosController.create(request.get_json())

@favoritos.route("/<int:id>", methods=['DELETE'])
@jwt_required()
def destroy(id):
    usuario_id = get_jwt_identity()
    return FavoritosController.destroy(id, usuario_id)