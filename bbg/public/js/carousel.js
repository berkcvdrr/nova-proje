// Bootstrap carousel için ek JS kodu (otomatik geçiş ve başlatma)
document.addEventListener('DOMContentLoaded', function() {
    var upsCarousel = document.getElementById('upsCarousel');
    if (upsCarousel) {
        new bootstrap.Carousel(upsCarousel, {
            interval: 3000,
            wrap: true
        });
    }
    var kameraCarousel = document.getElementById('kameraCarousel');
    if (kameraCarousel) {
        new bootstrap.Carousel(kameraCarousel, {
            interval: 3000,
            wrap: true
        });
    }
    var diyafonCarousel = document.getElementById('diyafonCarousel');
    if (diyafonCarousel) {
        new bootstrap.Carousel(diyafonCarousel, {
            interval: 3000,
            wrap: true
        });
    }
});
