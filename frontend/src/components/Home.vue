<script setup>
import { computed } from "vue";
import { useRouter } from "vue-router";
import { useUiStore } from "../stores/ui.js"; 
import Footer from "../components/Footer.vue";
import HomeReviewSection from "../components/Reviews/HomeReviewSection.vue";

const router = useRouter();
const uiStore = useUiStore(); 
const isSidebarCollapsed = computed(() => uiStore.isSidebarCollapsed);

function irAlCatalogo() {
    router.push({ name: "Products" });
}

function comoLlegar() {
    window.open("https://www.google.com/maps/place/Zona+oil+Lubricentro/@-40.7516991,-63.27505,17z/data=!3m1!4b1!4m6!3m5!1s0x95f6c7d932395e1f:0x3fab51de28ac727b!8m2!3d-40.7516991!4d-63.2724751!16s%2Fg%2F11y09v9xs5?entry=ttu&g_ep=EgoyMDI2MDcyMS4wIKXMDSoASAFQAw%3D%3D", "_blank");
}
</script>
<template>
    <div class="home-wrapper" :class="{ 'collapsed-sidebar': isSidebarCollapsed }">
        <section class="section-container hero-section">
            <div class="hero-info">
                <h2>EL CUIDADO QUE TU MOTOR SE MERECE</h2>
                <p>
                    En Zona Oil te garantizamos rendimiento y protección de élite con los mejores productos.
                    Confianza para tu vehículo.
                </p>
                <button @click="irAlCatalogo" class="btn-hero">
                    VER CATÁLOGO
                </button>
            </div>
            <div class="hero-img-box">
                <img src="https://cdn.sanity.io/images/b2yo7vr6/production/c4325fb56581326a40b6e8445f07d9f52534d20e-1279x853.jpg?w=1279&h=853&q=75&fit=max&auto=format"
                    alt="Zona Oil Lubricentro" />
            </div>
        </section>
        <section class="section-container local-section">
            <h2>¿NECESITÁS UN LUBRICENTRO DE CONFIANZA?</h2>
            <div class="features-list">
                <div class="feature-item">
                    <mdicon name="clock-outline" class="feature-icon" />
                    <span>Atención rápida</span>
                </div>
                <div class="feature-item">
                    <mdicon name="account-tie" class="feature-icon" />
                    <span>Asesoramiento profesional</span>
                </div>
                <div class="feature-item">
                    <mdicon name="calendar-check" class="feature-icon" />
                    <span>Sin turno previo</span>
                </div>
            </div>
            <button @click="comoLlegar" class="btn-llegar">
                CÓMO LLEGAR
            </button>
        </section>
        <section class="section-container benefits-grid">
            <div class="benefit-card">
                <mdicon name="shield-check" class="benefit-icon" />
                <h3>CALIDAD 100% ORIGINAL</h3>
                <p>Trabajamos exclusivamente con marcas líderes certificadas.</p>
            </div>
            <div class="benefit-card">
                <mdicon name="currency-usd" class="benefit-icon" />
                <h3>PRECIOS DIRECTOS</h3>
                <p>Comprá tus lubricantes y aditivos de forma mayorista o minorista.</p>
            </div>
            <div class="benefit-card">
                <mdicon name="layers" class="benefit-icon" />
                <h3>STOCK MULTIMARCA</h3>
                <p>Encontrá todos los productos que necesites en un solo lugar.</p>
            </div>
        </section>
        <section class="section-container reviews-wrapper">
            <HomeReviewSection />
        </section>
    </div>
