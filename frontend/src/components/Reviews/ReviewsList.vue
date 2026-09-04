<script setup>
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { storeToRefs } from 'pinia';
import { useReviewStore } from '../../stores/reviews';
import { useAuthStore } from '../../stores/auth';

const router = useRouter();
const reviewStore = useReviewStore();
const authStore = useAuthStore();
const { reviews, loading } = storeToRefs(reviewStore);
const { listar, eliminar } = reviewStore;
const idConfirmandoBorrado = ref(null);
const promedioGeneral = computed(() => {
    if (!reviews.value || reviews.value.length === 0) return "0.0";
    const suma = reviews.value.reduce((acc, r) => acc + (r.calificacion || r.puntuacion || 0), 0);
    return (suma / reviews.value.length).toFixed(1);
});

function esPropietario(usuarioId) {
    return authStore.user?.id === usuarioId || authStore.esAdmin;
}

function volver() {
    router.back();
}

function irACrear() {
    router.push({ name: 'ReviewsCreate' });
}

function irAEditar(id) {
    router.push({ name: 'ReviewsEdit', params: { id } });
}

function solicitarBorrado(id) {
    idConfirmandoBorrado.value = id;
}

function cancelarBorrado() {
    idConfirmandoBorrado.value = null;
}

async function confirmarBorrado(id) {
    await eliminar(id);
    idConfirmandoBorrado.value = null;
}

onMounted(async () => {
    if (listar) {
        await listar();
    }
});
</script>
<template>
    <div class="reviews-page-container">
        <div class="reviews-header">
            <h2 class="title-glow">RESEÑAS</h2>
            <button @click="volver" class="btn-volver">VOLVER &gt;</button>
        </div>
        <div class="reviews-subbar">
            <div class="badge-promedio">
                <span>PROMEDIO GENERAL: {{ promedioGeneral }} / 5.0</span>
                <mdicon name="star" class="icon-star-gold" />
            </div>
            <button @click="irACrear" class="btn-neon-yellow">
                CREAR RESEÑA
            </button>
        </div>
        <div v-if="loading" class="state-msg">
            Cargando reseñas...
        </div>
        <div v-else class="reviews-grid">
            <div v-for="item in reviews" :key="item.id" class="review-card">
                <div v-if="idConfirmandoBorrado === item.id" class="card-delete-overlay">
                    <p class="delete-title">¿DESEA ELIMINAR?</p>
                    <div class="delete-actions">
                        <button @click="cancelarBorrado" class="btn-cancel">CANCELAR</button>
                        <button @click="confirmarBorrado(item.id)" class="btn-confirm">CONFIRMAR</button>
                    </div>
                </div>
                <template v-else>
                    <div v-if="esPropietario(item.usuario_id || item.usuario?.id)" class="card-actions">
                        <button @click="irAEditar(item.id)" class="btn-action edit" title="Editar">
                            <mdicon name="pencil" size="16" />
                        </button>
                        <button @click="solicitarBorrado(item.id)" class="btn-action delete" title="Eliminar">
                            <mdicon name="trash-can" size="16" />
                        </button>
                    </div>
                    <div class="avatar-circle">
                        <mdicon name="account" size="36" />
                    </div>
                    <h4 class="author-name">{{ item.usuario_nombre || item.usuario?.nombre || 'Sofía G.' }}</h4>
                    <p class="comment-text">{{ item.comentario }}</p>
                    <div class="card-footer">
                        <div class="stars-row">
                            <mdicon v-for="star in 5" :key="star" name="star"
                                :class="star <= (item.calificacion || item.puntuacion) ? 'star-filled' : 'star-empty'" />
                        </div>
                        <span class="review-date">{{ item.fecha || '23/07/26' }}</span>
                    </div>
                </template>
            </div>
        </div>
    </div>
</template>
<style scoped>
.reviews-page-container {
    background-color: #0e0e11;
    min-height: 100vh;
    padding: 3rem 2rem;
    color: #ffffff;
    font-family: inherit;
}

.reviews-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 2rem;
}

