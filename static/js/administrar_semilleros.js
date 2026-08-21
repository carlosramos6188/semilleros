document.addEventListener("DOMContentLoaded", () => {

    const buscador = document.getElementById("buscarSemillero");

    if (!buscador) return;

    buscador.addEventListener("keyup", function () {

        const texto = this.value.toLowerCase();

        document.querySelectorAll(".card-semillero").forEach(card => {

            const contenido = card.innerText.toLowerCase();

            card.style.display = contenido.includes(texto)
                ? ""
                : "none";

        });

    });

});