<script setup>
import { useRouter } from 'vue-router';
import { reactive, ref, onMounted } from 'vue';
import { storeToRefs } from 'pinia';
import { useAuthStore } from '../../stores/auth';

const router = useRouter();
const authStore = useAuthStore();
const { auth_user } = storeToRefs(authStore);
const cargando = ref(false);
const form = reactive({
    nombre: '',
    email: '',
    dni: '',
    telefono: ''
});

onMounted(() => {
    if (auth_user.value) {
        form.nombre = auth_user.value.nombre || '';
        form.email = auth_user.value.email || '';
        form.dni = auth_user.value.dni || '';
        form.telefono = auth_user.value.telefono || '';
    }
});

async function guardarCambios() {
    cargando.value = true;
    try {
        await authStore.updateUser(form);
        router.push({ name: 'Profile' });
    } catch (error) {
        console.error("Error al actualizar perfil:", error);
    } finally {
        cargando.value = false;
    }
}
</script>
<template>
    <div class="form-container">
        <form @submit.prevent="guardarCambios" class="custom-form">
            <button type="button" @click="router.push({ name: 'Profile' })" class="cancel-btn" title="Cancelar">
                <mdicon name="close" size="18"></mdicon>
            </button>
            <h2>EDITAR PERFIL</h2>
            <div class="form-group">
                <label>NOMBRE</label>
                <div class="input-wrapper">
                    <input type="text" v-model="form.nombre" required />
                    <mdicon name="account" class="input-icon" />
                </div>
            </div>
            <div class="form-group">
                <label>EMAIL</label>
                <div class="input-wrapper">
                    <input type="email" v-model="form.email" required />
                    <mdicon name="email" class="input-icon" />
                </div>
            </div>
            <div class="form-group">
                <label>DNI</label>
                <div class="input-wrapper">
                    <input type="text" v-model="form.dni" required />
                    <mdicon name="card-account-details" class="input-icon" />
                </div>
            </div>
            <div class="form-group">
                <label>TELÉFONO</label>
                <div class="input-wrapper">
                    <input type="telefono" v-model="form.telefono" />
                    <mdicon name="phone" class="input-icon" />
                </div>
            </div>
            <button type="submit" class="submit-btn" :disabled="cargando">
                {{ cargando ? 'GUARDANDO...' : 'ACEPTAR CAMBIOS' }}
            </button>
        </form>
    </div>
</template>
<style scoped>
.form-container {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 85vh;
    padding: 20px;
    background-color: #0d0d0d;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    box-sizing: border-box;
}

.custom-form {
    position: relative;
    background: #121212;
    padding: 40px 30px 30px 30px;
    border-radius: 20px;
    box-shadow: 0 0 25px rgba(255, 204, 0, 0.45);
    width: 100%;
    max-width: 420px;
    box-sizing: border-box;
    border: 2px solid #ffcc00;
}

h2 {
    margin-top: 0;
    margin-bottom: 24px;
    color: #ffffff;
    text-align: center;
    font-size: 20px;
    font-weight: 900;
    letter-spacing: 1.5px;
}

.form-group {
    display: flex;
    flex-direction: column;
    margin-bottom: 18px;
}

label {
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 6px;
    color: #cccccc;
    letter-spacing: 0.5px;
}

.input-wrapper {
    position: relative;
    display: flex;
    align-items: center;
}

.input-wrapper input {
    padding: 12px 40px 12px 12px;
    border: 1px solid #2c2c2e;
    border-radius: 8px;
    font-size: 14px;
    color: #ffffff;
    background-color: #1c1c1e;
    transition: all 0.3s ease;
    outline: none;
    width: 100%;
    box-sizing: border-box;
}

.input-wrapper input:focus {
    border-color: #ffcc00;
    box-shadow: 0 0 8px rgba(255, 204, 0, 0.4);
}

.input-icon {
    position: absolute;
    right: 12px;
    color: #ffcc00;
}

.submit-btn {
    width: 100%;
    padding: 14px;
    background-color: #ffcc00;
    color: #000000;
    border: none;
    border-radius: 20px;
    font-size: 14px;
    font-weight: 900;
    letter-spacing: 0.5px;
    cursor: pointer;
    transition: background-color 0.2s ease, transform 0.1s ease;
    margin-top: 10px;
    box-shadow: 0 0 12px rgba(255, 204, 0, 0.5);
}

.submit-btn:hover {
    background-color: #e6b800;
}

.submit-btn:active {
    transform: scale(0.98);
}

.cancel-btn {
    position: absolute;
    top: 16px;
    right: 16px;
    width: 32px;
    height: 32px;
    padding: 0;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background-color: #ef4444;
    color: #ffffff;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    box-shadow: 0 4px 10px rgba(239, 68, 68, 0.25);
    transition: background-color 0.2s ease, transform 0.1s ease;
}

.cancel-btn:hover {
    background-color: #dc2626;
}

.cancel-btn:active {
    transform: scale(0.92);
}
</style>