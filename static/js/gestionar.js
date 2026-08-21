let filtroActivo = "todos";

window.onload = function () {
    document.querySelector(".btn-filtro").classList.add("btn-activo");
    aplicarFiltros();
};

function getCSRFToken() {
    let cookie = document.cookie
        .split("; ")
        .find(row => row.startsWith("csrftoken"));

    return cookie ? cookie.split("=")[1] : "";
}

function showToast(mensaje, tipo = "success") {

    let container = document.getElementById("toast-container");

    let toast = document.createElement("div");
    toast.className = `toast ${tipo}`;
    toast.innerText = mensaje;

    container.appendChild(toast);

    setTimeout(() => {
        toast.remove();
    }, 3000);
}

function filtrar(estado, boton) {

    filtroActivo = estado;

    document
        .querySelectorAll(".btn-filtro")
        .forEach(btn => btn.classList.remove("btn-activo"));

    boton.classList.add("btn-activo");

    aplicarFiltros();
}

function buscar() {
    aplicarFiltros();
}

function aplicarFiltros() {

    let texto = document
        .getElementById("buscador")
        .value
        .toLowerCase();

    let filas = document.querySelectorAll("tbody tr");

    filas.forEach(fila => {

        let usuario = fila.children[0].innerText.toLowerCase();
        let semillero = fila.children[1].innerText.toLowerCase();
        let estado = fila.getAttribute("data-estado");

        let coincideTexto =
            usuario.includes(texto) ||
            semillero.includes(texto);

        let coincideEstado =
            filtroActivo === "todos" ||
            estado === filtroActivo;

        fila.style.display =
            (coincideTexto && coincideEstado)
                ? ""
                : "none";
    });

    actualizarContador();
}

function aprobar(id, boton) {

    if (!confirm("¿Deseas aprobar esta inscripción?")) {
        return;
    }

    fetch(`/solicitudes/aprobar/${id}/`, {
        method: "POST",
        headers: {
            "X-CSRFToken": getCSRFToken()
        }
    })
    .then(res => {
        if (!res.ok) throw new Error();
        return res.text();
    })
    .then(() => {

        let fila = boton.closest("tr");

        fila.querySelector("td:nth-child(3)").innerHTML =
            '<span class="aprobado">Aprobado</span>';

        fila.querySelector("td:nth-child(4)").innerHTML = "—";

        fila.setAttribute("data-estado", "aceptado");

        showToast("Inscripción aprobada ✔", "success");

        actualizarEstadisticas();
        aplicarFiltros();

    })
    .catch(() => {
        showToast("Error al aprobar", "error");
    });
}

function rechazar(id, boton) {

    if (!confirm("¿Deseas rechazar esta inscripción?")) {
        return;
    }

    fetch(`/solicitudes/rechazar/${id}/`, {
        method: "POST",
        headers: {
            "X-CSRFToken": getCSRFToken()
        }
    })
    .then(res => {
        if (!res.ok) throw new Error();
        return res.text();
    })
    .then(() => {

        let fila = boton.closest("tr");

        fila.querySelector("td:nth-child(3)").innerHTML =
            '<span class="rechazado">Rechazado</span>';

        fila.querySelector("td:nth-child(4)").innerHTML = "—";

        fila.setAttribute("data-estado", "rechazado");

        showToast("Inscripción rechazada", "warning");

        actualizarEstadisticas();
        aplicarFiltros();

    })
    .catch(() => {
        showToast("Error al rechazar", "error");
    });
}

function actualizarContador() {

    let filas = document.querySelectorAll("tbody tr");

    let pendientes = 0;

    filas.forEach(fila => {

        if (
            fila.style.display !== "none" &&
            fila.getAttribute("data-estado") === "pendiente"
        ) {
            pendientes++;
        }

    });

    document.getElementById("contador-pendientes").innerText = pendientes;
}

function actualizarEstadisticas() {

    let pendientes =
        document.querySelectorAll('tr[data-estado="pendiente"]').length;

    let aprobadas =
        document.querySelectorAll('tr[data-estado="aceptado"]').length;

    let rechazadas =
        document.querySelectorAll('tr[data-estado="rechazado"]').length;

    document.getElementById("totalPendientes").innerText = pendientes;
    document.getElementById("totalAprobadas").innerText = aprobadas;
    document.getElementById("totalRechazadas").innerText = rechazadas;

    actualizarContador();
}