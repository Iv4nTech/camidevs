// Carrusel de novedades
(function () {
    const track = document.querySelector('.carrusel-track');
    const slides = track.children;
    const puntos = document.querySelector('.carrusel-puntos');
    let actual = 0;
    let timer;

    for (let i = 0; i < slides.length; i++) {
        const punto = document.createElement('button');
        punto.className = 'carrusel-punto';
        punto.setAttribute('aria-label', 'Ir a la novedad ' + (i + 1));
        punto.addEventListener('click', () => { irA(i); reiniciar(); });
        puntos.appendChild(punto);
    }

    function irA(i) {
        actual = (i + slides.length) % slides.length;
        track.style.transform = 'translateX(-' + actual * 100 + '%)';
        [...puntos.children].forEach((p, j) => p.classList.toggle('active', j === actual));
    }

    function reiniciar() {
        clearInterval(timer);
        timer = setInterval(() => irA(actual + 1), 5000);
    }

    document.querySelectorAll('.carrusel-flecha').forEach(btn =>
        btn.addEventListener('click', () => { irA(actual + Number(btn.dataset.dir)); reiniciar(); })
    );

    irA(0);
    reiniciar();
})();
