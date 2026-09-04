<script setup>
import { onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { storeToRefs } from 'pinia';
import { useReviewStore } from '../../stores/reviews';

const router = useRouter();
const reviewStore = useReviewStore();
const { reviews } = storeToRefs(reviewStore);
const { listar } = reviewStore;

function irACrear() {
    router.push({ name: 'ReviewsCreate' });
}

function irATodas() {
    router.push({ name: 'ReviewList' });
}

onMounted(async () => {
    if (listar) {
        await listar();
    }
});
</script>
<template>
    <section class="home-reviews-container">
        <h2 class="section-title">RESEÑAS</h2>
        <div v-if="!reviews || reviews.length === 0" class="empty-home-reviews">
            <button @click="irACrear" class="btn-neon-yellow">
                CREAR RESEÑA
            </button>
        </div>
        <div v-else class="reviews-content-wrapper">
            <div class="top-action">
                <button @click="irACrear" class="btn-neon-yellow">
                    CREAR RESEÑA
                </button>
            </div>
            <div class="reviews-grid">
                <div v-for="item in reviews.slice(0, 3)" :key="item.id" class="review-card">
                    <div class="stars-row">
                        <mdicon v-for="star in 5" :key="star" name="star"
                            :class="star <= (item.calificacion || item.puntuacion) ? 'star-filled' : 'star-empty'" />
                    </div>
                    <p class="comment-text">"{{ item.comentario }}"</p>
                    <span class="author-name">— {{ item.usuario_nombre || item.usuario?.nombre || 'Cliente' }}</span>
                </div>
            </div>
            <div class="bottom-action">
                <button @click="irATodas" class="btn-neon-yellow big-btn">
                    VER TODAS LAS RESEÑAS
                </button>
            </div>
        </div>
    </section>
</template>
<style scoped>
.home-reviews-container {
    padding: 3rem 1.5rem;
    text-align: center;
    background-color: #0b0b0e;
    color: #ffffff;
}

.section-title {
    font-size: 2.2rem;
    font-weight: 900;
    letter-spacing: 2px;
    margin-bottom: 2rem;
    text-shadow: 0 0 10px rgba(255, 255, 255, 0.2);
}

.empty-home-reviews {
    display: flex;
    justify-content: center;
    padding: 2rem 0;
}

.reviews-content-wrapper {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 2.5rem;
    max-width: 1200px;
    margin: 0 auto;
}

.top-action {
    width: 100%;
    display: flex;
    justify-content: flex-end;
}

.reviews-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 2rem;
    width: 100%;
}

.review-card {
    background-color: #231f20;
    border-radius: 14px;
    padding: 2rem 1.5rem;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    text-align: left;
    min-height: 200px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.4);
}

.stars-row {
    display: flex;
    gap: 4px;
    margin-bottom: 1rem;
}

.star-filled {
    color: #ffcc00;
}

.star-empty {
    color: #4a4750;
}

.comment-text {
    font-size: 0.9rem;
    color: #e2e8f0;
    line-height: 1.5;
    flex-grow: 1;
}

.author-name {
    font-size: 0.9rem;
    font-weight: 700;
    color: #ffcc00;
    margin-top: 1rem;
}

/* Botones Neón */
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

.big-btn {
    padding: 1rem 2.5rem;
    font-size: 0.95rem;
}
</style>