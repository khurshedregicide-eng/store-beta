
document.addEventListener("DOMContentLoaded", () => {
    const loginForm = document.getElementById("loginForm");
    const registerForm = document.getElementById("registerForm");
    const message = document.getElementById("authMessage");

    loginForm?.addEventListener("submit", async event => {
        event.preventDefault();

        const form = new FormData(loginForm);

        try {
            await Auth.login(
                form.get("username"),
                form.get("password")
            );

            window.location.href = "/profile/";
        } catch (error) {
            message.textContent = error.message;
        }
    });

    registerForm?.addEventListener("submit", async event => {
        event.preventDefault();

        const form = new FormData(registerForm);

        if (form.get("password") !== form.get("password_confirm")) {
            message.textContent = "Пароли не совпадают";
            return;
        }

        try {
            await Auth.register({
                username: form.get("username"),
                email: form.get("email"),
                password: form.get("password"),
                password_confirm: form.get("password_confirm")
            });

            message.style.color = "#80e6a0";
            message.textContent = "Регистрация успешна! Теперь войдите.";

            registerForm.reset();
        } catch (error) {
            message.style.color = "#ff8585";
            message.textContent = error.message;
        }
    });
});
