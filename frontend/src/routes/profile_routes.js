export const profile = [{
    path: "/perfil",
    name: "Profile",
    component: () => import("../views/ProfileView.vue"),
    meta: {
        rol_access: ["cliente"],
        required_auth: true,
        orden: 900,
        menu: true
    }
},{
    path: "/perfil/edit/:id",
    component: () => import("../components/Profile/ProfileEdit.vue"),
    name: "ProfileEdit",
    meta: {
        rol_access: ["cliente"],
        required_auth: true,
        orden: 902,
        menu: false
    }
}];

