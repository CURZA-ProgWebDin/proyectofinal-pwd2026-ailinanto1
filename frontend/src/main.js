import { createApp } from 'vue';
import App from './App.vue';
import { createPinia } from 'pinia';
import { router } from './routes';
import piniaPluginPersistedstate from "pinia-plugin-persistedstate";
import mdiVue from 'mdi-vue/v3'
import * as mdijs from "@mdi/js";
import './style.css';

const app = createApp(App);
const pinia = createPinia();

pinia.use(piniaPluginPersistedstate);
app.use(pinia);
app.use(router);
app.use(mdiVue, { icons: mdijs });
app.mount('#app');