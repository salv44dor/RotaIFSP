document.addEventListener("DOMContentLoaded", () => {
    const password = document.getElementById("password");
    const toggle = document.getElementById("mostrarSenha");

    toggle.addEventListener("click", () => {

        const mostrando = password.type === "text";

        password.type = mostrando ? "password" : "text";

        toggle.textContent = mostrando ? "Mostrar senha" : "Ocultar senha";
    });
});