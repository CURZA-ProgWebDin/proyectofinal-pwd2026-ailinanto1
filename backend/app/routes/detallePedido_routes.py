from app.controllers.detallePedido_controller import DetallePedidoController
from flask import request, Blueprint
from flask_jwt_extended import jwt_required
from app.decorators.rol_access import rol_access

detallesPedido = Blueprint('detallePedidos', __name__)

@detallesPedido.route('/')
@jwt_required()
def get_all():
    return DetallePedidoController.get_all()

@detallesPedido.route('/<int:id>')
@jwt_required()
def show(id):
    return DetallePedidoController.show(id)

@detallesPedido.route("/", methods=['POST'])
@jwt_required()
@rol_access(['admin'])
def create():
    return DetallePedidoController.create(request.get_json())

@detallesPedido.route("/<int:id>", methods=['PUT'])
@jwt_required()
@rol_access(['admin'])
def update(id):
    return  DetallePedidoController.update(request=request.get_json(), id=id)

@detallesPedido.route("/<int:id>", methods=['DELETE'])
@jwt_required()
@rol_access(['admin'])
def destroy(id):
    return DetallePedidoController.destroy( id)