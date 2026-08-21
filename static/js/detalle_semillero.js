function getCSRFToken() {

    const cookie = document.cookie
        .split("; ")
        .find(row => row.startsWith("csrftoken"));

    return cookie ? cookie.split("=")[1] : "";

}

function inscribirse(id, boton) {

    fetch(`/solicitudes/inscribirse/${id}/`, {

        method: "POST",

        headers: {
            "X-CSRFToken": getCSRFToken()
        }

    })
    .then(response => response.json())
    .then(data => {

        if (data.estado === "ok") {

            boton.textContent = "Pendiente";
            boton.disabled = true;

        }

        if (data.estado === "existe") {

            boton.textContent = "Ya inscrito";
            boton.disabled = true;

        }

    })
    .catch(error => {

        console.error("Error:", error);
        alert("Ocurrió un error al realizar la inscripción.");

    });

}