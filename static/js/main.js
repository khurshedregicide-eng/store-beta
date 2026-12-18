
document.addEventListener("DOMContentLoaded", () => {

    // Мобильное меню
    const menuButton = document.getElementById("mobileMenu");
    const navLinks = document.querySelector(".nav-links");

    menuButton?.addEventListener("click", () => {
        navLinks?.classList.toggle("active");
    });

    // Закрытие меню при переходе
    navLinks?.querySelectorAll("a").forEach(link => {
        link.addEventListener("click", () => {
            navLinks.classList.remove("active");
        });
    });

    // Корзина: пока локальный счётчик-заглушка
    const cartCount = document.getElementById("cartCount");

    if (cartCount) {
        cartCount.textContent =
            localStorage.getItem("cart_count") || "0";
    }

});