.title-glow {
    font-size: 2.2rem;
    font-weight: 900;
    letter-spacing: 2px;
    margin: 0;
    text-shadow: 0 0 15px rgba(255, 255, 255, 0.3);
}

.btn-volver {
    background: none;
    border: none;
    color: #a0a0ab;
    font-size: 0.95rem;
    font-weight: 800;
    letter-spacing: 1px;
    cursor: pointer;
    transition: color 0.2s;
}

.btn-volver:hover {
    color: #ffffff;
}

/* Subbar */
.reviews-subbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 3rem;
}

.badge-promedio {
    background-color: #16151a;
    border: 1px solid #ffcc00;
    box-shadow: 0 0 12px rgba(255, 204, 0, 0.25);
    padding: 0.65rem 1.4rem;
    border-radius: 12px;
    display: flex;
    align-items: center;
    gap: 0.6rem;
    font-weight: 800;
    font-size: 0.85rem;
    letter-spacing: 0.8px;
}

.icon-star-gold {
    color: #ffcc00;
}

/* Botón Neón */
.btn-neon-yellow {
    background: #ffcc00;
    color: #000000;
    border: none;
    padding: 0.75rem 1.8rem;
    font-weight: 900;
    font-size: 0.85rem;
    letter-spacing: 1px;
    border-radius: 10px;
    cursor: pointer;
    box-shadow: 0 0 18px rgba(255, 204, 0, 0.5);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.btn-neon-yellow:hover {
    transform: scale(1.04);
    box-shadow: 0 0 25px rgba(255, 204, 0, 0.75);
}

/* Grilla y Tarjetas */
.reviews-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 2rem;
}

.review-card {
    position: relative;
    background-color: #231f20;
    border: 1px solid #332f38;
    border-radius: 16px;
    padding: 1.8rem 1.5rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    min-height: 280px;
    justify-content: space-between;
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5);
}

/* Íconos de edición */
.card-actions {
    position: absolute;
    top: 14px;
    right: 14px;
    display: flex;
    gap: 0.5rem;
}

.btn-action {
    background: none;
    border: none;
    cursor: pointer;
    padding: 2px;
}

.btn-action.edit {
    color: #ffcc00;
}

.btn-action.delete {
    color: #ef4444;
}

/* Avatar */
.avatar-circle {
    width: 65px;
    height: 65px;
    background-color: #38333f;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #ffffff;
    box-shadow: 0 0 12px rgba(255, 255, 255, 0.15);
    margin-top: 0.5rem;
}

.author-name {
    margin: 0.6rem 0;
    font-size: 1.1rem;
    font-weight: 800;
}

.comment-text {
    font-size: 0.85rem;
    color: #c4c0cc;
    line-height: 1.5;
    margin-bottom: 1.2rem;
}

.card-footer {
    width: 100%;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.stars-row {
    display: flex;
    gap: 3px;
}

.star-filled {
    color: #ffcc00;
}

.star-empty {
    color: #4a4750;
}

.review-date {
    font-size: 0.72rem;
    color: #7b7785;
}

/* OVERLAY DE ELIMINACIÓN (Fiel a la imagen 4) */
.card-delete-overlay {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    height: 100%;
    width: 100%;
    gap: 1.5rem;
}

.delete-title {
    font-weight: 900;
    font-size: 1rem;
    letter-spacing: 1px;
    color: #ffffff;
}

.delete-actions {
    display: flex;
    gap: 1rem;
}

.btn-cancel {
    background-color: #ff0000;
    color: #ffffff;
    border: none;
    padding: 0.6rem 1.2rem;
    border-radius: 8px;
    font-weight: 900;
    font-size: 0.8rem;
    cursor: pointer;
    box-shadow: 0 0 10px rgba(255, 0, 0, 0.4);
}

.btn-confirm {
    background-color: #ffcc00;
    color: #000000;
    border: none;
    padding: 0.6rem 1.2rem;
    border-radius: 8px;
    font-weight: 900;
    font-size: 0.8rem;
    cursor: pointer;
    box-shadow: 0 0 10px rgba(255, 204, 0, 0.4);
}

.state-msg {
    text-align: center;
    padding: 4rem;
    color: #7b7785;
}
</style>