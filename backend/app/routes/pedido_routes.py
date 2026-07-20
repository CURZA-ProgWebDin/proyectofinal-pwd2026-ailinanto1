from app.controllers.pedido_controller import PedidoController
from flask import request, Blueprint
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.decorators.rol_access import rol_access

pedidos = Blueprint('pedidos', __name__)

@pedidos.route("/", methods=['POST'])
@jwt_required()
def create():
    return PedidoController.create(request.get_json())

#CLIENTES VEN SU HISTORIAL PERSONAL
@pedidos.route('/mis-pedidos/<int:id>', methods=['GET'])
@jwt_required()
def get_mis_pedidos(id):
    usuario_id = get_jwt_identity()
    return PedidoController.get_mis_pedidos(id)

@pedidos.route('/<int:id>', methods=['GET'])
@jwt_required()
def get_pedido_by_id(id):
    return PedidoController.get_by_id(id)

#ADMIN VE TODOS LOS PEDIDOS
@pedidos.route('/admin/todos', methods=['GET'])
@jwt_required()
@rol_access(['admin'])
def get_all_pedidos():
    return PedidoController.get_all()