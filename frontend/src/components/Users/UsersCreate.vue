<script setup>
import { computed, onMounted, reactive, ref } from "vue";
import { useRouter } from "vue-router";
import { storeToRefs } from "pinia";
import { useRolesStore } from "../../stores/roles";
import { useUserStore } from "../../stores/users";
import { useProductStore } from "../../stores/products"

const rolStore = useRolesStore();
const userStore = useUserStore();
const productStore = useProductStore();
const { roles } = storeToRefs(rolStore);
const { listar } = rolStore;
const { crear } = userStore;
const router = useRouter();
const cargando = ref(true);
const new_user = reactive({
    nombre_usuario: "",
    dni: "",
    email: "",
    telefono: "",
    rol_id: "",
    contrasenia: ""
});
onMounted(async () => {
    await listar();
    cargando.value = false;
});
async function submit() {
    if (new_user.nombre_usuario && new_user.dni && new_user.email && new_user.telefono && new_user.contrasenia && new_user.rol_id) {
        await crear(new_user);
        new_user.nombre_usuario = "";
        new_user.dni = "";
        new_user.email = "";
        new_user.telefono = "";
        new_user.contrasenia = "";
        new_user.rol_id = "";
        router.push({ name: 'Users' })

    } else {
        alert("Complete todos los campos.");
    }
}
</script>
<template>
    <div class="form-container">
        <form @submit.prevent="submit" class="custom-form">
            <button type="button" @click="router.push({ name: 'Users' })" class="cancel-btn" title="Cancelar">
                <mdicon name="close" size="18"></mdicon>
            </button>
            <h2>Crear usuario</h2>
            <div class="form-group">
                <label>NOMBRE</label>
                <input type="text" v-model="new_user.nombre_usuario" placeholder="Ej: Ailin Nuñez">
            </div>
            <div class="form-group">
                <label>DNI</label>
                <input type="text" v-model="new_user.dni" placeholder="Ej: 48789654">
            </div>
            <div class="form-group">
                <label>EMAIL</label>
                <input type="email" v-model="new_user.email" placeholder="correo@ejemplo.com">
            </div>
            <div class="form-group">
                <label>TELEFONO</label>
                <input type="text" v-model="new_user.telefono" placeholder="Ej: 2920568978">
            </div>
            <div class="form-group">
                <label>CONTRASEÑA</label>
                <input type="password" v-model="new_user.contrasenia" placeholder="••••••••">
            </div>
            <div v-if="!cargando" class="form-group">
                <label>ROL</label>
                <select v-model="new_user.rol_id">
                    <option value="">-- Seleccionar Rol --</option>
                    <option v-for="rol in roles" :key="rol.id" :value="rol.id">
                        {{ rol.nombre }}
                    </option>
                </select>
            </div>
            <div v-else>
                <p> Cargando roles...</p>
            </div>
            <button type="submit" class="submit-btn">
                CREAR USUARIO
            </button>
        </form>
    </div>
</template>
<style scoped>
.form-container {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
    padding: 20px;
    background-color: #0f172a;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    box-sizing: border-box;
}

.custom-form {
    position: relative;
    background: #1e293b;
    padding: 40px 30px 30px 30px;
    border-radius: 12px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
    width: 100%;
    max-width: 400px;
    box-sizing: border-box;
    border: 1px solid #334155;
}

h2 {
    margin-top: 0;
    margin-bottom: 24px;
    color: #f8fafc;
    text-align: center;
    font-size: 24px;
    font-weight: 600;
    letter-spacing: 1.5px;
}

.form-group {
    display: flex;
    flex-direction: column;
    margin-bottom: 20px;
}

label {
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 6px;
    color: #94a3b8;
    letter-spacing: 0.5px;
}

input[type="text"],
input[type="email"],
input[type="password"],
select {
    padding: 12px;
    border: 1px solid #475569;
    border-radius: 6px;
    font-size: 14px;
    color: #f8fafc;
    background-color: #0f172a;
    transition: all 0.3s ease;
    outline: none;
    width: 100%;
    box-sizing: border-box;
}

input::placeholder {
    color: #64748b;
}

input:focus,
select:focus {
    border-color: #10b981;
    background-color: #0f172a;
    box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.15);
}

.submit-btn {
    width: 100%;
    padding: 14px;
    background-color: #10b981;
    color: #0f172a;
    border: none;
    border-radius: 6px;
    font-size: 14px;
    font-weight: 700;
    letter-spacing: 0.5px;
    cursor: pointer;
    transition: background-color 0.2s ease, transform 0.1s ease;
    margin-top: 10px;
    box-shadow: 0 4px 12px rgba(16, 185, 129, 0.2);
}

.submit-btn:hover {
    background-color: #059669;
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
    color: #f8fafc;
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