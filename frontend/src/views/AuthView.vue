<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()
const isLogin = ref(true)
const user = ref({
    nombre_usuario: '',
    contrasenia: ''
})

const new_user = ref({
    nombre_usuario: '',
    dni: '',
    email: '',
    telefono: '',
    contrasenia: ''
})

const submitLogin = async () => {
    try {
        await authStore.login(user.value);
        if (authStore.authenticated) {
            router.push({ name: 'Home' });
        }
    } catch (error) {
        console.error("Error al iniciar sesión:", error);
    }
}

const submitRegister = async () => {
    try {
        await authStore.register(new_user.value)
        await authStore.login({
            nombre_usuario: new_user.value.nombre_usuario,
            contrasenia: new_user.value.contrasenia
        })

        if (authStore.authenticated) {
            router.push({ name: 'Home' })
        }
    } catch (error) {
        console.error("Error al registrarse:", error)
    }
}
</script>
<template>
    <div class="auth-wrapper">
        <div class="auth-card">
            <div class="auth-tabs">
                <button class="tab-btn" :class="{ active: isLogin }" @click="isLogin = true">
                    LOGIN
                </button>
                <button class="tab-btn" :class="{ active: !isLogin }" @click="isLogin = false">
                    REGISTER
                </button>
            </div>
            <form v-if="isLogin" @submit.prevent="submitLogin" class="auth-form">
                <div class="input-group">
                    <label for="nombre">NOMBRE DE USUARIO</label>
                    <div class="input-wrapper">
                        <input id="nombre" type="text" v-model="user.nombre_usuario"
                            placeholder="INGRESE SU NOMBRE DE USUARIO" required />
                        <mdicon name="account" class="input-icon" />
                    </div>
                </div>
                <div class="input-group">
                    <label for="password">CONTRASEÑA</label>
                    <div class="input-wrapper">
                        <input id="password" type="password" v-model="user.contrasenia"
                            placeholder="INGRESE SU CONTRASEÑA" required />
                        <mdicon name="lock" class="input-icon" />
                    </div>
                </div>
                <button type="submit" class="btn-submit">INGRESAR</button>
            </form>
            <form v-else @submit.prevent="submitRegister" class="auth-form">
                <div class="input-group">
                    <label>NOMBRE DE USUARIO</label>
                    <div class="input-wrapper">
                        <input type="text" v-model="new_user.nombre_usuario" placeholder="INGRESE SU NOMBRE DE USUARIO"
                            required />
                        <mdicon name="account" class="input-icon" />
                    </div>
                </div>
                <div class="input-group">
                    <label>EMAIL</label>
                    <div class="input-wrapper">
                        <input type="email" v-model="new_user.email" placeholder="INGRESE SU EMAIL" required />
                        <mdicon name="email" class="input-icon" />
                    </div>
                </div>
                <div class="input-group">
                    <label>DNI</label>
                    <div class="input-wrapper">
                        <input type="number" v-model="new_user.dni" placeholder="INGRESE SU DNI" required />
                        <mdicon name="card-account-details" class="input-icon" />
                    </div>
                </div>
                <div class="input-group">
                    <label>TELÉFONO</label>
                    <div class="input-wrapper">
                        <input type="tel" v-model="new_user.telefono" placeholder="INGRESE SU NÚMERO DE TELÉFONO" />
                        <mdicon name="phone" class="input-icon" />
                    </div>
                </div>
                <div class="input-group">
                    <label>CONTRASEÑA</label>
                    <div class="input-wrapper">
                        <input type="password" v-model="new_user.contrasenia" placeholder="INGRESE SU CONTRASEÑA"
                            required />
                        <mdicon name="lock" class="input-icon" />
                    </div>
                </div>
                <button type="submit" class="btn-submit">REGISTRARSE</button>
            </form>
        </div>
    </div>
</template>
<style scoped>
/* Contenedor centrador de la pantalla */
.auth-wrapper {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 75vh;
    padding: 2rem 1rem;
    background-color: #0d0d0d;
}

/* Tarjeta Neón Oscura */
.auth-card {
    background-color: #121212;
    border: 2px solid #ffcc00;
    border-radius: 20px;
    padding: 2.5rem 2rem;
    width: 100%;
    max-width: 400px;
    box-shadow: 0 0 25px rgba(255, 204, 0, 0.6), inset 0 0 10px rgba(255, 204, 0, 0.2);
    transition: all 0.3s ease;
}

/* Pestañas (LOGIN / SING UP) */
.auth-tabs {
    display: flex;
    justify-content: space-between;
    border-bottom: 2px solid #333333;
    margin-bottom: 2rem;
    position: relative;
}

.tab-btn {
    flex: 1;
    background: transparent;
    border: none;
    color: #777777;
    font-size: 1.1rem;
    font-weight: 800;
    padding-bottom: 0.6rem;
    cursor: pointer;
    letter-spacing: 1px;
    transition: color 0.2s ease;
}

.tab-btn.active {
    color: #ffffff;
    border-bottom: 3px solid #ffcc00;
    margin-bottom: -2px;
    /* Alinea el borde con la línea base */
}

/* Campos de Formulario */
.auth-form {
    display: flex;
    flex-direction: column;
    gap: 1.2rem;
}

.input-group {
    display: flex;
    flex-direction: column;
    gap: 0.4rem;
    text-align: left;
}

.input-group label {
    color: #cccccc;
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
    border-radius: 8px;
    padding: 0.75rem 2.5rem 0.75rem 1rem;
    color: #ffffff;
    font-size: 0.85rem;
    outline: none;
    transition: border-color 0.2s;
}

.input-wrapper input:focus {
    border-color: #ffcc00;
}

.input-wrapper input::placeholder {
    color: #555555;
    font-size: 0.75rem;
}

/* Iconos amarillos dentro de los inputs */
.input-icon {
    position: absolute;
    right: 12px;
    color: #ffcc00;
    pointer-events: none;
}

/* Botón Neón */
.btn-submit {
    margin-top: 1rem;
    width: 65%;
    align-self: center;
    background-color: #ffcc00;
    color: #000000;
    font-weight: 900;
    font-size: 0.95rem;
    letter-spacing: 1px;
    border: none;
    border-radius: 25px;
    padding: 0.75rem;
    cursor: pointer;
    box-shadow: 0 0 15px rgba(255, 204, 0, 0.8);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.btn-submit:hover {
    transform: scale(1.03);
    box-shadow: 0 0 25px rgba(255, 204, 0, 1);
}
</style>