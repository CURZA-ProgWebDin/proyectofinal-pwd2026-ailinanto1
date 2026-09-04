<script setup>
import { onMounted, ref, computed } from "vue";
import { storeToRefs } from "pinia";
import { useProductStore } from "../../stores/products";
import { useCartStore } from "../../stores/cart";
import { useUiStore } from "../../stores/ui";
import { useAuthStore } from "../../stores/auth";

const uiStore = useUiStore();
const isSidebarCollapsed = computed(() => uiStore.isSidebarCollapsed);
const productStore = useProductStore();
const { listar } = productStore;
const { products } = storeToRefs(productStore);
const cartStore = useCartStore();
const authStore = useAuthStore();

const cargando = ref(true);
const busqueda = ref("");
const categoriaActiva = ref("");
const favoritos = ref([]);

const list_products = computed(() => {
    if (!products.value || products.value.length === 0) {
        return [];
    } else {
        return products.value.map((product) => {
            return {
                id: product.id,
                nombre: product.nombre,
                precio: product.precio,
                stock: product.stock,
                descripcion: product.descripcion,
                imagen: product.imagen,
                categoria: product.categoria?.nombre ? product.categoria.nombre.toUpperCase() : "OTROS"
            };
        });
    }
});

const categorias = computed(() => {
    const listaCategorias = list_products.value.map(p => p.categoria);
    const unicas = [...new Set(listaCategorias)];
    if (unicas.length > 0 && (!categoriaActiva.value || !unicas.includes(categoriaActiva.value))) {
        categoriaActiva.value = unicas[0];
    }
    return unicas;
});

const productosFiltrados = computed(() => {
    return list_products.value.filter(prod =>
        prod.nombre.toLowerCase().includes(busqueda.value.toLowerCase())
    );
});

function getProductosPorCategoria(cat) {
    return productosFiltrados.value.filter(
        (p) => p.categoria === cat
    );
}

function irACategoria(cat) {
    categoriaActiva.value = cat;
    const seccion = document.getElementById(`categoria-${cat}`);
    if (seccion) {
        seccion.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });
    }
}

function agregarAlCarrito(producto) {
    if (!authStore.user && !authStore.isAuthenticated) {
        alert("Debes iniciar sesión para gestionar tu carrito");
        return;
    }
    cartStore.agregarAlCarrito(producto);
}

function toggleFavorito(productoId) {
    if (!authStore.user && !authStore.isAuthenticated) {
        alert("Debes iniciar sesión para guardar productos en favoritos");
        return;
    }

    const index = favoritos.value.indexOf(productoId);
    if (index === -1) {
        favoritos.value.push(productoId);
    } else {
        favoritos.value.splice(index, 1);
    }
}

function esFavorito(productoId) {
    return favoritos.value.includes(productoId);
}

onMounted(async () => {
    await listar();
    cargando.value = false;
});
</script>

<template>
    <div class="catalog-layout" :class="{ 'collapsed-sidebar': isSidebarCollapsed }">
        <header class="top-bar">
            <div class="search-box">
                <input type="text" v-model="busqueda" placeholder="Buscar producto..." />
                <mdicon name="magnify" class="search-icon" />
            </div>
            <div class="category-buttons">
                <button v-for="cat in categorias" :key="cat" class="cat-btn"
                    :class="{ active: categoriaActiva === cat }" @click="irACategoria(cat)">
                    {{ cat }}
                </button>
            </div>
        </header>

        <main class="catalog-content">
            <template v-if="list_products.length === 0 && !cargando">
                <div class="empty-state">
                    <p>No hay productos disponibles en este momento.</p>
                </div>
            </template>
            <template v-else>
                <section v-for="cat in categorias" :key="cat" :id="'categoria-' + cat" class="category-section"
                    :class="{ 'featured-category': categoriaActiva === cat }">
                    <h2 class="category-title">{{ cat }}</h2>
                    <div class="products-grid">
                        <div v-for="prod in getProductosPorCategoria(cat)" :key="prod.id" class="product-card">
                            <div class="image-box">
                                <img :src="prod.imagen || '/placeholder.png'" :alt="prod.nombre" />
                            </div>
                            <span class="product-name">{{ prod.nombre }}</span>
                            <span class="product-price">${{ prod.precio }}</span>
                            <div class="card-actions">
                                <button @click="agregarAlCarrito(prod)" class="btn-cart" title="Añadir al carrito">
                                    <mdicon name="cart" />
                                </button>
                                <button @click="toggleFavorito(prod.id)" class="btn-fav"
                                    :class="{ active: esFavorito(prod.id) }" title="Favorito">
                                    <mdicon :name="esFavorito(prod.id) ? 'heart' : 'heart-outline'" />
                                </button>
                            </div>
                        </div>
                    </div>
                    <div v-if="categoriaActiva === cat" class="more-container">
                        <button class="btn-more">
                            <mdicon name="plus" />
                        </button>
                    </div>
                </section>
            </template>
        </main>
    </div>
