export const orders = [
  {
    path: "/carrito",
    name: "Cart",
    component: () => import("../views/CartView.vue"),
    meta: {
      rol_access: ["cliente"],
      required_auth: true,
      orden: 500,
      menu: true
    }
  },
  {
    path: "/mis-pedidos",
    name: "MyOrders",
    component: () => import("../views/MyOrderView.vue"),
    meta: {
      rol_access: ["cliente"],
      required_auth: true,
      orden: 501,
      menu: true
    }
  },
  {
    path: "/pedidos/:id",
    name: "OrderDetail",
    component: () => import("../views/MyOrderDetailView.vue"),
    meta: {
      rol_access: ["cliente"],
      required_auth: true,
      orden: 502,
      menu: false
    }
  },
  /*{
    path: "/admin/pedidos",
    name: "AdminOrders",
    component: () => import("../views/"),
    meta: {
      rol_access: ["admin"],
      required_auth: true,
      orden: 503,
      menu: true
    }
  }*/
];