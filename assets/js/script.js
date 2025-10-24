document.getElementById("enviar").addEventListener("click", async () => {
  const prompt = document.getElementById("prompt").value.trim();
  const proceso = document.getElementById("proceso");
  const respuesta = document.getElementById("respuesta");

  if (!prompt) {
    respuesta.textContent = "⚠️ Por favor, escribe una pregunta antes de enviar.";
    return;
  }

  proceso.textContent = "⏳ Procesando...";
  respuesta.innerHTML = "";

  try {
    const response = await fetch("http://localhost:8000/api/solve", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        problem_statement: prompt,
        language: "python",
        detail: "estandar",
        level: "intermedio"
      })
    });

    if (!response.ok) throw new Error("Error en la respuesta del servidor.");

    const data = await response.json();
    proceso.textContent = "✅ Pipeline completado";

    // --- Mostrar análisis del backend ---
    if (data.etapas && data.etapas.analisis) {
      const analisis = document.createElement("div");
      analisis.classList.add("bloque-analisis");
      analisis.innerHTML = `<h3>🔍 Análisis:</h3><p>${data.etapas.analisis}</p>`;
      respuesta.appendChild(analisis);
    }

    // --- Mostrar código si viene en el resultado o en etapas ---
    const codigoFuente =
      data.resultado ||
      (data.etapas && data.etapas.codigo) ||
      "";

    if (codigoFuente) {
      // Detección automática de bloque de código con ```python
      const codigoLimpio = codigoFuente
        .replace(/```python/g, "")
        .replace(/```/g, "")
        .trim();

      const bloqueCodigo = document.createElement("div");
      bloqueCodigo.classList.add("bloque-codigo");
      bloqueCodigo.innerHTML = `
        <h3>💻 Código generado:</h3>
        <pre><code>${codigoLimpio}</code></pre>
      `;
      respuesta.appendChild(bloqueCodigo);
    }

    // --- Si no hubo nada, mostrar mensaje ---
    if (!data.etapas && !data.resultado) {
      respuesta.innerHTML =
        "<p>🤖 El asistente no devolvió una respuesta válida.</p>";
    }

    console.log("Respuesta completa del backend:", data);
  } catch (error) {
    proceso.textContent = "";
    respuesta.innerHTML = `<p>❌ Error al conectar con el servidor:<br>${error.message}</p>`;
  }
});