</template>

<style scoped>
.catalog-layout {
    display: flex;
    flex-direction: column;
    gap: 1.5rem;
    padding: 2rem;
    margin-left: 240px;
    background-color: #0a0a0a;
    min-height: 100vh;
    color: #ffffff;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    box-sizing: border-box;
    transition: margin-left 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.catalog-layout.collapsed-sidebar {
    margin-left: 75px;
}

.top-bar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 1.5rem;
    background-color: #121212;
    padding: 1rem 1.5rem;
    border-radius: 12px;
    border: 1px solid #1e293b;
    position: sticky;
    top: 1rem;
    z-index: 100;
}

.search-box {
    position: relative;
    display: flex;
    align-items: center;
    min-width: 250px;
    flex: 1;
}

.search-box input {
    width: 100%;
    background-color: #ffffff;
    border: none;
    border-radius: 20px;
    padding: 0.5rem 2.2rem 0.5rem 0.9rem;
    font-size: 0.85rem;
    color: #000;
    outline: none;
}

.search-icon {
    position: absolute;
    right: 10px;
    color: #444;
}

.category-buttons {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    overflow-x: auto;
    padding-bottom: 2px;
}

.cat-btn {
    background-color: #ffffff;
    color: #000000;
    font-weight: 800;
    font-size: 0.85rem;
    border: none;
    border-radius: 20px;
    padding: 0.5rem 1.2rem;
    cursor: pointer;
    letter-spacing: 1px;
    white-space: nowrap;
    transition: all 0.2s;
}

.cat-btn.active,
.cat-btn:hover {
    background-color: #ffcc00;
    box-shadow: 0 0 10px rgba(255, 204, 0, 0.5);
}

.catalog-content {
    display: flex;
    flex-direction: column;
    gap: 2.5rem;
}

.empty-state {
    background-color: #1a1a1a;
    border: 1px dashed #444;
    border-radius: 8px;
    padding: 3rem;
    text-align: center;
    color: #aaa;
    font-size: 1.1rem;
}

.category-section {
    padding: 1.5rem;
    border-radius: 16px;
    transition: all 0.3s ease;
    scroll-margin-top: 6rem;
}

.category-section.featured-category {
    border: 2px solid #ffcc00;
    box-shadow: 0 0 20px rgba(255, 204, 0, 0.35);
    background-color: #121212;
}

.category-title {
    text-align: center;
    font-size: 1.4rem;
    font-weight: 800;
    letter-spacing: 2px;
    margin-top: 0;
    margin-bottom: 1.5rem;
}

.products-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(130px, 1fr));
    gap: 1.2rem;
}

.product-card {
    background-color: #1e1e20;
    border-radius: 12px;
    padding: 0.8rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
}

.image-box {
    width: 100%;
    height: 90px;
    background-color: #ffffff;
    border-radius: 8px;
    display: flex;
    justify-content: center;
    align-items: center;
    overflow: hidden;
    margin-bottom: 0.5rem;
}

.image-box img {
    max-width: 85%;
    max-height: 85%;
    object-fit: contain;
}

.product-name {
    font-size: 0.75rem;
    font-weight: 700;
    color: #dddddd;
    text-transform: uppercase;
}

.product-price {
    font-size: 0.85rem;
    font-weight: 800;
    margin: 0.3rem 0;
}

.card-actions {
    display: flex;
    gap: 0.6rem;
    align-items: center;
    justify-content: center;
    margin-top: 0.4rem;
}

.btn-cart {
    background-color: #ffcc00;
    color: #000000;
    border: none;
    border-radius: 50%;
    width: 24px;
    height: 24px;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    padding: 0;
    transition: transform 0.15s ease, background-color 0.2s ease;
}

.btn-cart :deep(svg) {
    width: 14px !important;
    height: 14px !important;
}

.btn-cart:hover {
    background-color: #e6b800;
    transform: scale(1.08);
}

.btn-cart:active {
    transform: scale(0.92);
}

.btn-fav {
    background: transparent;
    border: none;
    color: #777777;
    cursor: pointer;
    padding: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: color 0.2s ease, transform 0.15s ease;
}

.btn-fav :deep(svg) {
    width: 18px !important;
    height: 18px !important;
}

.btn-fav:hover,
.btn-fav.active {
    color: #ff3366;
    transform: scale(1.08);
}

.more-container {
    display: flex;
    justify-content: center;
    margin-top: 1rem;
}

.btn-more {
    background-color: #1e1e20;
    border: 1px solid #ffcc00;
    color: #ffcc00;
    border-radius: 50%;
    width: 32px;
    height: 32px;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
}
</style>