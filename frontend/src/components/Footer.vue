<script setup>
import { ref, onMounted, computed } from "vue";
import { useRouter } from "vue-router";
import { useCategoryStore } from "../stores/categories";
import { useUiStore } from "../stores/ui"; 
import ApiService from "../services/ApiService";

const router = useRouter();
const categoriesStore = useCategoryStore();
const uiStore = useUiStore(); 
const isSidebarCollapsed = computed(() => uiStore.isSidebarCollapsed); 
const localInfo = ref({
    telefono: "2920 856478",
    direccion: "San Javier, Río Negro",
    horarios: "Dom a Jue: 09:00 - 13:00 / 15:00 - 22:30\nVie: 09:00 - 13:00 / 15:00 - 19:00\nSáb: Cerrado"
});
const categorias = computed(() => categoriesStore.list_categories?.slice(0, 3) || []);
const telefonoLimpio = computed(() => String(localInfo.value.telefono || '').replace(/\D/g, ''));

async function cargarContacto() {
    try {
        const data = await apiService.getAll();
        if (data && data.length > 0) {
            localInfo.value = data[0];
        }
    } catch (error) {
        console.error("Error al obtener la información de contacto en el Footer:", error);
    }
}

onMounted(async () => {
    if (!categoriesStore.list_categories || categoriesStore.list_categories.length === 0) {
        await categoriesStore.listar();
    }
});

function irACategoria(categoriaId) {
    router.push({ name: "Products", query: { categoria: categoriaId } });
}

function irAContacto() {
    router.push({ name: "Contact" });
}

function abrirMapa() {
    window.open("https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3022.469420536756!2d-63.27505002415512!3d-40.751699071387684!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x95f6c7d932395e1f%3A0x3fab51de28ac727b!2sZona%20oil%20Lubricentro!5e0!3m2!1ses!2sus!4v1785165909703!5m2!1ses!2sus", "_blank");
}
</script>
<template>
    <footer class="footer-container" :class="{ 'collapsed-sidebar': isSidebarCollapsed }">
        <div class="footer-content">
            <div class="footer-brand">
                <h2>ZONA OIL</h2>
                <h3>LUBRICENTRO</h3>
                <div class="social-links">
                    <a href="https://instagram.com" target="_blank" title="Instagram">
                        <mdicon name="instagram" />
                    </a>
                    <a href="https://facebook.com" target="_blank" title="Facebook">
                        <mdicon name="facebook" />
                    </a>
                    <a :href="`https://wa.me/549${telefonoLimpio}`" target="_blank" title="WhatsApp">
                        <mdicon name="whatsapp" />
                    </a>
                </div>
            </div>
            <div class="footer-col">
                <h4>QUÉ VENDEMOS</h4>
                <ul class="interactive-list">
                    <li v-for="cat in categorias" :key="cat.id" @click="irACategoria(cat.id)" class="clickable-item">
                        {{ cat.nombre }}
                    </li>
                    <li @click="router.push({ name: 'Products' })" class="clickable-item show-all">
                        Ver todo el catálogo →
                    </li>
                </ul>
            </div>
            <div class="footer-col">
                <h4>AYUDA Y CONTACTO</h4>
                <ul class="interactive-list">
                    <li @click="irAContacto" class="clickable-item">
                        <mdicon name="phone" /> {{ localInfo.telefono }}
                    </li>
                    <li @click="abrirMapa" class="clickable-item">
                        <mdicon name="map-marker" /> {{ localInfo.direccion }}
                    </li>
                    <li @click="router.push({ name: 'MyOrders' })" class="clickable-item">
                        <mdicon name="package-variant" /> Ver mis pedidos
                    </li>
                </ul>
            </div>
            <div class="footer-col">
                <h4>HORARIOS DE ATENCIÓN</h4>
                <div class="info-text">
                    <mdicon name="clock-outline" />
                    <p class="horarios-render">{{ localInfo.horarios }}</p>
                </div>
                <p class="info-text subtext">
                    Retiro por local en el acto
                </p>
            </div>
        </div>
        <div class="footer-bottom">
            <p>© 2026 Zona Oil Lubricentro. Todos los derechos reservados ©</p>
        </div>
    </footer>
