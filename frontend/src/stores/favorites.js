import { ref, reactive } from "vue";
import ApiService from "../services/ApiService";
import { defineStore } from "pinia";
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";

export const useFavoritesStore = defineStore("favorites", () => {
  const favorite = ref({});
  const favorites = ref([]);
  const loading = ref(false);
  const api_service = new ApiService("/favoritos/");
  const router = useRouter();
  const FavoriteEdit = reactive({
    id: '',
    descripcion: '',
    id_productos: '',
    id_usuarios: '',
  });

  function validarAutenticacion() {
    const authStore = useAuthStore();
    if (!authStore.user) {
      alert("Debes iniciar sesión para gestionar tus favoritos.");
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
      favorites.value = data;
    }
    loading.value = false;
  }

  async function buscarUno(id) {
    if (!validarAutenticacion()) return;
    loading.value = true;
    const data = await api_service.findOne(id);
    if (data) {
      favorite.value = data;
    }
    loading.value = false;
  }

  async function crear(data) {
    if (!validarAutenticacion()) return;
    await api_service.create(data);
  }

  async function modificar(data) {
    if (!validarAutenticacion()) return;
    await api_service.update(data, data.id);
  }

  async function eliminar(id) {
    if (!validarAutenticacion()) return;
    await api_service.destroy(id);
  }
  function setFavorite(favorite) {
    FavoriteEdit.id = favorite.id;
    FavoriteEdit.descripcion = favorite.descripcion;
    FavoriteEdit.id_productos = favorite.id_productos;
    FavoriteEdit.id_usuarios = favorite.id_usuarios;
  }
  return { favorites, favorite, FavoriteEdit, crear, eliminar, modificar, buscarUno, listar, setFavorite };
}, {
  persist: true
});