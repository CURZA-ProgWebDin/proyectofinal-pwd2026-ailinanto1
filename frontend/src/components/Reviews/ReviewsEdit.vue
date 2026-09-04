<script setup>
import { reactive, ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { storeToRefs } from 'pinia';
import { useReviewStore } from '../../stores/reviews';

const route = useRoute();
const router = useRouter();
const reviewStore = useReviewStore();
const { reviewDetail } = storeToRefs(reviewStore);
const new_review = reactive({
    id: null,
    estrellas: 0,
    comentario: "",
    imagen: ""
});
const previewImagen = ref(null);

onMounted(async () => {
    const reviewId = route.params.id;
    if (reviewId) {
        await reviewStore.buscarUno(reviewId);
        if (reviewDetail.value) {
            new_review.id = reviewDetail.value.id;
            new_review.estrellas = reviewDetail.value.calificacion || reviewDetail.value.puntuacion || 0;
            new_review.comentario = reviewDetail.value.comentario || '';
            if (reviewDetail.value.imagen) {
                new_review.imagen = reviewDetail.value.imagen;
                previewImagen.value = reviewDetail.value.imagen;
            }
        }
    }
});

function seleccionarCalificacion(valor) {
    new_review.estrellas = valor;
}

function manejarImagen(event) {
    const file = event.target.files[0];
    if (file) {
        new_review.imagen = file;
        previewImagen.value = URL.createObjectURL(file);
    }
}

async function actualizarResena() {
    const payload = {
        calificacion: new_review.estrellas,
        comentario: new_review.comentario,
        imagen: new_review.imagen
    };

    const res = await reviewStore.actualizar(new_review.id, payload);
    if (res) {
        router.push({ name: 'Reviews' });
    }
}

function volver() {
    router.push({ name: 'Reviews' });
}
</script>
<template>
    <div class="form-container">
        <div class="form-header">
            <h2>EDITAR RESEÑA</h2>
            <button @click="volver" class="btn-volver">VOLVER &gt;</button>
        </div>
        <form @submit.prevent="actualizarResena" class="form-card">
            <div class="form-group center">
                <label class="section-label">CALIFICACIÓN</label>
                <div class="stars-picker">
                    <mdicon v-for="star in 5" :key="star" name="star"
                        :class="['star-icon', star <= new_review.estrellas ? 'active' : 'inactive']"
                        @click="seleccionarCalificacion(star)" />
                </div>
            </div>
            <div class="form-group center">
                <label class="section-label">COMENTARIO</label>
                <textarea v-model="new_review.comentario" rows="3" class="custom-textarea" required></textarea>
            </div>
            <div class="form-group center">
                <label class="section-label">IMAGEN <span class="optional">(OPCIONAL)</span></label>
                <label class="upload-box">
                    <input type="file" @change="manejarImagen" accept="image/*" class="file-input" />
                    <img v-if="previewImagen" :src="previewImagen" class="image-preview" />
                    <mdicon v-else name="image-outline" size="36" class="icon-upload" />
                </label>
            </div>
            <div class="form-actions">
                <button type="submit" class="btn-submit-neon" :disabled="reviewStore.loading">
                    {{ reviewStore.loading ? 'GUARDANDO...' : 'EDITAR RESEÑA' }}
                </button>
            </div>
        </form>
    </div>
</template>
<style scoped>
@import './ReviewCreate.vue';
</style>