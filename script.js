// Registrar fecha
function registrarFecha() {
    const fecha = document.getElementById("fecha").value;
    const mensaje = document.getElementById("mensaje");

    if (!fecha) {
        mensaje.textContent = "Por favor selecciona una fecha.";
        mensaje.style.color = "red";
        return;
    }

    mensaje.textContent = "Fecha registrada: " + fecha;
    mensaje.style.color = "green";
}

// Agregar evento al carrito
function agregarCarrito(nombre, precio) {
    let total = parseFloat(localStorage.getItem("totalCarrito")) || 0;
    total += precio;
    localStorage.setItem("totalCarrito", total);

    document.getElementById("total").textContent = total;
    alert(nombre + " agregado al carrito por $" + precio);
}

// Mostrar total al cargar la página
window.onload = function() {
    let total = parseFloat(localStorage.getItem("totalCarrito")) || 0;
    document.getElementById("total").textContent = total;
}

// Vaciar carrito
function vaciarCarrito() {
    localStorage.removeItem("totalCarrito");
    document.getElementById("total").textContent = "0";
    alert("Carrito vaciado");
}
