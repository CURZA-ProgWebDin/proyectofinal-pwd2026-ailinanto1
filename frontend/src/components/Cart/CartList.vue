<script setup>
import { onMounted, ref, computed } from "vue";
import { storeToRefs } from "pinia";
import { useRouter } from "vue-router";
import { useCartStore } from "../../stores/cart";
import { useOrderStore } from "../../stores/order";

const cartStore = useCartStore();
const orderStore = useOrderStore();
const { items } = storeToRefs(cartStore);
const { vaciarCarrito, eliminarItem, actualizarCantidad } = cartStore;
const router = useRouter();
const cargando = ref(true);
const totalCarrito = computed(() => {
  if (!items.value) return 0;
  return items.value.reduce((acc, item) => acc + (item.precio * item.cantidad), 0);
});

async function procesarPago() {
  if (items.value.length === 0) return;
  cargando.value = true;

  const nuevoPedido = {
    total: totalCarrito.value,
    detalles: items.value.map(item => ({
      producto_id: item.id,
      cantidad: item.cantidad,
      precio_unitario: item.precio
    }))
  };

  try {
    const respuesta = await orderStore.crear(nuevoPedido);
    if (respuesta) {
      vaciarCarrito();
      router.push({ name: 'MyOrders' });
    }
  } catch (error) {
    console.error("Error al procesar el pago:", error);
  } finally {
    cargando.value = false;
  }
}

async function quitarDelItem(id) {
  cargando.value = true;
  await eliminarItem(id);
  cargando.value = false;
}

async function cambiarCantidad(id, delta) {
  const item = items.value.find(i => i.id === id);
  if (item) {
    const nuevaCantidad = item.cantidad + delta;
    if (nuevaCantidad > 0) {
      await actualizarCantidad(id, nuevaCantidad);
    } else {
      await eliminarItem(id);
    }
  }
}

onMounted(() => {
  cartStore.validarAutenticacion();
  cargando.value = false;
});
</script>
<template>
  <section class="cart-section">
    <div class="header-container">
      <h3>
        <mdicon name="cart" class="icon-title"></mdicon>
        MI CARRITO
      </h3>
      <button v-if="items.length > 0" @click="cartStore.vaciarCarrito()" class="btn-danger">
        <mdicon name="trash-can" size="18"></mdicon>
        <span>VACIAR CARRITO</span>
      </button>
    </div>
    <template v-if="items.length === 0">
      <div class="empty-state">
        <p>Tu carrito está vacío.</p>
        <RouterLink :to="{ name: 'Products' }" class="btn-primary">VER PRODUCTOS</RouterLink>
      </div>
    </template>
    <div v-else class="cart-container-custom">
      <div class="cart-items-list">
        <div v-for="item in items" :key="item.id" class="cart-card">
          <img :src="item.imagen || 'https://via.placeholder.com/80'" alt="Producto" class="product-thumb" />

          <div class="col-info">
            <span class="label">PRODUCTO</span>
            <span class="val">{{ item.nombre }}</span>
          </div>
          <div class="col-price">
            <span class="label">PRECIO UNITARIO</span>
            <span class="val">${{ item.precio.toLocaleString('es-AR') }}</span>
          </div>
          <div class="col-qty">
            <span class="label">CANTIDAD</span>
            <div class="qty-controls">
              <button @click="cambiarCantidad(item.id, -1)" class="qty-btn">-</button>
              <span>{{ item.cantidad }}</span>
              <button @click="cambiarCantidad(item.id, 1)" class="qty-btn">+</button>
            </div>
          </div>
          <div class="col-subtotal">
            <span class="label">SUBTOTAL</span>
            <span class="val-price">${{ (item.precio * item.cantidad).toLocaleString('es-AR') }}</span>
          </div>
          <button @click="quitarDelItem(item.id)" class="btn-delete" title="Eliminar producto">
            <mdicon name="close" size="18"></mdicon>
          </button>
        </div>
      </div>
      <div class="cart-summary">
        <div class="summary-total">
          <span>TOTAL GENERAL:</span>
          <span class="total-price">${{ totalCarrito.toLocaleString('es-AR') }}</span>
        </div>
        <button @click="procesarPago" class="btn-checkout" :disabled="cargando">
          {{ cargando ? 'PROCESANDO...' : 'PROCEDER AL PAGO' }}
        </button>
      </div>
    </div>
  </section>
</template>
<style scoped>
.cart-section {
  background-color: #0f172a;
  min-height: 100vh;
  padding: 2.5rem;
  color: #f8fafc;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  box-sizing: border-box;
}

.header-container {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
  border-bottom: 1px solid #334155;
  padding-bottom: 1.2rem;
}

h3 {
  margin: 0;
  font-size: 1.6rem;
  font-weight: 600;
  letter-spacing: 1px;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  color: #f8fafc;
}

.icon-title {
  color: #facc15;
}

.btn-danger {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.6rem 1rem;
  font-size: 0.85rem;
  font-weight: 700;
  color: #fff;
  background-color: #ef4444;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  transition: background-color 0.2s ease;
}

.btn-danger:hover {
  background-color: #dc2626;
}

.empty-state {
  background-color: #1e293b;
  border: 1px dashed #475569;
  border-radius: 8px;
  padding: 3rem;
  text-align: center;
  color: #94a3b8;
  font-size: 1.1rem;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1.5rem;
}

.cart-items-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  margin-bottom: 2rem;
}

.cart-card {
  position: relative;
  background-color: #1e293b;
  border: 1px solid #334155;
  border-radius: 10px;
  padding: 1.25rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1.5rem;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
}

.product-thumb {
  width: 60px;
  height: 60px;
  object-fit: cover;
  border-radius: 6px;
  border: 1px solid #475569;
}

.col-info,
.col-price,
.col-qty,
.col-subtotal {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.label {
  font-size: 0.75rem;
  color: #94a3b8;
  font-weight: 700;
  letter-spacing: 0.5px;
}

.val {
  font-size: 0.95rem;
  color: #f8fafc;
  font-weight: 600;
}

.val-price {
  font-size: 1rem;
  color: #facc15;
  font-weight: 700;
}

.qty-controls {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  background-color: #0f172a;
  border: 1px solid #475569;
  border-radius: 6px;
  padding: 0.25rem 0.5rem;
}

.qty-btn {
  background: none;
  border: none;
  color: #f8fafc;
  font-weight: 700;
  cursor: pointer;
  font-size: 1rem;
}

.qty-btn:hover {
  color: #facc15;
}

.btn-delete {
  background-color: transparent;
  border: none;
  color: #ef4444;
  cursor: pointer;
  padding: 0.5rem;
  border-radius: 6px;
  transition: background-color 0.2s;
}

.btn-delete:hover {
  background-color: rgba(239, 68, 68, 0.1);
}

.cart-summary {
  background-color: #1e293b;
  border: 1px solid #334155;
  border-radius: 10px;
  padding: 1.5rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.summary-total {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
  font-size: 0.9rem;
  color: #94a3b8;
}

.total-price {
  font-size: 1.5rem;
  color: #facc15;
  font-weight: 800;
}

.btn-checkout {
  background-color: #facc15;
  color: #0f172a;
  border: none;
  padding: 0.85rem 2rem;
  font-weight: 800;
  border-radius: 6px;
  cursor: pointer;
  box-shadow: 0 4px 12px rgba(250, 204, 21, 0.2);
  transition: background-color 0.2s;
}

.btn-checkout:hover {
  background-color: #eab308;
}
</style>