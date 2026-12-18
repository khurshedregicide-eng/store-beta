document.addEventListener("DOMContentLoaded", () => {
    Products.renderFeatured();

    const search = document.getElementById("productSearch");

    search?.addEventListener("input", async () => {
        const query = search.value.toLowerCase();

        const container = document.getElementById("featuredProducts");

        try {
            const response = await Products.getAll();
            const items = Array.isArray(response)
                ? response
                : response.results || [];

            const filtered = items.filter(item =>
                String(item.name).toLowerCase().includes(query)
            );

            container.innerHTML = filtered.length
                ? filtered.map(item => `
                    <article class="product-card">
                        <div class="product-info">
                            <h3>${Products.escape(item.name)}</h3>
                            <span class="product-price">
                                ${Products.escape(item.price)} сом
                            </span>
                        </div>
                    </article>
                `).join("")
                : '<div class="empty-state">Ничего не найдено</div>';

        } catch (error) {
            console.error(error);
        }
    });
});