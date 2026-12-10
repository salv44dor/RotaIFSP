
document.addEventListener("DOMContentLoaded", () => {

    const emailInput = document.getElementById("email");
    const cadForm = document.getElementById("cad-form");
    const btnSubmit = document.getElementById("btnSubmit");

    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    // VALIDAÇÃO DE E-MAIL
    if (cadForm && emailInput) {

        cadForm.addEventListener("submit", function (event) {

            const valido = emailRegex.test(emailInput.value.trim());

            emailInput.classList.toggle("is-invalid", !valido);

            if (!valido) {
                event.preventDefault();
                emailInput.focus();
        
            }

        });

        emailInput.addEventListener("input", () => {
            emailInput.classList.remove("form-control-invalid");
        });
    }

    // SALVAR E RECUPERAR CAMPOS
    const campos = document.querySelectorAll(".salvar-valor");

    campos.forEach(campo => {

        const chave = `${location.pathname}-${campo.name}`;
        const valor = sessionStorage.getItem(chave);

        if (valor !== null) {
            campo.value = valor;
        }

        const salvar = () => {
            sessionStorage.setItem(chave, campo.value);
        };

        campo.addEventListener("input", salvar);    
        campo.addEventListener("change", salvar);
    });

    // MOSTRAR / OCULTAR SENHA
    const password = document.getElementById("password");
    const toggle = document.getElementById("mostrarSenha");

    if (password && toggle) {

        toggle.addEventListener("click", () => {

            const mostrando = password.type === "text";

            password.type = mostrando ? "password" : "text";

            toggle.textContent = mostrando
                ? "Mostrar senha"
                : "Ocultar senha";

        });

    }

    const formulario = document.getElementById("cad-form");

    formulario.addEventListener("submit", function() {

        const campos = [
            "user",
            "phone",
            "cpf",
            "data_nascimento",
            "rua",
            "bairro",
            "num_casa",
            "cidade"
        ];

        campos.forEach(nome => {

            const chave = Object.keys(sessionStorage).find(
                chave => chave.endsWith("-" + nome)
            );

            if (chave) {

                const input = document.createElement("input");

                input.type = "hidden";
                input.name = nome;
                input.value = sessionStorage.getItem(chave);

                formulario.appendChild(input);
            }

        });

    });
    
});
