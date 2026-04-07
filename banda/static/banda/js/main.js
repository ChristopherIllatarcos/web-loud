/**
 * LOUD METAL CHILE - Main Scripts
 */

document.addEventListener('DOMContentLoaded', function() {
    
    // --- 1. CONFIGURACIÓN DEL CARRUSEL (VERSOS LOUD) ---
    const swiperContainer = document.querySelector(".mySwiper");
    if (swiperContainer) {
        new Swiper(".mySwiper", {
            slidesPerView: 1,
            spaceBetween: 20,
            centeredSlides: true,
            loop: true,
            grabCursor: true,
            autoplay: { delay: 4000, disableOnInteraction: false },
            pagination: { el: ".swiper-pagination", clickable: true },
            navigation: { nextEl: ".swiper-button-next", prevEl: ".swiper-button-prev" },
            breakpoints: {
                768: { slidesPerView: 2, spaceBetween: 30 },
                1024: { slidesPerView: 3, spaceBetween: 40 }
            }
        });
        console.log("Versos Loud: Carrusel iniciado.");
    }

    // --- 2. SMOOTH SCROLL (Ajustado para no romper el menú) ---
    // Solo aplica a links que tengan un ID específico (ej: #seccion) y NO a los de volver arriba (#)
    const linksInternos = document.querySelectorAll('a[href^="#"]:not([href="#"])');
    
    linksInternos.forEach(link => {
        link.addEventListener('click', function(e) {
            const targetId = this.getAttribute('href');
            const targetElement = document.querySelector(targetId);

            if (targetElement) {
                e.preventDefault();
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // --- 3. CROSSFADE LÍNEA DE TIEMPO ---
    const slides = document.querySelectorAll('.slide-bg');
    if (slides.length > 0) {
        let currentIndex = 0;
        slides[0].classList.add('active');
        setInterval(() => {
            slides[currentIndex].classList.remove('active');
            currentIndex = (currentIndex + 1) % slides.length;
            slides[currentIndex].classList.add('active');
        }, 2000);
    }

    // --- 4. BOTÓN SUBIR (Lógica mejorada) ---
    const btnSubir = document.getElementById("btn-subir-loud");
    if (btnSubir) {
        window.addEventListener("scroll", function() {
            let posicion = window.pageYOffset || document.documentElement.scrollTop;
            if (posicion > 300) {
                btnSubir.style.display = "flex";
                setTimeout(() => { btnSubir.style.opacity = "1"; }, 10);
            } else {
                btnSubir.style.opacity = "0";
                setTimeout(() => { 
                    if(window.pageYOffset <= 300) btnSubir.style.display = "none"; 
                }, 400);
            }
        });

        btnSubir.addEventListener("click", function(e) {
            e.preventDefault();
            window.scrollTo({ top: 0, behavior: "smooth" });
        });
    }
});