const select = document.getElementById('statusSelect');
const form = document.getElementById('formStatus');

const modalElement = document.getElementById('confirmacaoModal');
const modal = new bootstrap.Modal(modalElement);

let valorAnterior = select.value;

select.addEventListener('change', function () {
    modal.show();
});


document.getElementById('confirmar').addEventListener('click', function () {
    form.submit();
});


modalElement.addEventListener('hidden.bs.modal', function () {
    select.value = valorAnterior;
});