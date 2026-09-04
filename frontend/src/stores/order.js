import { ref } from "vue";
import ApiService from "../services/ApiService";
import { defineStore } from "pinia";
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";

export const useOrderStore = defineStore("orders", () => {
  const orders = ref([]);
  const router = useRouter();
  const orderDetail = ref(null);
  const loading = ref(false);
  const api_service = new ApiService("/pedidos/");

  function validarAutenticacion() {
    const authStore = useAuthStore();

    if (!authStore.user) {
      alert("Debes iniciar sesión para gestionar tus pedidos");
      router.push({ name: "Login" });
      return false;
    }
    return true;
  }

  async function listar() {
    if (!validarAutenticacion()) return;
    loading.value = true;
    const data = await api_service.getAll();
    if (data) {
      orders.value = data;
    }
    loading.value = false;
  }

  async function buscarUno(id) {
    if (!validarAutenticacion()) return;
    loading.value = true;
    const data = await api_service.findOne(id);
    if (data) {
      orderDetail.value = data;
    }
    loading.value = false;
  }

  async function crear(data) {
    if (!validarAutenticacion()) return;
    const response = await api_service.create(data);
    await listar();
    return response;
  }
  return { orders, orderDetail, validarAutenticacion, crear, buscarUno, listar };
}, {
  persist: true
});