import AuthService from "../services/AuthService";
import { defineStore } from "pinia";
import { ref } from "vue";

export const useAuthStore = defineStore("auth", () => {
    const auth_user = ref(null);
    const rol_user = ref("");
    const authenticated = ref(false);
    const jwt = ref("");
    const service = new AuthService();
    const errors = ref([]);
    const status_code = ref(null);
    const id = ref(null);

    async function login(user) {
        await service.login(user);
        if (service.auth_user && service.auth_user.access_token) {
            authenticated.value = true;
            const userName = service.auth_user.nombre || service.auth_user.nombre_usuario || "Usuario";
            auth_user.value = {
                id: service.auth_user.id,
                nombre: userName,
                nombre_usuario: userName,
                rol: service.auth_user.rol
            };
            id.value = service.auth_user.id;
            jwt.value = service.auth_user.access_token;
            rol_user.value = service.auth_user.rol;
            localStorage.setItem('token', service.auth_user.access_token);
        } else {
            authenticated.value = false;
        }
    }

    function logout() {
        auth_user.value = null;
        jwt.value = "";
        authenticated.value = false;
        rol_user.value = "";
    }

    async function register(new_user) {
        const response = await service.register(new_user);
        if (response) {
            status_code.value = response;
        }
    }

    async function getMe() {
    const userId = id.value || (auth_user.value && auth_user.value.id);
    if (!userId) return;
    const data = await service.getMe(userId);
    if (data) {
        auth_user.value = data;
    }
}

    return {
        id, auth_user, rol_user, jwt, errors, status_code, authenticated, login, logout, register, getMe
    }
}, {
    persist: true
});