export const categories = [{
    path: "/categorias",
    name: "Categories",
    component: () => import("../views/CategoriesView.vue"),
    meta: {
        required_auth: false,
        orden: 300,
        menu: true
    }
},
{
    path: "/categorias/create",
    component: () => import("../components/Categories/CategoriesCreate.vue"),
    name: "CategoriesCreate",
    meta: {
        rol_access: ["admin"],
        required_auth: true,
        orden: 301,
        menu: false
    }
},
{
    path: "/categories/edit/:id",
    component: () => import("../components/Categories/CategoriesEdit.vue"),
    name: "CategoriesEdit",
    meta: {
        rol_access: ["admin"],
        required_auth: true,
        orden: 302,
        menu: false
    }
}
]