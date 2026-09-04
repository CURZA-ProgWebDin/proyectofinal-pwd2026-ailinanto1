<script setup>
import { reactive, onMounted, watch } from "vue";
import ApiService from "../../services/ApiService";

const props = defineProps({
  localInfo: {
    type: Object,
    required: true
  }
});

const emit = defineEmits(["guardado", "cancelar"]);
const apiService = new ApiService("/contacto/");
const new_contact = reactive({
  id: 1,
  esta_abierto: true,
  telefono: "",
  direccion: "",
  horarios: ""
});

function cargarDatosFormulario() {
  if (props.localInfo) {
    new_contact.id = props.localInfo.id || 1;
    new_contact.esta_abierto = props.localInfo.esta_abierto ?? true;
    new_contact.telefono = props.localInfo.telefono || "";
    new_contact.direccion = props.localInfo.direccion || "";
    new_contact.horarios = props.localInfo.horarios || "";
  }
}

onMounted(() => {
  cargarDatosFormulario();
});

watch(() => props.localInfo, () => {
  cargarDatosFormulario();
}, { deep: true });

async function guardar() {
  try {
    await apiService.update(new_contact, new_contact.id);
    alert("¡Datos actualizados correctamente!");
    emit("guardado");
  } catch (error) {
    console.error("Error al guardar los cambios:", error);
    alert("Ocurrió un error al intentar guardar los datos.");
  }
}
</script>
<template>
  <div class="edit-box">
    <h3>PANEL DE EDICIÓN - INFORMACIÓN DEL LOCAL</h3>
    <div class="field-switch">
      <label>Estado de Atención:</label>
      <button type="button" @click="new_contact.esta_abierto = !new_contact.esta_abierto"
        :class="['btn-toggle', new_contact.esta_abierto ? 'open' : 'closed']">
        {{ new_contact.esta_abierto ? '🟢 ABIERTO' : '🔴 CERRADO' }}
      </button>
    </div>
    <div class="field">
      <label>Teléfono de contacto:</label>
      <input v-model="new_contact.telefono" type="text" />
    </div>
    <div class="field">
      <label>Dirección del local:</label>
      <input v-model="new_contact.direccion" type="text" />
    </div>
    <div class="field">
      <label>Horarios de atención:</label>
      <textarea v-model="new_contact.horarios" rows="4"></textarea>
    </div>
    <div class="actions">
      <button @click="guardar" class="btn-save">Guardar Cambios</button>
      <button @click="emit('cancelar')" class="btn-cancel">Cancelar</button>
    </div>
  </div>
</template>
<style scoped>
.edit-box {
  width: 100%;
  max-width: 500px;
  margin: 0 auto;
  background-color: #121212;
  border: 1px solid #333333;
  border-radius: 16px;
  padding: 2rem;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
  color: #ffffff;
}

h3 {
  margin-top: 0;
  margin-bottom: 1.5rem;
  font-size: 1.1rem;
  font-weight: 800;
  color: #ffcc00;
  text-align: center;
  letter-spacing: 1px;
}

.field,
.field-switch {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  margin-bottom: 1.2rem;
}

label {
  font-size: 0.85rem;
  font-weight: 700;
  color: #cccccc;
}

input,
textarea {
  width: 100%;
  background-color: #1e1e20;
  border: 1px solid #444444;
  border-radius: 8px;
  padding: 0.75rem;
  color: #ffffff;
  font-family: inherit;
  font-size: 0.9rem;
  outline: none;
  box-sizing: border-box;
}

input:focus,
textarea:focus {
  border-color: #ffcc00;
}

.btn-toggle {
  padding: 0.75rem;
  border-radius: 8px;
  border: none;
  font-weight: 800;
  cursor: pointer;
  font-size: 0.9rem;
  letter-spacing: 1px;
  transition: all 0.2s;
}

.btn-toggle.open {
  background-color: #1b3a24;
  color: #00ff66;
  border: 1px solid #00ff66;
}

.btn-toggle.closed {
  background-color: #3a1b1b;
  color: #ff3333;
  border: 1px solid #ff3333;
}

.actions {
  display: flex;
  gap: 1rem;
  margin-top: 1.5rem;
}

.btn-save {
  flex: 1;
  background-color: #ffcc00;
  color: #000000;
  border: none;
  border-radius: 8px;
  padding: 0.75rem;
  font-weight: 800;
  cursor: pointer;
}

.btn-save:hover {
  background-color: #e6b800;
}

.btn-cancel {
  flex: 1;
  background-color: transparent;
  color: #888888;
  border: 1px solid #444444;
  border-radius: 8px;
  padding: 0.75rem;
  font-weight: 700;
  cursor: pointer;
}

.btn-cancel:hover {
  color: #ffffff;
  border-color: #888888;
}
</style>