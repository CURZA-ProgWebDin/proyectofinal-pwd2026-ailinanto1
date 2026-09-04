export const favorites = [{
    path: "/favoritos",
    name: "Favorites",
    component: () => import("../views/FavoritesView.vue"),
    meta: {
        required_auth: false,
        orden: 700,
        menu: true
    }
},
{
    path: "/favoritos/create",
    component: () => import("../components/Favorites/FavoritesCreate.vue"),
    name: "FavoritesCreate",
    meta: {
        rol_access: ["admin"],
        required_auth: true,
        orden: 701,
        menu: false
    }
},
{
    path: "/favoritos/edit/:id",
    component: () => import("../components/Favorites/FavoritesEdit.vue"),
    name: "FavoritesEdit",
    meta: {
        rol_access: ["admin"],
        required_auth: true,
        orden: 702,
        menu: false
    }
}
]