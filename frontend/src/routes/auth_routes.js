export const auth = [
    {
        path: "/login",
        component: () => import("../views/AuthView.vue"),
        name: "Login",
        meta: {
            required_auth: false,
            orden: 2,
            menu: true,
            ocultarFooter: true
        }
    }
];