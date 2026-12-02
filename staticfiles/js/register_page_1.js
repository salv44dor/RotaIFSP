
document.addEventListener("DOMContentLoaded", () => {

    const cpfInput = document.getElementById("cpf");
    const phoneInput = document.getElementById("phone")

    let phoneRegex;

    cpfInput.addEventListener("input", function () {
        let valor = this.value.replace(/\D/g, "");

        valor = valor.slice(0, 11);

        valor = valor.replace(/(\d{3})(\d)/, "$1.$2");
        valor = valor.replace(/(\d{3})(\d)/, "$1.$2");
        valor = valor.replace(/(\d{3})(\d{1,2})$/, "$1-$2");

        this.value = valor;
    });

    phone.addEventListener("input", function () {
        let valor = this.value.replace(/\D/g, "").slice(0, 11);

        if (valor.length <= 2) {
            this.value = valor;
        } 
        else if (valor.length <= 3) {
            this.value = `(${valor.slice(0, 2)}) ${valor.slice(2)}`;
        } 
        else if (valor.length <= 7) {
            this.value = `(${valor.slice(0, 2)}) ${valor.slice(2, 3)} ${valor.slice(3)}`;
        } 
        else {
            this.value = `(${valor.slice(0, 2)}) ${valor.slice(2, 3)} ${valor.slice(3, 7)}-${valor.slice(7)}`;
        }
    });


});
