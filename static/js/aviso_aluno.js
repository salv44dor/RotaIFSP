document.addEventListener('DOMContentLoaded', function () {

    const meuModal = document.getElementById('modalAviso');

    meuModal.addEventListener('show.bs.modal', function (event) {

        const aviso = event.relatedTarget;

        const titulo = aviso.dataset.titulo;
        const descricao = aviso.dataset.descricao;
        const autor = aviso.dataset.autor;
        const data = aviso.dataset.data;
        const tipo = aviso.dataset.tipo;

        document.getElementById('modalTitulo').textContent = titulo;
        document.getElementById('modalDescricao').textContent = descricao;
        document.getElementById('modalAutor').textContent = autor;
        document.getElementById('modalData').textContent = data;

        const imagem = document.getElementById('modalImagem');

        if (tipo === 'INFORMACAO') {
            imagem.src = imagem.dataset.info;
        }
        else if (tipo === 'EVENTO') {
            imagem.src = imagem.dataset.evento;
        }
        else if (tipo === 'EMERGENCIA') {
            imagem.src = imagem.dataset.emergencia;
        }
    });

});