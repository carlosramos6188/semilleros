
function getCSRFToken() {
    let cookie = document.cookie.split('; ')
        .find(row => row.startsWith('csrftoken'));
    return cookie ? cookie.split('=')[1] : '';
}

function inscribirse(semilleroId, boton) {

    fetch(`/solicitudes/inscribirse/${semilleroId}/`, {
        method: 'POST',
        headers: {
            'X-CSRFToken': getCSRFToken(),
            'Content-Type': 'application/json'
        }
    })
    .then(response => {
        if (!response.ok) {
            throw new Error("Error en la petición");
        }
        return response.json();
    })
    .then(data => {

        if (data.estado === 'ok') {
            boton.innerText = "Pendiente";
            boton.className = "pendiente";
            boton.disabled = true;

        } else if (data.estado === 'existe') {
            boton.innerText = "Ya inscrito";
            boton.className = "pendiente";
            boton.disabled = true;
        }

    })
    .catch(error => {
        console.error(error);
        alert("Error");
    });
}

// ==========================
// BUSCADOR DE SEMILLEROS
// ==========================

const buscador = document.getElementById("buscarSemillero");

if (buscador) {

    buscador.addEventListener("keyup", function () {

        const texto = this.value.toLowerCase();

        const tarjetas = document.querySelectorAll(".semillero-card");

        tarjetas.forEach(function (tarjeta) {

            const nombre = tarjeta.querySelector("h3").textContent.toLowerCase();

            if (nombre.includes(texto)) {
                tarjeta.style.display = "flex";
            } else {
                tarjeta.style.display = "none";
            }

        });

    });

}