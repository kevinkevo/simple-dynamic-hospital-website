// slider.js
document.addEventListener('DOMContentLoaded', function() {
    const slides = document.querySelectorAll('.slide');
    const dots = document.querySelectorAll('.slider-dot');

    if (!slides.length || !dots.length) {
        console.warn('Slides or dots not found!');
        return;
    }

    let currentSlide = 0;
    let slideInterval;

    function showSlide(index) {
        slides.forEach((slide, i) => {
            slide.classList.toggle('opacity-100', i === index);
            slide.classList.toggle('opacity-0', i !== index);
        });
        dots.forEach((dot, i) => {
            dot.classList.toggle('bg-blue-500', i === index);
            dot.classList.toggle('bg-gray-300', i !== index);
        });
        currentSlide = index;
    }

    function nextSlide() {
        currentSlide = (currentSlide + 1) % slides.length;
        showSlide(currentSlide);
    }

    function restartInterval() {
        clearInterval(slideInterval);
        slideInterval = setInterval(nextSlide, 8000);
    }

    dots.forEach((dot, index) => {
        dot.addEventListener('click', function() {
            showSlide(index);
            restartInterval();
        });
    });

    // Initialize
    showSlide(currentSlide);
    slideInterval = setInterval(nextSlide, 8000);
});