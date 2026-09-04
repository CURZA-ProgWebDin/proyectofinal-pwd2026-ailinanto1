import { ref } from "vue";
import ApiService from "../services/ApiService";
import { defineStore } from "pinia";
import { reactive } from "vue";

export const useProductStore = defineStore("products", () => {
  const product = ref({});
  const products = ref([]);
  const loading = ref(false);
  const api_service = new ApiService("/productos/");
  const productEdit = reactive({
    id: '',
    nombre: '',
    precio: '',
    stock: '',
    descripcion: '',
    imagen: '',
    id_categoria: ''
  });

  async function listar() {
    loading.value = true;
    const data = await api_service.getAll();
    if (data) {
      products.value = data;
    }
    loading.value = false;
  }

  async function buscarUno(id) {
    loading.value = true;
    const data = await api_service.findOne(id);
    if (data) {
      product.value = data;
    }
    loading.value = false;
    return data;
  }

  async function crear(data) {
    await api_service.create(data);
  }

  async function modificar(data) {
    await api_service.update(data, data.id);
  }

  async function eliminar(id) {
    await api_service.destroy(id);
  }

  function setProduct(product) {
    productEdit.id = product.id;
    productEdit.nombre = product.nombre;
    productEdit.precio = product.precio;
    productEdit.stock = product.stock;
    productEdit.descripcion = product.descripcion;
    productEdit.imagen = product.imagen;
    productEdit.id_categoria = product.categoria;
  }
  return { products, product, productEdit, crear, eliminar, modificar, buscarUno, listar, setProduct };
}, {
  persist: true
});