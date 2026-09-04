export const contact = [{
    path: "/contacto",
    name: "Contact",
    component: () => import("../views/ContactView.vue"),
    meta: {
        required_auth: false,
        orden: 600,
        menu: true
    }
},
{
    path: "/contact/edit/:id",
    component: () => import("../components/Contact/ContactEdit.vue"),
    name: "ContactEdit",
    meta: {
        rol_access: ["admin"],
        required_auth: true,
        orden: 602,
        menu: false
    }
}
]