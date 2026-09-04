<script setup>
import { ref, onMounted } from "vue";
import ApiService from "../services/ApiService";
import Footer from "../components/Footer.vue";
import ContactList from "../components/Contact/ContactList.vue";
import ContactEdit from "../components/Contact/ContactEdit.vue";

const apiService = new ApiService("/contacto/");
const mostrandoEdicion = ref(false);
const localInfo = ref({
  id: 1,
  esta_abierto: true,
  telefono: "2920 856478",
  direccion: "San Javier, Río Negro",
  horarios: "Dom a Jue: 09:00 - 13:00 / 15:00 - 22:30\nVie: 09:00 - 13:00 / 15:00 - 19:00\nSáb: Cerrado"
});

async function cargarDatos() {
  try {
    const data = await apiService.getAll();
    if (data && data.length > 0) {
      localInfo.value = data[0];
    }
  } catch (error) {
    console.error("Error al cargar datos del contacto:", error);
  }
}

function alGuardarEdicion() {
  mostrandoEdicion.value = false;
  cargarDatos();
}

onMounted(() => {
  cargarDatos();
});
</script>
<template>
  <div class="page-layout">
    <main class="main-content">
      <ContactEdit v-if="mostrandoEdicion" :localInfo="localInfo" @guardado="alGuardarEdicion"
        @cancelar="mostrandoEdicion = false" />
      <ContactList v-else :localInfo="localInfo" @abrirEdicion="mostrandoEdicion = true" />
    </main>
  </div>
</template>
<style scoped>
.page-layout {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  background-color: #0d0d0d;
  color: #ffffff;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.main-content {
  flex: 1;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 3rem 2rem;
  box-sizing: border-box;
}
</style>