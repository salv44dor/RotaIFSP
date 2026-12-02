
document.addEventListener("DOMContentLoaded", () => {

    const cpfInput = document.getElementById("cpf");
    const emailInput = document.getElementById("email");
    const cadAvisoText = document.getElementById("cad-feedback");
    const cadForm = document.getElementById("cad-form");

    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    cpfInput.addEventListener("input", function () {
        let valor = this.value.replace(/\D/g, "");

        valor = valor.slice(0, 11);

        valor = valor.replace(/(\d{3})(\d)/, "$1.$2");
        valor = valor.replace(/(\d{3})(\d)/, "$1.$2");
        valor = valor.replace(/(\d{3})(\d{1,2})$/, "$1-$2");

        this.value = valor;
    });

    cadForm.addEventListener("submit", function (event) {

        if (!emailRegex.test(emailInput.value)) {

            event.preventDefault();

            const valido = emailRegex.test(this.value);

            this.classList.toggle("form-control-invalid", !valido);

            cadAvisoText.classList.toggle("d-none", valido);

            if (!valido) {
                cadAvisoText.innerHTML = "Digite um e-mail válido.";
            }

            emailInput.classList.add("form-control-invalid");

            cadAvisoText.textContent = "Digite um e-mail válido.";
            cadAvisoText.classList.remove("d-none");

            emailInput.focus();
        }

    });

});