</template>
<style scoped>
.home-wrapper {
    background-color: #0b0f17;
    color: #ffffff;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    width: auto;
    margin-left: 240px;
    padding-top: 70px;
    box-sizing: border-box;
    transition: margin-left 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.home-wrapper.collapsed-sidebar {
    margin-left: 75px;
}

.section-container {
    width: 100%;
    max-width: 1200px;
    padding: 3rem 1.5rem;
    box-sizing: border-box;
}

.hero-section {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 3rem;
    margin-top: 1rem;
}

.hero-info {
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    gap: 1.2rem;
    animation: slideInLeft 1s cubic-bezier(0.25, 1, 0.5, 1) forwards;
}

.hero-info h2 {
    color: #facc15;
    font-size: 2rem;
    font-weight: 900;
    letter-spacing: 1px;
    margin: 0;
    text-transform: uppercase;
}

.hero-info p {
    color: #cbd5e1;
    font-size: 1rem;
    line-height: 1.6;
    margin: 0;
    max-width: 500px;
}

.hero-img-box {
    flex: 1;
    display: flex;
    justify-content: center;
    animation: popUpBounce 1s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
}

.hero-img-box img {
    width: 100%;
    max-width: 520px;
    height: auto;
    border-radius: 12px;
    border: 2px solid #facc15;
    box-shadow: 0 0 20px rgba(250, 204, 21, 0.3);
    object-fit: cover;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.hero-img-box img:hover {
    transform: scale(1.02);
    box-shadow: 0 0 30px rgba(250, 204, 21, 0.5);
}

.local-section {
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 1.5rem;
}

.local-section h2 {
    color: #ffffff;
    font-size: 1.6rem;
    font-weight: 800;
    letter-spacing: 0.5px;
    margin: 0;
}

.features-list {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    align-items: flex-start;
}

.feature-item {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    color: #ffffff;
    font-size: 1.1rem;
    font-weight: 600;
}

.feature-icon {
    color: #facc15;
}

.benefits-grid {
    display: flex;
    justify-content: space-between;
    gap: 1.5rem;
}

.benefit-card {
    flex: 1;
    background-color: #161e2e;
    border: 2px solid #facc15;
    border-radius: 12px;
    padding: 2rem 1.5rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 1rem;
    box-shadow: 0 0 15px rgba(250, 204, 21, 0.25);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.benefit-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 0 25px rgba(250, 204, 21, 0.45);
}

.benefit-icon {
    color: #facc15;
    font-size: 2.5rem;
}

.benefit-card h3 {
    color: #ffffff;
    font-size: 1.1rem;
    font-weight: 800;
    letter-spacing: 0.5px;
    margin: 0;
}

.benefit-card p {
    color: #94a3b8;
    font-size: 0.9rem;
    line-height: 1.4;
    margin: 0;
}

.reviews-wrapper {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 2rem;
}

.section-title {
    color: #ffffff;
    font-size: 1.8rem;
    font-weight: 800;
    letter-spacing: 1px;
    margin: 0;
}

.btn-hero,
.btn-llegar {
    background-color: #facc15;
    color: #0b0f17;
    font-weight: 800;
    font-size: 0.95rem;
    padding: 0.8rem 2.2rem;
    border: none;
    border-radius: 25px;
    cursor: pointer;
    letter-spacing: 0.5px;
    box-shadow: 0 0 15px rgba(250, 204, 21, 0.5);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.btn-hero:hover,
.btn-llegar:hover {
    transform: scale(1.04);
    box-shadow: 0 0 25px rgba(250, 204, 21, 0.8);
}

@media (max-width: 768px) {

    .home-wrapper,
    .home-wrapper.collapsed-sidebar {
        margin-left: 0;
    }

    .hero-section {
        flex-direction: column;
        text-align: center;
    }

    .hero-info {
        align-items: center;
    }

    .benefits-grid {
        flex-direction: column;
    }
}

@keyframes slideInLeft {
    0% {
        opacity: 0;
        transform: translateX(-80px);
    }

    100% {
        opacity: 1;
        transform: translateX(0);
    }
}

@keyframes popUpBounce {
    0% {
        opacity: 0;
        transform: scale(0.7) translateY(30px);
    }

    70% {
        opacity: 1;
        transform: scale(1.05) translateY(-8px);
    }

    100% {
        opacity: 1;
        transform: scale(1) translateY(0);
    }
}
</style>