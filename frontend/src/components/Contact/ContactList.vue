<script setup>
import { computed } from "vue";
import { useAuthStore } from "../../stores/auth";
import { useUiStore } from "../../stores/ui";

const props = defineProps({
    localInfo: {
        type: Object,
        required: true
    }
});

const emit = defineEmits(["abrirEdicion"]);
const authStore = useAuthStore();
const uiStore = useUiStore(); 

const esAdmin = computed(() => authStore.user?.rol === "admin" || authStore.esAdmin);
const isSidebarCollapsed = computed(() => uiStore.isSidebarCollapsed);

function obtenerTelefonoLimpio() {
    return String(props.localInfo.telefono || '').replace(/\D/g, '');
}

function hacerConsulta() {
    const telLimpio = obtenerTelefonoLimpio();
    window.open(`https://wa.me/549${telLimpio}?text=Hola,%20queria%20hacer%20una%20consulta`, "_blank");
}

function enviarComprobante() {
    const telLimpio = obtenerTelefonoLimpio();
    window.open(`https://wa.me/549${telLimpio}?text=Hola,%20adjunto%20comprobante%20de%20pago`, "_blank");
}

function comoLlegar() {
    window.open("https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3022.469420536756!2d-63.27505002415512!3d-40.751699071387684!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x95f6c7d932395e1f%3A0x3fab51de28ac727b!2sZona%20oil%20Lubricentro!5e0!3m2!1ses!2sus!4v1785165909703!5m2!1ses!2sus", "_blank");
}
</script>
<template>
    <div class="contact-content" :class="{ 'collapsed-sidebar': isSidebarCollapsed }">
        <div v-if="esAdmin" class="admin-bar">
            <button @click="emit('abrirEdicion')" class="btn-admin-edit">
                <mdicon name="cog" /> EDITAR DATOS Y CAMBIAR ESTADO
            </button>
        </div>
        <div class="contact-grid">
            <div class="col-left">
                <div class="map-container">
                    <iframe
                        src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3022.469420536756!2d-63.27505002415512!3d-40.751699071387684!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x95f6c7d932395e1f%3A0x3fab51de28ac727b!2sZona%20oil%20Lubricentro!5e0!3m2!1ses!2sus!4v1785165909703!5m2!1ses!2sus"
                        width="100%" height="150" style="border:0; border-radius:10px;" loading="lazy"></iframe>
                </div>
                <button @click="comoLlegar" class="info-btn">
                    <mdicon name="map-marker" /> CÓMO LLEGAR
                </button>
                <div class="info-btn">
                    <mdicon name="phone" /> {{ localInfo.telefono }}
                </div>
                <div class="info-btn">
                    <mdicon name="map-marker-outline" /> {{ localInfo.direccion }}
                </div>
                <div class="horarios-box">
                    <div class="horarios-title">
                        <mdicon name="clock-outline" /> HORARIOS
                    </div>
                    <p>{{ localInfo.horarios }}</p>
                </div>
            </div>
            <div class="col-right">
                <div class="status-box">
                    <div class="status-header">
                        <span>ESTADO DE ATENCIÓN:</span>
                        <span :class="['status-tag', localInfo.esta_abierto ? 'open' : 'closed']">
                            ● {{ localInfo.esta_abierto ? 'ABIERTO' : 'CERRADO' }}
                        </span>
                    </div>
                    <button @click="hacerConsulta" class="action-btn yellow">
                        <mdicon name="whatsapp" /> HACER CONSULTA
                    </button>
                    <button @click="enviarComprobante" class="action-btn dark">
                        <mdicon name="credit-card-outline" /> ENVIAR COMPROBANTE DE PAGO
                    </button>
                </div>
            </div>
        </div>
    </div>