</template>
<style scoped>
/* CONTENEDOR PRINCIPAL DEL FOOTER */
.footer-container {
    width: auto;
    background-color: #1e1e1e;
    color: #ffffff;
    border-top: 2px solid #facc15;
    box-sizing: border-box;
    margin-left: 240px;
    transition: margin-left 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.footer-container.collapsed-sidebar {
    margin-left: 75px;
}

/* ESTRUCTURA EN COLUMNAS HORIZONTALES */
.footer-content {
    max-width: 1200px;
    margin: 0 auto;
    padding: 2.5rem 2rem 2rem 2rem;
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 2rem;
    align-items: start;
}

/* COLUMNAS CON ALINEACIÓN A LA IZQUIERDA PAREJA */
.footer-col,
.footer-brand {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    text-align: left;
}

/* MARCA Y REDES SOCIALES (COLUMNA 1) */
.footer-brand h2 {
    color: #facc15;
    font-size: 1.5rem;
    font-weight: 900;
    margin: 0;
    letter-spacing: 1px;
}

.footer-brand h3 {
    color: #facc15;
    font-size: 0.75rem;
    font-weight: 800;
    margin: 0 0 1.5rem 0;
    letter-spacing: 2px;
}

.social-links {
    display: flex;
    gap: 1.25rem;
    align-items: center;
}

.social-links a {
    color: #facc15;
    text-decoration: none;
    font-size: 1.2rem;
    display: flex;
    align-items: center;
    transition: transform 0.2s ease, opacity 0.2s ease;
}

.social-links a:hover {
    opacity: 0.8;
    transform: translateY(-2px);
}

/* TÍTULOS DE CADA COLUMNA */
.footer-col h4 {
    color: #ffffff;
    font-size: 0.95rem;
    font-weight: 700;
    margin: 0 0 1rem 0;
    letter-spacing: 0.5px;
    text-align: left;
    width: 100%;
}

/* LISTAS INTERACTIVAS */
.interactive-list {
    list-style: none;
    padding: 0;
    margin: 0;
    width: 100%;
}

.clickable-item {
    color: #a1a1aa;
    font-size: 0.85rem;
    margin-bottom: 0.75rem;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 0.6rem;
    transition: color 0.2s ease;
    line-height: 1.2;
}

.clickable-item:hover {
    color: #facc15;
}

.clickable-item :deep(svg) {
    color: #facc15;
    width: 18px !important;
    height: 18px !important;
}

.show-all {
    color: #facc15;
    font-weight: 600;
    margin-top: 0.8rem;
}

/* TEXTOS DE INFORMACIÓN Y HORARIOS */
.info-text {
    color: #a1a1aa;
    font-size: 0.85rem;
    margin: 0 0 0.5rem 0;
    line-height: 1.6;
    display: flex;
    align-items: flex-start;
    gap: 0.6rem;
    text-align: left;
}

.info-text :deep(svg) {
    color: #facc15;
    width: 18px !important;
    height: 18px !important;
    margin-top: 2px;
}

.horarios-render {
    margin: 0;
    white-space: pre-line;
}

.subtext {
    font-size: 0.75rem;
    color: #71717a;
    margin-left: 1.8rem;
}

/* BARRA INFERIOR DE COPYRIGHT */
.footer-bottom {
    background-color: #27272a;
    text-align: center;
    padding: 0.75rem 1rem;
    border-top: 1px solid #3f3f46;
}

.footer-bottom p {
    margin: 0;
    color: #a1a1aa;
    font-size: 0.75rem;
}

/* RESPONSIVE */
@media (max-width: 768px) {

    .footer-container,
    .footer-container.collapsed-sidebar {
        margin-left: 0;
    }

    .footer-content {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media (max-width: 480px) {
    .footer-content {
        grid-template-columns: 1fr;
    }
}
</style>