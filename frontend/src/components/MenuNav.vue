<script setup>
import { computed } from "vue";
import { useRouter, useRoute } from "vue-router";
import { storeToRefs } from "pinia";
import { useAuthStore } from "../stores/auth";
import { useUiStore } from "../stores/ui";
import { useCartStore } from "../stores/cart";

const router = useRouter();
const authStore = useAuthStore();
const route = useRoute();
const uiStore = useUiStore();
const cartStore = useCartStore;
const { totalItems } = storeToRefs(cartStore);
const isCollapsed = computed(() => uiStore.isSidebarCollapsed);
const toggleSidebar = () => {
  uiStore.toggleSidebar();
};
const authenticated = computed(() => authStore.authenticated);
const esAdmin = computed(() => authStore.esAdmin);
const nombreUsuario = computed(() => {
  if (!authStore.authenticated || !authStore.auth_user) return 'Invitado';
  return typeof authStore.auth_user === 'object'
    ? (authStore.auth_user.nombre_usuario || authStore.auth_user.nombre || 'Usuario')
    : authStore.auth_user;
});

const cartCount = computed(() => {
  if (cartStore.totalItems !== undefined) return cartStore.totalItems;
  const lista = cartStore.items || cartStore.cart || cartStore.productos || [];
  if (Array.isArray(lista)) {
    return lista.reduce((total, item) => total + (item.cantidad || item.quantity || 1), 0);
  }
  return 0;
});

function esRutaActiva(nombreRuta) {
  return route.name === nombreRuta;
}

function handleLogout() {
  authStore.logout();
  router.push({ name: 'Login' });
}
</script>
<template>
  <aside class="sidebar-container" :class="{ collapsed: isCollapsed }">
    <button class="toggle-btn" @click="toggleSidebar" :title="isCollapsed ? 'Expandir' : 'Contraer'">
      <mdicon :name="isCollapsed ? 'chevron-right' : 'chevron-left'" />
    </button>
    <div class="sidebar-header">
      <RouterLink :to="{ name: 'Home' }" class="brand-logo">
        <mdicon name="oil" class="logo-icon" />
        <div v-if="!isCollapsed" class="logo-text">
          <h1>ZONA OIL</h1>
          <h2>LUBRICENTRO</h2>
        </div>
      </RouterLink>
    </div>
    <nav class="nav-links">
      <RouterLink v-if="esAdmin" :to="{ name: 'AdminPanel' }" class="nav-btn"
        :class="{ active: esRutaActiva('AdminPanel') }" title="Panel de Administración">
        <mdicon name="cog" />
        <span v-if="!isCollapsed" class="link-label">Admin Panel</span>
      </RouterLink>
      <RouterLink :to="{ name: 'Home' }" class="nav-btn" :class="{ active: esRutaActiva('Home') }" title="Inicio">
        <mdicon name="home" />
        <span v-if="!isCollapsed" class="link-label">Inicio</span>
      </RouterLink>
      <RouterLink :to="{ name: 'Products' }" class="nav-btn" :class="{ active: esRutaActiva('Products') }"
        title="Productos">
        <mdicon name="tag" />
        <span v-if="!isCollapsed" class="link-label">Productos</span>
      </RouterLink>
      <RouterLink :to="{ name: 'Favorites' }" class="nav-btn" :class="{ active: esRutaActiva('Favorites') }"
        title="Mis Favoritos">
        <mdicon name="heart" />
        <span v-if="!isCollapsed" class="link-label">Favoritos</span>
      </RouterLink>
      <RouterLink :to="{ name: 'MyOrders' }" class="nav-btn" :class="{ active: esRutaActiva('MyOrders') }"
        title="Mis Pedidos">
        <mdicon name="shopping" />
        <span v-if="!isCollapsed" class="link-label">Mis Pedidos</span>
      </RouterLink>
      <RouterLink :to="{ name: 'Cart' }" class="nav-btn cart-link" :class="{ active: esRutaActiva('Cart') }"
        title="Carrito">
        <div class="icon-relative">
          <mdicon name="cart" />
          <span v-if="isCollapsed && totalItems >= 0" class="badge-dot">
            {{ totalItems > 99 ? '99+' : totalItems }}
          </span>
        </div>
        <span v-if="!isCollapsed" class="link-label">Carrito</span>
        <span v-if="!isCollapsed && totalItems >= 0" class="badge-pill">
          {{ totalItems > 99 ? '99+' : totalItems }}
        </span>
      </RouterLink>
      <RouterLink :to="{ name: 'Contact' }" class="nav-btn" :class="{ active: esRutaActiva('Contact') }"
        title="Contacto">
        <mdicon name="phone" />
        <span v-if="!isCollapsed" class="link-label">Contacto</span>
      </RouterLink>
    </nav>
    <div class="sidebar-footer">
      <RouterLink :to="{ name: authStore.authenticated ? 'Profile' : 'Login' }" class="user-profile-link"
        :class="{ active: esRutaActiva('Profile') || esRutaActiva('Login') }"
        :title="authStore.authenticated ? 'Mi Perfil' : 'Iniciar Sesión'">
        <div class="avatar-box">
          <mdicon name="account" />
        </div>
        <div v-if="!isCollapsed" class="user-info">
          <span class="user-name">{{ nombreUsuario }}</span>
          <span class="user-status">{{ authStore.authenticated ? 'Sesión iniciada' : 'Iniciar sesión' }}</span>
        </div>
      </RouterLink>
      <button v-if="authStore.authenticated" @click="handleLogout" class="logout-btn" title="Cerrar Sesión">
        <mdicon name="logout" />
      </button>
    </div>
  </aside>
