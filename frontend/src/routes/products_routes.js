export const products = [{
    path: "/productos",
    name: "Products",
    component: () => import("../views/ProductsView.vue"),
    meta: {
        required_auth: false,
        orden: 400,
        menu: true
    }
},
{
    path: "/productos/create",
    component: () => import("../components/Products/ProductsCreate.vue"),
    name: "ProductsCreate",
    meta: {
        rol_access: ["admin"],
        required_auth: true,
        orden: 401,
        menu: false
    }
},
{
    path: "/products/edit/:id",
    component: () => import("../components/Products/ProductsEdit.vue"),
    name: "ProductsEdit",
    meta: {
        rol_access: ["admin"],
        required_auth: true,
        orden: 402,
        menu: false
    }
}
]