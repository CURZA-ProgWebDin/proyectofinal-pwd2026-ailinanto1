<script setup>
import { onMounted, ref } from "vue";
import { storeToRefs } from "pinia";
import { useRouter } from "vue-router";
import { useOrderStore } from "../../stores/order";
import { useCartStore } from "../../stores/cart";

const router = useRouter();
const orderStore = useOrderStore();
const cartStore = useCartStore();
const { listar, validarAutenticacion } = orderStore;
const { orders } = storeToRefs(orderStore);
const cargando = ref(true);

function verDetallePedido(orderId) {
    router.push({ name: 'OrderDetail', params: { id: orderId } });
}

async function repetirCompra(order) {
    if (!order || !order.detalles || order.detalles.length === 0) {
        alert("El pedido no contiene productos para repetir.");
        return;
    }
    try {
        order.detalles.forEach((item) => {
            if (item.producto) {
                if (typeof cartStore.agregarAlCarrito === 'function') {
                    cartStore.agregarAlCarrito(item.producto, item.cantidad || 1);
                } else if (typeof cartStore.addToCart === 'function') {
                    cartStore.addToCart(item.producto, item.cantidad || 1);
                } else if (cartStore.items) {
                    cartStore.items.push({
                        producto: item.producto,
                        cantidad: item.cantidad || 1
                    });
                }
            }
        });
        router.push({ name: 'Cart' });
    } catch (error) {
        console.error("Error al repetir la compra:", error);
        alert("Ocurrió un error al agregar los productos al carrito.");
    }
}

onMounted(async () => {
    if (validarAutenticacion()) {
        await listar();
    }
    cargando.value = false;
});
</script>
<template>
    <section class="admin-section">
        <div class="content-wrapper">
            <div class="header-container">
                <h3>
                    <mdicon name="package-variant-closed" class="icon-title"></mdicon>
                    MIS PEDIDOS
                </h3>
            </div>
            <template v-if="!misPedidos || misPedidos.length === 0">
                <div class="empty-state">
                    <p>No tenés pedidos realizados aún.</p>
                </div>
            </template>
            <div v-else class="orders-container">
                <template v-if="!cargando">
                    <div v-for="order in misPedidos" :key="order.id" class="order-card-wrapper">
                        <div v-if="order.detalles && order.detalles.length === 1" class="order-card single-item">
                            <img :src="order.detalles[0].producto?.imagen || 'https://via.placeholder.com/65'"
                                alt="Producto" class="product-thumb" />
                            <div class="col col-name">
                                <span class="label">NOMBRE</span>
                                <span class="val name-val">{{ order.detalles[0].producto?.nombre }}</span>
                            </div>
                            <div class="col">
                                <span class="label">PRECIO</span>
                                <span class="val-price">${{ order.total?.toLocaleString('es-AR') }}</span>
                            </div>
                            <div class="col">
                                <span class="label">NRO DE PEDIDO</span>
                                <span class="val">#{{ order.id }}</span>
                            </div>
                            <div class="col">
                                <span class="label">FECHA</span>
                                <span class="val">{{ order.fecha }}</span>
                            </div>
                            <button @click="repetirCompra(order)" class="btn-repeat">
                                REPETIR COMPRA
                            </button>
                        </div>
                        <div v-else class="order-card multi-item">
                            <img :src="order.detalles[0]?.producto?.imagen || 'https://via.placeholder.com/65'"
                                alt="Producto" class="product-thumb" />
                            <div class="badge-products">
                                {{ order.detalles ? order.detalles.length : 0 }} PRODUCTOS
                            </div>
                            <div class="col">
                                <span class="label">TOTAL</span>
                                <span class="val-price">${{ order.total?.toLocaleString('es-AR') }}</span>
                            </div>
                            <div class="col">
                                <span class="label">NRO DE PEDIDO</span>
                                <span class="val">#{{ order.id }}</span>
                            </div>
                            <div class="col">
                                <span class="label">FECHA</span>
                                <span class="val">{{ order.fecha }}</span>
                            </div>
                            <button @click="verDetallePedido(order.id)" class="btn-arrow" title="Ver detalle">
                                <mdicon name="chevron-right" size="26"></mdicon>
                            </button>
                        </div>
                    </div>
                </template>
                <p v-else class="loading-text">Cargando mis pedidos...</p>
            </div>
        </div>
    </section>
