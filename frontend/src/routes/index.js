import { createRouter, createWebHistory } from "vue-router";
import { auth } from "../routes/auth_routes.js";
import { roles } from "../routes/roles_routes.js";
import { profile } from "../routes/profile_routes.js";
import { categories } from "../routes/categories_routes.js";
import { products } from "../routes/products_routes.js";
import { orders } from "../routes/orders_routes.js";
import { contact } from "../routes/contact_routes.js";
import { favorites } from "../routes/favorites_routes.js";
import { reviews } from "../routes/reviews_routes.js";
import { useAuthStore } from "../stores/auth.js";

const routes = [
  {
    path: "/",
    name: "Home",
    component: () => import("../views/HomeView.vue"),
  },
  ...categories,
  ...products,
  ...orders,
  ...contact,
  ...favorites,
  ...reviews,
  ...auth,
  ...roles,
  ...profile
];

export const router = createRouter({
  history: createWebHistory(),
  routes
});

router.beforeEach((to, from) => {
  const authStore = useAuthStore();
});