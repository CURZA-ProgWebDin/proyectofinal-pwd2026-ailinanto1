<script setup>
import { onMounted } from "vue";
import { useRouter } from "vue-router";
import { storeToRefs } from "pinia";
import { useAuthStore } from "../../stores/auth";

const router = useRouter();
const authStore = useAuthStore();
const { auth_user, rol_user } = storeToRefs(authStore);
const { logout, getMe } = authStore;

onMounted(async () => {
    if (getMe) {
        await getMe();
    }
});

function irAEditar() {
    router.push({ name: "ProfileEdit" });
}

function cerrarSesion() {
    logout();
    router.push({ name: "Login" });
}
</script>

<template>
    <div class="profile-wrapper">
        <div class="profile-card">
            <div class="avatar-badge">
                <mdicon name="account" size="36" />
            </div>
            <h2 class="user-greeting">
                HOLA {{ (auth_user?.nombre_usuario || auth_user?.nombre || 'USUARIO').toUpperCase() }}
            </h2>
            <div class="role-pill-container">
                <span class="role-pill">{{ rol_user || 'Cliente' }}</span>
            </div>
            <div class="profile-form">
                <div class="form-group">
                    <label>EMAIL</label>
                    <div class="input-wrapper">
                        <input type="email" :value="auth_user?.email || ''" disabled />
                        <mdicon name="email" class="input-icon" />
                    </div>
                </div>
                <div class="form-group">
                    <label>DNI</label>
                    <div class="input-wrapper">
                        <input type="text" :value="auth_user?.dni || ''" disabled />
                        <mdicon name="card-account-details" class="input-icon" />
                    </div>
                </div>
                <div class="form-group">
                    <label>TELÉFONO</label>
                    <div class="input-wrapper">
                        <input type="text" :value="auth_user?.telefono || ''" disabled />
                        <mdicon name="phone" class="input-icon" />
                    </div>
                </div>
                <div class="actions-container">
                    <button type="button" @click="irAEditar" class="btn-yellow">
                        EDITAR PERFIL
                    </button>
                    <button type="button" @click="cerrarSesion" class="btn-dark-outline">
                        CERRAR SESIÓN
                    </button>
                </div>
            </div>
        </div>
    </div>
</template>
<style scoped>
.profile-wrapper {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 85vh;
    padding: 2rem 1rem;
    background-color: #0d0d0d;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    box-sizing: border-box;
}

.profile-card {
    position: relative;
    background-color: #121212;
    border: 2px solid #ffcc00;
    border-radius: 24px;
    padding: 3.5rem 2rem 2.5rem 2rem;
    width: 100%;
    max-width: 420px;
    box-shadow: 0 0 25px rgba(255, 204, 0, 0.45);
    text-align: center;
    color: #ffffff;
    box-sizing: border-box;
}

.avatar-badge {
    position: absolute;
    top: -35px;
    left: 50%;
    transform: translateX(-50%);
    width: 70px;
    height: 70px;
    background-color: #ffcc00;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
    color: #000000;
    box-shadow: 0 0 15px rgba(255, 204, 0, 0.7);
}

.user-greeting {
    font-size: 1.5rem;
    font-weight: 900;
    margin-top: 0.2rem;
    margin-bottom: 0.3rem;
    letter-spacing: 1px;
}

.role-pill-container {
    display: flex;
    justify-content: center;
    margin-bottom: 1.8rem;
}

.role-pill {
    border: 1px solid #ffcc00;
    color: #ffcc00;
    border-radius: 12px;
    padding: 0.15rem 0.8rem;
    font-size: 0.7rem;
    font-weight: bold;
}

.profile-form {
    display: flex;
    flex-direction: column;
    gap: 1.2rem;
}

.form-group {
    display: flex;
    flex-direction: column;
    gap: 0.4rem;
    text-align: left;
}

.form-group label {
    color: #ffffff;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.5px;
}

.input-wrapper {
    position: relative;
    display: flex;
    align-items: center;
}

.input-wrapper input {
    width: 100%;
    background-color: #1c1c1e;
    border: 1px solid #2c2c2e;
    border-radius: 10px;
    padding: 0.8rem 2.5rem 0.8rem 1rem;
    color: #ffffff;
    font-size: 0.9rem;
    outline: none;
    box-sizing: border-box;
}

.input-wrapper input:disabled {
    opacity: 0.8;
    cursor: default;
}

.input-icon {
    position: absolute;
    right: 12px;
    color: #ffcc00;
}

.actions-container {
    display: flex;
    justify-content: space-between;
    gap: 1rem;
    margin-top: 1.2rem;
}

.btn-yellow {
    flex: 1;
    background-color: #ffcc00;
    color: #000000;
    font-weight: 900;
    font-size: 0.8rem;
    border: none;
    border-radius: 20px;
    padding: 0.8rem 0.5rem;
    cursor: pointer;
    box-shadow: 0 0 12px rgba(255, 204, 0, 0.5);
    transition: transform 0.2s, background-color 0.2s;
}

.btn-yellow:hover {
    background-color: #e6b800;
    transform: scale(1.02);
}

.btn-dark-outline {
    flex: 1;
    background-color: #121212;
    color: #ffffff;
    border: 2px solid #ffcc00;
    font-weight: 900;
    font-size: 0.8rem;
    border-radius: 20px;
    padding: 0.8rem 0.5rem;
    cursor: pointer;
    box-shadow: 0 0 10px rgba(255, 204, 0, 0.2);
    transition: transform 0.2s, background-color 0.2s;
}

.btn-dark-outline:hover {
    background-color: #1c1c1e;
    transform: scale(1.02);
}
</style>