</template>
<style scoped>
.admin-section {
    background-color: #0b0b0e;
    min-height: 100vh;
    padding: 3rem 1.5rem;
    color: #ffffff;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    box-sizing: border-box;
}

.content-wrapper {
    max-width: 1100px;
    margin: 0 auto;
}

.header-container {
    display: flex;
    justify-content: flex-start;
    align-items: center;
    margin-bottom: 2.5rem;
    border-bottom: 1px solid #26242c;
    padding-bottom: 1rem;
}

h3 {
    margin: 0;
    font-size: 1.8rem;
    font-weight: 800;
    letter-spacing: 1.5px;
    display: flex;
    align-items: center;
    gap: 0.8rem;
    color: #ffffff;
    text-shadow: 0 0 10px rgba(255, 255, 255, 0.15);
}

.icon-title {
    color: #ffcc00;
}

.empty-state {
    background-color: #16151a;
    border: 1px dashed #3a3742;
    border-radius: 12px;
    padding: 4rem 2rem;
    text-align: center;
    color: #8f8c99;
    font-size: 1rem;
}

.orders-container {
    display: flex;
    flex-direction: column;
    gap: 1.25rem;
}

/* Tarjeta principal */
.order-card {
    background-color: #1e1c22;
    border: 1px solid #2d2a33;
    border-radius: 14px;
    padding: 1rem 1.8rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.5rem;
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.4);
    transition: transform 0.2s ease, border-color 0.2s ease;
}

.order-card:hover {
    border-color: #423e4a;
}

/* Imagen del producto */
.product-thumb {
    width: 60px;
    height: 60px;
    object-fit: contain;
    border-radius: 8px;
    background-color: #121115;
    padding: 4px;
}

/* Columnas internas */
.col {
    display: flex;
    flex-direction: column;
    gap: 0.3rem;
    text-align: left;
}

.col-name {
    min-width: 160px;
}

.label {
    font-size: 0.72rem;
    color: #a09da8;
    font-weight: 800;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.val {
    font-size: 0.92rem;
    color: #f1f0f5;
    font-weight: 600;
}

.name-val {
    color: #ffffff;
    font-size: 0.95rem;
}

.val-price {
    font-size: 1.15rem;
    color: #ffcc00;
    font-weight: 800;
}

/* Badge de Múltiples Productos */
.badge-products {
    background-color: #ffcc00;
    color: #000000;
    padding: 0.65rem 1.2rem;
    border-radius: 8px;
    font-weight: 900;
    font-size: 0.8rem;
    letter-spacing: 0.8px;
    box-shadow: 0 0 12px rgba(255, 204, 0, 0.3);
}

/* Botón Repetir Compra con efecto Neón */
.btn-repeat {
    background: linear-gradient(135deg, #ffdc33 0%, #ffcc00 100%);
    color: #000000;
    border: none;
    padding: 0.8rem 1.5rem;
    font-weight: 900;
    font-size: 0.82rem;
    letter-spacing: 0.8px;
    border-radius: 8px;
    cursor: pointer;
    box-shadow: 0 0 18px rgba(255, 204, 0, 0.45);
    transition: all 0.2s ease;
}

.btn-repeat:hover {
    transform: translateY(-2px);
    box-shadow: 0 0 24px rgba(255, 204, 0, 0.65);
}

.btn-repeat:active {
    transform: translateY(0);
}

/* Botón Circular Flecha */
.btn-arrow {
    background: linear-gradient(135deg, #ffdc33 0%, #ffcc00 100%);
    color: #000000;
    border: none;
    width: 44px;
    height: 44px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    box-shadow: 0 0 18px rgba(255, 204, 0, 0.45);
    transition: all 0.2s ease;
}

.btn-arrow:hover {
    transform: scale(1.08);
    box-shadow: 0 0 24px rgba(255, 204, 0, 0.65);
}

.loading-text {
    text-align: center;
    color: #8f8c99;
    padding: 2rem;
}

/* Responsive para dispositivos móviles */
@media (max-width: 768px) {
    .order-card {
        flex-direction: column;
        align-items: flex-start;
        gap: 1rem;
        padding: 1.2rem;
    }

    .col {
        width: 100%;
        flex-direction: row;
        justify-content: space-between;
        align-items: center;
    }

    .btn-repeat,
    .btn-arrow {
        width: 100%;
        border-radius: 8px;
        margin-top: 0.5rem;
    }
}
</style>