const API = { baseURL: window.API_BASE_URL || "/api/v1",

getToken() {
    return localStorage.getItem("access_token");
},

async request(endpoint, options = {}) {
    const token = this.getToken();

    const url = `${this.baseURL.replace(/\/+$/, "")}/${endpoint.replace(/^\/+/, "")}`;

    const headers = {
        "Content-Type": "application/json",
        ...options.headers
    };

    if (token) {
        headers.Authorization = `Bearer ${token}`;
    }

    const response = await fetch(url, {
        ...options,
        headers
    });

    if (
        response.status === 401 &&
        !options._retry &&
        localStorage.getItem("refresh_token") &&
        endpoint !== "/auth/login/" &&
        endpoint !== "/auth/refresh/"
    ) {
        const refreshResponse = await fetch(
            `${this.baseURL}/auth/refresh/`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    refresh: localStorage.getItem("refresh_token")
                })
            }
        );

        if (refreshResponse.ok) {
            const refreshData = await refreshResponse.json();

            localStorage.setItem("access_token", refreshData.access);

            if (refreshData.refresh) {
                localStorage.setItem("refresh_token", refreshData.refresh);
            }

            return this.request(endpoint, {
                ...options,
                _retry: true
            });
        }

        this.logout();
        throw new Error("Сессия истекла. Войдите снова.");
    }

    const data = await response.json().catch(() => ({}));

    if (!response.ok) {
        throw new Error(
            data.detail ||
            data.message ||
            JSON.stringify(data) ||
            "Ошибка запроса"
        );
    }

    return data;
},

get(endpoint) {
    return this.request(endpoint);
},

post(endpoint, body) {
    return this.request(endpoint, {
        method: "POST",
        body: JSON.stringify(body)
    });
},

patch(endpoint, body) {
    return this.request(endpoint, {
        method: "PATCH",
        body: JSON.stringify(body)
    });
},

logout() {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
    window.location.href = "/login/";
}
};