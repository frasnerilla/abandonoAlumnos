// Espera a que el DOM esté completamente cargado
// Así evitamos errores de que los elementos todavía no existen
document.addEventListener("DOMContentLoaded", () => {

  // Función corta para acceder a elementos por id
  const $ = (id) => document.getElementById(id);

  // Cuando se hace clic en el botón "Predecir"
  $("btn").addEventListener("click", async () => {

    // Limpiamos mensajes anteriores
    $("error").textContent = "";
    $("status").textContent = "";

    // Obtenemos el archivo seleccionado
    const file = $("audio").files[0];

    // Si no se ha seleccionado ningún archivo, mostramos error
    if (!file) {
      $("error").textContent = "Selecciona un archivo de audio primero.";
      return;
    }

    // Desactivamos el botón mientras se procesa
    $("btn").disabled = true;
    $("status").textContent = "Procesando...";

    try {

      // Creamos un objeto FormData para enviar el audio al backend
      const fd = new FormData();
      fd.append("audio", file);

      // Hacemos la petición POST al endpoint de Flask
      const res = await fetch("/api/predict", {
        method: "POST",
        body: fd
      });

      // Convertimos la respuesta a JSON
      const data = await res.json();

      // Si el servidor devuelve error, lo lanzamos
      if (!res.ok) throw new Error(data.error || "Error desconocido");

      // Mostramos los datos recibidos en la tabla
      $("edad").textContent = data.edad ?? "—";
      $("faltas").textContent = data.faltas ?? "—";
      $("nota").textContent = data.nota ?? "—";
      $("repite").textContent = data.repite ?? "—";
      $("trabaja").textContent = data.trabaja ?? "—";
      $("horas").textContent = data.horas ?? "—";
      $("motivacion").textContent = data.motivacion ?? "—";

      // Mostramos la predicción final
      const predBox = $("pred");

      // Quitamos clases anteriores (alta/baja)
      predBox.classList.remove("alta", "baja");

      if (data.prediccion === "alta") {
        predBox.textContent = "ABANDONO: ALTA";
        predBox.classList.add("alta"); // Añade estilo visual
      } else {
        predBox.textContent = "ABANDONO: BAJA";
        predBox.classList.add("baja");
      }

      $("status").textContent = "Hecho ✅";

    } catch (e) {
      // Si ocurre algún error, lo mostramos en pantalla
      $("error").textContent = "Error: " + e.message;

    } finally {
      // Reactivamos el botón siempre, haya error o no
      $("btn").disabled = false;

      // Quitamos el mensaje de estado después de 2 segundos
      setTimeout(() => $("status").textContent = "", 2000);
    }
  });

});