</template>
<style scoped>
.cart-nav-btn {
  position: relative;
  display: flex;
  align-items: center;
}

.cart-icon-wrapper {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.cart-badge-dot {
  position: absolute;
  top: -6px;
  right: -8px;
  background-color: #ffd000;
  color: #121212;
  font-size: 0.65rem;
  font-weight: 800;
  min-width: 18px;
  height: 18px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0 3px;
  box-shadow: 0 0 8px rgba(255, 208, 0, 0.4);
}

.cart-badge-pill {
  margin-left: auto;
  background-color: #ffd000;
  color: #121212;
  font-size: 0.72rem;
  font-weight: 700;
  padding: 2px 7px;
  border-radius: 9999px;
  line-height: 1;
  min-width: 18px;
  text-align: center;
  box-shadow: 0 0 6px rgba(255, 208, 0, 0.3);
}

.cart-nav-btn.active .cart-badge-pill {
  background-color: #121212;
  color: #ffd000;
  border: 1px solid #ffd000;
}

.sidebar-container {
  position: fixed;
  top: 0;
  left: 0;
  height: 100vh;
  width: 240px;
  background-color: #0b0f17;
  border-right: 1px solid #1e293b;
  display: flex;
  flex-direction: column;
  padding: 1.25rem 0.75rem;
  box-sizing: border-box;
  z-index: 1000;
  transition: width 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.sidebar-container.collapsed {
  width: 75px;
}

.toggle-btn {
  position: absolute;
  top: 22px;
  right: -14px;
  width: 28px;
  height: 28px;
  background-color: #1e293b;
  border: 1px solid #334155;
  color: #facc15;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: background-color 0.2s ease;
  z-index: 1001;
}

.toggle-btn:hover {
  background-color: #facc15;
  color: #0b0f17;
}

.sidebar-header {
  margin-bottom: 2rem;
  display: flex;
  align-items: center;
}

.brand-logo {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  text-decoration: none;
  padding: 0 0.5rem;
}

.logo-icon {
  color: #facc15;
  font-size: 1.8rem;
}

.logo-text h1 {
  color: #facc15;
  font-size: 1.25rem;
  font-weight: 900;
  letter-spacing: 1px;
  margin: 0;
  line-height: 1;
}

.logo-text h2 {
  color: #facc15;
  font-size: 0.65rem;
  font-weight: 800;
  letter-spacing: 1.5px;
  margin: 2px 0 0 0;
}

.nav-links {
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
  flex: 1;
}

.nav-btn {
  display: flex;
  align-items: center;
  gap: 0.85rem;
  padding: 0.7rem 0.75rem;
  border-radius: 8px;
  color: #cbd5e1;
  text-decoration: none;
  transition: all 0.2s ease;
  position: relative;
  white-space: nowrap;
}

.nav-btn:hover {
  background-color: rgba(250, 204, 21, 0.08);
  color: #facc15;
}

.nav-btn.active {
  background-color: rgba(250, 204, 21, 0.15);
  color: #facc15;
  font-weight: 700;
}

.nav-btn.active::before {
  content: '';
  position: absolute;
  left: 0;
  top: 15%;
  height: 70%;
  width: 3px;
  background-color: #facc15;
  border-radius: 0 2px 2px 0;
  box-shadow: 0 0 8px #facc15;
}

.link-label {
  font-size: 0.95rem;
}

.sidebar-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
  border-top: 1px solid #1e293b;
  padding-top: 1rem;
}

.user-profile-link {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.5rem;
  text-decoration: none;
  border-radius: 8px;
  transition: background-color 0.2s ease;
}

.user-profile-link:hover {
  background-color: rgba(255, 255, 255, 0.05);
}

.avatar-box {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background-color: #1e293b;
  color: #facc15;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.user-info {
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.user-name {
  color: #ffffff;
  font-size: 0.85rem;
  font-weight: 700;
  white-space: nowrap;
  text-overflow: ellipsis;
  overflow: hidden;
}

.user-status {
  color: #64748b;
  font-size: 0.7rem;
}

.logout-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0.6rem;
  background: transparent;
  border: none;
  color: #f87171;
  cursor: pointer;
  border-radius: 8px;
  transition: background-color 0.2s ease;
  flex-shrink: 0;
}

.logout-btn:hover {
  background-color: rgba(248, 113, 113, 0.12);
}

.sidebar-container.collapsed .brand-logo,
.sidebar-container.collapsed .nav-btn,
.sidebar-container.collapsed .user-profile-link,
.sidebar-container.collapsed .logout-btn {
  justify-content: center;
  padding-left: 0;
  padding-right: 0;
}

:deep(.mdi) {
  font-size: 1.35rem;
}
</style>