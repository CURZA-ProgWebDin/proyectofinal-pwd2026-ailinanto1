import { ref, computed, reactive } from "vue";
import ApiService from "../services/ApiService";
import { defineStore } from "pinia";
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";

export const useCartStore = defineStore("cart", () => {
    const items = ref([]);
    const api_service = new ApiService("/carrito/");
    const router = useRouter();
    const cartEdit = reactive({
        id: '',
        nombre: '',
        precio: '',
        imagen: '',
        cantidad: '',
    });

    function validarAutenticacion() {
        const authStore = useAuthStore();
        if (!authStore.authenticated && !authStore.auth_user && !authStore.user) {
            alert("Debes iniciar sesión para gestionar tu carrito");
            router.push({ name: "Login" });
            return false;
        }
        return true;
    }

    function agregarAlCarrito(product) {
        if (!validarAutenticacion()) return;
        const existe = items.value.find(item => item.id === product.id);
        if (existe) {
            existe.cantidad++;
        } else {
            items.value.push({
                id: product.id,
                nombre: product.nombre,
                precio: product.precio,
                imagen: product.imagen,
                cantidad: product.cantidad || 1
            });
        }
    }

    function restarCantidad(productoId) {
        if (!validarAutenticacion()) return;
        const item = items.value.find(i => i.id === productoId);
        if (item) {
            if (item.cantidad > 1) {
                item.cantidad--;
            } else {
                eliminarDelCarrito(productoId);
            }
        }
    }

    function eliminarDelCarrito(productoId) {
        if (!validarAutenticacion()) return;
        items.value = items.value.filter(item => item.id !== productoId);
    }

    function vaciarCarrito() {
        if (!validarAutenticacion()) return;
        items.value = [];
    }

    const totalItems = computed(() => {
        return items.value.reduce((acc, item) => acc + item.cantidad, 0);
    });

    const precioTotal = computed(() => {
        return items.value.reduce((acc, item) => acc + (item.precio * item.cantidad), 0);
    });

    return { items, cartEdit, totalItems, precioTotal, validarAutenticacion, agregarAlCarrito, restarCantidad, eliminarDelCarrito, vaciarCarrito };
}, {
    persist: true
})