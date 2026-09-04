export const roles = [{
    path: "/roles",
    name: "Roles",
    component: () => import("../views/RolesView.vue"),
    meta: {
        rol_access: ["admin"],
        required_auth: true,
        orden: 200,
        menu: true
    }
},
{
    path: "/roles/create",
    component: () => import("../components/Roles/RolesCreate.vue"),
    name: "RolesCreate",
    meta: {
        rol_access: ["admin"],
        required_auth: true,
        orden: 201,
        menu: false
    }
},
{
    path: "/roles/edit",
    component: () => import("../components/roles/RolesEdit.vue"),
    name: "RolesEdit",
    meta: {
        rol_access: ["admin"],
        required_auth: true,
        orden: 202,
        menu: false
    }
}
]