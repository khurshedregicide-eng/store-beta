document.addEventListener("DOMContentLoaded", async () => {
    const container = document.getElementById("productDetail");

    try {
        const product = await Products.getById(window.PRODUCT_ID);

        container.innerHTML = `
            <div class="product-card">
                <div class="product-image">
                    ${product.image
                        ? `<img src="${Products.escape(product.image)}" alt="">`
                        : "✦"
                    }
                </div>
                <div class="product-info">
                    <h2>${Products.escape(product.name)}</h2>
                    <p>${Products.escape(product.description || "")}</p>
                    <div class="product-price">
                        ${Products.escape(product.price)} сом
                    </div>
                    <button class="btn btn-primary" id="addToCart">
                        Добавить в корзину
                    </button>
                </div>
            </div>
        `;

    } catch (error) {
        container.textContent = "Не удалось загрузить товар.";
        console.error(error);
    }
});