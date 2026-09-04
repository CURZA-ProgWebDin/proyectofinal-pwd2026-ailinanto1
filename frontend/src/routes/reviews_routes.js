export const reviews = [{
    path: "/resenas",
    name: "Reviews",
    component: () => import("../views/ReviewsView.vue"),
    meta: {
        required_auth: false,
        orden: 800,
        menu: true
    }
},
{
    path: "/resenas/create",
    component: () => import("../components/Reviews/ReviewsCreate.vue"),
    name: "ReviewsCreate",
    meta: {
        rol_access: ["admin", "cliente"],
        required_auth: true,
        orden: 801,
        menu: false
    }
},
{
    path: "/resenas/edit/:id",
    component: () => import("../components/Reviews/ReviewsEdit.vue"),
    name: "ReviewsEdit",
    meta: {
        rol_access: ["admin", "cliente"],
        required_auth: true,
        orden: 802,
        menu: false
    }
}
]