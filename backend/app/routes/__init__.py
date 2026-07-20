from app.routes.auth_routes import auth_bp
from app.routes.rol_routes import roles
from app.routes.usuario_routes import Usuarios
from app.routes.producto_routes import productos
from app.routes.categoria_routes import categorias
from app.routes.pedido_routes import pedidos
from app.routes.detallePedido_routes import detallesPedido
from app.routes.favorito_routes import favoritos
from app.routes.reseña_routes import reseñas
from flask import Blueprint 

api_v1 = Blueprint('api_v1', __name__, url_prefix='/api_v1')

api_v1.register_blueprint(Usuarios, url_prefix='/usuarios')
api_v1.register_blueprint(roles, url_prefix='/roles')
api_v1.register_blueprint(auth_bp, url_prefix='/auth')
api_v1.register_blueprint(categorias, url_prefix='/categorias')
api_v1.register_blueprint(productos, url_prefix='/productos')
api_v1.register_blueprint(pedidos, url_prefix='/pedidos')
api_v1.register_blueprint(detallesPedido, url_prefix='/detallePedidos')
api_v1.register_blueprint(favoritos, url_prefix='/favoritos')
api_v1.register_blueprint(reseñas, url_prefix='/reseñas')