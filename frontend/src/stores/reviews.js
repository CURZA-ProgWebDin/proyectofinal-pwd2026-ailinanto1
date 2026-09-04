import { ref } from "vue";
import ApiService from "../services/ApiService";
import { defineStore } from "pinia";

export const useReviewStore = defineStore("reviews", () => {
  const reviews = ref([]);
  const reviewDetail = ref(null);
  const loading = ref(false);
  const api_service = new ApiService("/resenas/");

  async function listar() {
    loading.value = true;
    try {
      const data = await api_service.getAll();
      if (data) {
        reviews.value = data;
      }
    } catch (error) {
      console.error("Error al listar reseñas:", error);
    } finally {
      loading.value = false;
    }
  }

  async function buscarUno(id) {
    loading.value = true;
    try {
      const data = await api_service.findOne(id);
      if (data) {
        reviewDetail.value = data;
      }
    } catch (error) {
      console.error("Error al buscar reseña:", error);
    } finally {
      loading.value = false;
    }
  }

  async function crear(data) {
    loading.value = true;
    try {
      const response = await api_service.create(data);
      await listar();
      return response;
    } catch (error) {
      console.error("Error al crear reseña:", error);
    } finally {
      loading.value = false;
    }
  }

  async function actualizar(id, data) {
    loading.value = true;
    try {
      const response = await api_service.update(id, data);
      await listar();
      return response;
    } catch (error) {
      console.error("Error al actualizar reseña:", error);
    } finally {
      loading.value = false;
    }
  }

  async function eliminar(id) {
    loading.value = true;
    try {
      const response = await api_service.delete(id);
      await listar();
      return response;
    } catch (error) {
      console.error("Error al eliminar reseña:", error);
    } finally {
      loading.value = false;
    }
  }

  return { reviews, reviewDetail, loading, listar, buscarUno, crear, actualizar, eliminar };
}, {
  persist: true
});