const Auth = { 
    async login(email, password) { 
    const data = await API.post("/auth/login/", { email:email, password:password });
    localStorage.setItem("access_token", data.access);
    localStorage.setItem("refresh_token", data.refresh);

    return data;
},

async register(userData) {
    return await API.post("/auth/register/", userData);
},

async getProfile() {
    return await API.get("/auth/me/");
},

logout() {
    API.logout();
},

isAuthenticated() {
    return Boolean(API.getToken());
}
};

document.addEventListener("DOMContentLoaded", () => { const authButton = document.getElementById("authButton");
    if (authButton && Auth.isAuthenticated()) {
    authButton.textContent = "Мой профиль";
    authButton.href = "/profile/";
}
});