console.log("Dog Adoption API Documentation Loaded");

/*
=========================================
Mostrar mensaje al cargar
=========================================
*/

window.onload = () => {

    const message = document.getElementById("message");

    message.innerHTML =
        "Welcome to Dog Adoption API Documentation";
};


/*
=========================================
Copiar JSON al portapapeles
=========================================
*/

function copyJson(id) {

    const text =
        document.getElementById(id).innerText;

    navigator.clipboard.writeText(text);

    alert("JSON copied successfully");
}