</template>
<style scoped>
.contact-content {
    width: 100%;
    max-width: 1100px;
    margin-left: 240px;
    padding: 2rem;
    box-sizing: border-box;
    transition: margin-left 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.contact-content.collapsed-sidebar {
    margin-left: 75px;
}

.admin-bar {
    display: flex;
    justify-content: flex-end;
    margin-bottom: 1.5rem;
}

.btn-admin-edit {
    background-color: #1e1e20;
    color: #ffcc00;
    border: 1px solid #ffcc00;
    border-radius: 8px;
    padding: 0.6rem 1.2rem;
    font-size: 0.85rem;
    font-weight: 700;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 0.5rem;
    transition: all 0.2s ease;
}

.btn-admin-edit:hover {
    background-color: #ffcc00;
    color: #000000;
}

/* Layout de 2 columnas */
.contact-grid {
    display: flex;
    gap: 3rem;
    align-items: flex-start;
    justify-content: space-between;
}

.col-left {
    flex: 1;
    max-width: 320px;
    display: flex;
    flex-direction: column;
    gap: 1rem;
}

.col-right {
    flex: 1.2;
    display: flex;
    justify-content: center;
    align-items: center;
    margin-top: 1rem;
}

/* Columna Izquierda: Mapa y Botones de Info */
.map-container {
    width: 100%;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.5);
    margin-bottom: 0.5rem;
}

.info-btn {
    background-color: #242223;
    color: #ffffff;
    border: none;
    border-radius: 12px;
    padding: 0.9rem 1.2rem;
    font-size: 0.85rem;
    font-weight: 700;
    letter-spacing: 1px;
    display: flex;
    align-items: center;
    gap: 1rem;
    text-align: left;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.3);
}

button.info-btn {
    cursor: pointer;
    transition: background-color 0.2s;
}

button.info-btn:hover {
    background-color: #2d2a2b;
}

.info-btn :deep(svg) {
    color: #ffcc00;
    width: 20px !important;
    height: 20px !important;
}

/* Caja de Horarios */
.horarios-box {
    background-color: #242223;
    border-radius: 12px;
    padding: 1rem 1.2rem;
    color: #ffffff;
}

.horarios-title {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    font-size: 0.85rem;
    font-weight: 800;
    letter-spacing: 1px;
    margin-bottom: 0.5rem;
}

.horarios-title :deep(svg) {
    color: #ffcc00;
    width: 20px !important;
    height: 20px !important;
}

.horarios-box p {
    margin: 0;
    font-size: 0.8rem;
    color: #cccccc;
    line-height: 1.5;
    white-space: pre-line;
}

/* Columna Derecha: Tarjeta de Atención Neón */
.status-box {
    width: 100%;
    max-width: 450px;
    background-color: #121212;
    border: 2px solid #ffcc00;
    box-shadow: 0 0 25px rgba(255, 204, 0, 0.35);
    border-radius: 20px;
    padding: 2.5rem 2rem;
    display: flex;
    flex-direction: column;
    gap: 1.5rem;
    box-sizing: border-box;
}

.status-header {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.6rem;
    font-size: 0.85rem;
    font-weight: 700;
    letter-spacing: 1px;
    color: #aaaaaa;
}

.status-tag {
    font-weight: 900;
    font-size: 1rem;
}

.status-tag.open {
    color: #00ff66;
    text-shadow: 0 0 10px rgba(0, 255, 102, 0.5);
}

.status-tag.closed {
    color: #ff3333;
    text-shadow: 0 0 10px rgba(255, 51, 51, 0.5);
}

/* Botones Principales (Atención) */
.action-btn {
    width: 100%;
    padding: 0.9rem;
    border-radius: 12px;
    font-size: 0.85rem;
    font-weight: 900;
    letter-spacing: 1px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.8rem;
    cursor: pointer;
    transition: transform 0.15s ease, box-shadow 0.2s ease;
    border: none;
}

.action-btn:active {
    transform: scale(0.98);
}

.action-btn.yellow {
    background-color: #ffcc00;
    color: #000000;
    box-shadow: 0 0 15px rgba(255, 204, 0, 0.4);
}

.action-btn.yellow:hover {
    background-color: #e6b800;
}

.action-btn.dark {
    background-color: #242223;
    color: #ffcc00;
    border: 1px solid #ffcc00;
    box-shadow: 0 0 10px rgba(255, 204, 0, 0.2);
}

.action-btn.dark:hover {
    background-color: #2d2a2b;
}

.action-btn :deep(svg) {
    width: 20px !important;
    height: 20px !important;
}

/* Responsive para celulares */
@media (max-width: 768px) {

    .contact-content,
    .contact-content.collapsed-sidebar {
        margin-left: 0;
        padding: 1rem;
    }

    .contact-grid {
        flex-direction: column;
        align-items: center;
    }

    .col-left,
    .col-right {
        max-width: 100%;
        width: 100%;
    }
}
</style>