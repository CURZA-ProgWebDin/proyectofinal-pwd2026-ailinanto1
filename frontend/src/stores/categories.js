import { ref } from "vue";
import ApiService from "../services/ApiService";
import { defineStore } from "pinia";
import { reactive } from "vue";

export const useCategoryStore = defineStore("categories", () => {
  const category = ref({});
  const categories = ref([]);
  const loading = ref(false);
  const api_service = new ApiService("/categorias/");
  const categoryEdit = reactive({
    id: '',
    nombre: '',
    imagen: ''
  });

  async function listar() {
    loading.value = true;
    const data = await api_service.getAll();
    if (data) {
      categories.value = data;
    }
    loading.value = false;
  }

  async function buscarUno(id) {
    loading.value = true;
    const data = await api_service.findOne(id);
    if (data) {
      category.value = data;
    }
    loading.value = false;
  }

  async function crear(data) {
    await api_service.create(data);
  }

  async function modificar(data) {
    await api_service.update(data,data.id);
  }

  async function eliminar(id) {
    await api_service.destroy(id);
  }
  function setCategory(category) {
    categoryEdit.id = category.id;
    categoryEdit.nombre = category.nombre;
    categoryEdit.imagen = category.imagen;
  }
  return { roles: categories, rol: category, rolEdit: categoryEdit, crear, eliminar, modificar, buscarUno, listar, setCategory };
}, {
  persist: true
});