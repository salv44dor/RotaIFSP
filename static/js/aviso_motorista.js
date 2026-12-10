document.addEventListener('DOMContentLoaded', function () {

    // MODAL DE EDIÇÃO
    const modalEdit = document.getElementById('modalEdit')
    const tipoAviso = document.getElementById("tipoAviso")
    const modalImagem = document.getElementById("modalImagem")
    const imagensAviso = {
        INFORMACAO: modalImagem.dataset.info,
        EVENTO: modalImagem.dataset.evento,
        EMERGENCIA: modalImagem.dataset.emergencia
    };

    tipoAviso.addEventListener("change", function () {
        modalImagem.src = imagensAviso[this.value]
    });

    modalEdit.addEventListener('show.bs.modal', function (event) {
        const aviso = event.relatedTarget

        const idAviso = aviso.dataset.id
        const titulo = aviso.dataset.titulo
        const descricao = aviso.dataset.descricao
        const autor = aviso.dataset.autor
        const data = aviso.dataset.data
        const tipo = aviso.dataset.tipo
        const destinatario = aviso.dataset.destinatario

        document.getElementById('modalTitulo').value = titulo
        document.getElementById('modalDescricao').value = descricao
        document.getElementById('modalAutor').textContent = autor
        document.getElementById('modalData').textContent = data

        tipoAviso.value = tipo

        modalImagem.src = imagensAviso[tipo]

        document.getElementById('destinatarioAviso').value = destinatario

        document.getElementById('formUpdate').action =
            `/avisos/update/${idAviso}`

    });

    const modalDelete = document.getElementById("modalDelete");

    modalDelete.addEventListener("show.bs.modal", function (event) {
        const botao = event.relatedTarget;

        const imagemDelete = document.getElementById("imagemDelete");

        const idAviso = botao.dataset.id;
        const tituloAviso = botao.dataset.titulo;
        const autorAviso = botao.dataset.autor;
        const tipo = botao.dataset.tipo;

        imagemDelete.src = imagensAviso[tipo];

        document.getElementById("deleteTitulo").textContent = tituloAviso;
        document.getElementById("deleteAutor").textContent = autorAviso;

        document.getElementById("formDelete").action =
            `/avisos/delete/${idAviso}`;
    });

    const tipoCreate = document.getElementById("tipoAvisoCreate");
    const imagemCreate = document.getElementById("imagemCreate");

    const imagensCreate = {
        INFORMACAO: imagemCreate.dataset.info,
        EVENTO: imagemCreate.dataset.evento,
        EMERGENCIA: imagemCreate.dataset.emergencia
    };

    tipoCreate.addEventListener("change", function () {
        imagemCreate.src = imagensCreate[this.value];
    });
});