
const Products = {
    async getAll() {
        return await API.get("/products/");
    },

    async getById(id) {
        return await API.get(`/products/${id}/`);
    },

    async renderFeatured() {
        const container = document.getElementById("featuredProducts");

        if (!container) return;

        try {
            const response = await this.getAll();

            const items = Array.isArray(response)
                ? response
                : response.results || [];

            if (!items.length) {
                container.innerHTML = `
                    <div class="empty-state">
                        Пока товаров нет.
                    </div>
                `;
                return;
            }

            container.innerHTML = items.slice(0, 8).map(product => {
                const image = product.image || "";

                return `
                    <article class="product-card">
                        <a href="/products/${product.id}/">
                            <div class="product-image">
                                ${image
                                    ? `<img src="${this.escape(image)}" alt="${this.escape(product.name)}">`
                                    : `<span>✦</span>`
                                }
                            </div>
                        </a>

                        <div class="product-info">
                            <h3>${this.escape(product.name)}</h3>

                            <span class="product-price">
                                ${this.escape(product.price)} сом
                            </span>

                            <a href="/products/${product.id}/"
                               class="product-buy">
                                Подробнее →
                            </a>
                        </div>
                    </article>
                `;
            }).join("");

        } catch (error) {
            console.error("Products API:", error);

            container.innerHTML = `
                <div class="empty-state">
                    Не удалось загрузить товары.
                </div>
            `;
        }
    },

    escape(value) {
        return String(value ?? "").replace(/[&<>"']/g, char => ({
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;"
        })[char]);
    }
};

document.addEventListener("DOMContentLoaded", () => {
    Products.renderFeatured();
});
