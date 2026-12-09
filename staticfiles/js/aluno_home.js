

const mapa = L.map('mapa').setView([-20.4, -49.9], 13);

L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    referrerPolicy: 'strict-origin-when-cross-origin'
}).addTo(mapa);


L.marker([-20.4, -49.9])
    .addTo(mapa)
    .bindPopup('Ponto de embarque');