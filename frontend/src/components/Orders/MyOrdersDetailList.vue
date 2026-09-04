<script setup>
import { onMounted, ref, computed } from "vue";
import { useRoute, useRouter } from "vue-router";
import { storeToRefs } from "pinia";
import { useOrderStore } from "../../stores/order";

const route = useRoute();
const router = useRouter();
const ordersStore = useOrderStore();
const { obtenerPedidoPorId: buscarUno } = ordersStore;
const { orderDetail, cargando } = storeToRefs(ordersStore);

function volver() {
    router.push({ name: 'MyOrders' });
}

onMounted(async () => {
    const orderId = route.params.id;
    if (orderId) {
        await buscarUno(orderId);
    }
    cargando.value = false;
});
</script>
<template>
    <section class="detail-section">
        <div class="top-bar">
            <h3>DETALLE DE MI PEDIDO</h3>
            <button @click="volver" class="btn-back">
                VOLVER &gt;
            </button>
        </div>
        <div v-if="cargando" class="loading-text">
            Cargando detalle del pedido...
        </div>
        <template v-else-if="orderDetail">
            <div class="summary-cards">
                <div class="card-neon">
                    <span class="label">NRO DE PEDIDO</span>
                    <span class="val">#{{ orderDetail.id }}</span>
                </div>
                <div class="card-neon">
                    <span class="label">FECHA</span>
                    <span class="val">{{ orderDetail.fecha }}</span>
                </div>
                <div class="card-neon">
                    <span class="label">MONTO TOTAL</span>
                    <span class="val-highlight">${{ orderDetail.total?.toLocaleString('es-AR') }}</span>
                </div>
                <div class="card-neon">
                    <span class="label">MÉTODO DE PAGO</span>
                    <span class="val uppercase">{{ orderDetail.metodoPago || 'TRANSFERENCIA' }}</span>
                </div>
            </div>
            <div class="table-container">
                <div class="table-header">
                    <span>PRODUCTO</span>
                    <span>NOMBRE</span>
                    <span>PRECIO UNITARIO</span>
                    <span>CANTIDAD</span>
                    <span>SUBTOTAL</span>
                </div>
                <div class="table-body">
                    <div v-for="item in orderDetail.detalles" :key="item.id || item.productoId" class="table-row">
                        <div class="col-img">
                            <img :src="item.producto?.imagen || 'https://via.placeholder.com/50'" alt="Producto" />
                        </div>
                        <div class="col-name">
                            {{ item.producto?.nombre }}
                        </div>
                        <div class="col-price">
                            ${{ item.precioUnitario?.toLocaleString('es-AR') }}
                        </div>
                        <div class="col-qty">
                            {{ item.cantidad }}
                        </div>
                        <div class="col-subtotal">
                            ${{ (item.precioUnitario * item.cantidad).toLocaleString('es-AR') }}
                        </div>
                    </div>
                </div>
            </div>
        </template>
        <div v-else class="empty-state">
            <p>No se encontró la información de este pedido.</p>
        </div>
    </section>
</template>
<style scoped>
.detail-section {
    background-color: #0f172a;
    min-height: 100vh;
    padding: 2.5rem;
    color: #f8fafc;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    box-sizing: border-box;
}

.top-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 2rem;
}

h3 {
    margin: 0;
    font-size: 1.6rem;
    font-weight: 700;
    letter-spacing: 1px;
}

.btn-back {
    background: none;
    border: none;
    color: #94a3b8;
    font-weight: 700;
    font-size: 0.9rem;
    cursor: pointer;
    letter-spacing: 1px;
    transition: color 0.2s;
}

.btn-back:hover {
    color: #facc15;
}

/* BLOQUES SUPERIORES NEÓN */
.summary-cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 1.25rem;
    margin-bottom: 2.5rem;
}

.card-neon {
    background-color: #1e293b;
    border: 1px solid #facc15;
    box-shadow: 0 0 10px rgba(250, 204, 21, 0.2);
    border-radius: 10px;
    padding: 1.2rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 0.4rem;
    text-align: center;
}

.label {
    font-size: 0.75rem;
    color: #94a3b8;
    font-weight: 800;
    letter-spacing: 0.5px;
}

.val {
    font-size: 1rem;
    color: #f8fafc;
    font-weight: 700;
}

.val-highlight {
    font-size: 1.1rem;
    color: #facc15;
    font-weight: 800;
}

.uppercase {
    text-transform: uppercase;
}

/* ESTRUCTURA DE LA TABLA */
.table-container {
    background-color: #1e293b;
    border: 1px solid #334155;
    border-radius: 10px;
    overflow: hidden;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
}

.table-header {
    display: grid;
    grid-template-columns: 80px 2fr 1fr 1fr 1fr;
    padding: 1rem 1.5rem;
    background-color: #0f172a;
    border-bottom: 2px solid #334155;
    font-size: 0.8rem;
    font-weight: 800;
    color: #94a3b8;
    text-align: center;
    letter-spacing: 0.5px;
}

.table-row {
    display: grid;
    grid-template-columns: 80px 2fr 1fr 1fr 1fr;
    align-items: center;
    padding: 1rem 1.5rem;
    border-bottom: 1px solid #334155;
    text-align: center;
    font-size: 0.95rem;
    color: #f8fafc;
}

.table-row:last-child {
    border-bottom: none;
}

.col-img img {
    width: 45px;
    height: 45px;
    object-fit: cover;
    border-radius: 6px;
    border: 1px solid #475569;
}

.col-subtotal {
    color: #facc15;
    font-weight: 700;
}

.loading-text,
.empty-state {
    text-align: center;
    color: #94a3b8;
    padding: 3rem;
}
</style>