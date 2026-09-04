<script setup>
import { reactive, ref } from 'vue';
import { useRouter } from 'vue-router';
import { useReviewStore } from '../../stores/reviews';

const router = useRouter();
const reviewStore = useReviewStore();
const new_review = reactive({
    estrellas: 0,
    comentario: "",
    imagen: ""
});
const previewImagen = ref(null);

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

async function guardarResena() {
    if (new_review.estrellas === 0) {
        alert("Por favor selecciona una calificación de 1 a 5 estrellas.");
        return;
    }

    const payload = {
        calificacion: new_review.estrellas,
        comentario: new_review.comentario,
        imagen: new_review.imagen
    };

    const res = await reviewStore.crear(payload);
    if (res) {
        router.push({ name: 'Reviews' });
    }
}

function volver() {
    router.back();
}
</script>
<template>
    <div class="form-container">
        <div class="form-header">
            <h2>CREAR RESEÑA</h2>
            <button @click="volver" class="btn-volver">VOLVER &gt;</button>
        </div>
        <form @submit.prevent="guardarResena" class="form-card">
            <div class="form-group center">
                <label class="section-label">CALIFICAR</label>
                <div class="stars-picker">
                    <mdicon v-for="star in 5" :key="star" name="star"
                        :class="['star-icon', star <= new_review.estrellas ? 'active' : 'inactive']"
                        @click="seleccionarCalificacion(star)" />
                </div>
            </div>
            <div class="form-group center">
                <label class="section-label">COMENTARIO</label>
                <textarea v-model="new_review.comentario" placeholder="DEJA TU RESEÑA" rows="3" class="custom-textarea"
                    required></textarea>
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
                    {{ reviewStore.loading ? 'PUBLICANDO...' : 'PUBLICAR RESEÑA' }}
                </button>
            </div>
        </form>
    </div>
</template>
<style scoped>
.form-container {
    background-color: #0f172a;
    min-height: 80vh;
    padding: 2.5rem;
    color: #f8fafc;
    display: flex;
    flex-direction: column;
    align-items: center;
}

.form-header {
    width: 100%;
    max-width: 650px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 2rem;
}

.form-header h2 {
    font-size: 2rem;
    font-weight: 800;
    letter-spacing: 1px;
    margin: 0;
}

.btn-volver {
    background: none;
    border: none;
    color: #94a3b8;
    font-weight: 700;
    cursor: pointer;
}

.form-card {
    width: 100%;
    max-width: 650px;
    display: flex;
    flex-direction: column;
    gap: 2rem;
}

.form-group.center {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.75rem;
}

.section-label {
    font-size: 0.9rem;
    font-weight: 800;
    letter-spacing: 1px;
    color: #f8fafc;
}

.optional {
    font-size: 0.75rem;
    color: #94a3b8;
    font-weight: 400;
}

.stars-picker {
    display: flex;
    gap: 0.5rem;
}

.star-icon {
    font-size: 2rem;
    cursor: pointer;
    transition: transform 0.15s ease, color 0.15s ease;
}

.star-icon:hover {
    transform: scale(1.2);
}

.star-icon.active {
    color: #facc15;
}

.star-icon.inactive {
    color: #334155;
}

.custom-textarea {
    width: 100%;
    max-width: 500px;
    background-color: transparent;
    border: 1px solid #475569;
    border-radius: 8px;
    padding: 0.8rem 1rem;
    color: #f8fafc;
    font-family: inherit;
    font-size: 0.9rem;
    text-align: center;
    outline: none;
    resize: vertical;
}

.custom-textarea:focus {
    border-color: #facc15;
    box-shadow: 0 0 8px rgba(250, 204, 21, 0.2);
}

.upload-box {
    cursor: pointer;
    display: flex;
    justify-content: center;
    align-items: center;
    width: 80px;
    height: 60px;
    border: 1px dashed #475569;
    border-radius: 8px;
    transition: border-color 0.2s;
}

.upload-box:hover {
    border-color: #facc15;
}

.file-input {
    display: none;
}

.icon-upload {
    color: #f8fafc;
}

.image-preview {
    width: 100%;
    height: 100%;
    object-fit: cover;
    border-radius: 8px;
}

.form-actions {
    display: flex;
    justify-content: center;
    margin-top: 1rem;
}

.btn-submit-neon {
    background-color: #facc15;
    color: #0f172a;
    border: none;
    padding: 0.85rem 2.5rem;
    font-weight: 800;
    border-radius: 20px;
    cursor: pointer;
    box-shadow: 0 0 15px rgba(250, 204, 21, 0.4);
    transition: transform 0.2s;
}

.btn-submit-neon:hover {
    transform: scale(1.03);
}
</style>