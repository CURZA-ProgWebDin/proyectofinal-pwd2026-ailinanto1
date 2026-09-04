<script setup>
import { RouterView, useRoute } from 'vue-router';
import MenuNav from './components/MenuNav.vue';
import Footer from './components/Footer.vue'; 
import ToadComponent from './components/ToadComponent.vue';

const route = useRoute();
</script>
<template>
  <div id="app-layout">
    <ToadComponent />
    <header>
      <MenuNav />
    </header>
    <main class="main-content">
      <RouterView v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </RouterView>
    </main>
    <Footer v-if="!route?.meta?.ocultarFooter"/>
  </div>
</template>
<style>
/* Reset básico y maquetado de altura completa */
#app-layout {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  background-color: #0d0d0d; /* Fondo oscuro base de Zona Oil */
  color: #ffffff;
}

.main-content {
  flex: 1; /* Empuja el Footer siempre al fondo de la pantalla */
}

/* Transición suave entre pantallas */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease-in-out;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>