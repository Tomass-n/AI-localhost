const messageInput = document.getElementById("messageInput");
const sendButton = document.getElementById("sendButton");
const responseBox = document.getElementById("response");

async function sendMessage() {
    const content = messageInput.value.trim();

    if (!content) {
        responseBox.textContent = "Escribe un mensaje antes de enviar.";
        messageInput.focus();
        return;
    }

    sendButton.disabled = true;
    responseBox.textContent = "Consultando modelo...";

    try {
        const apiResponse = await fetch("http://localhost:8000/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                role: "user",
                content
            })
        });

        const data = await apiResponse.json();

        if (!apiResponse.ok) {
            throw new Error(data.detail || "No se pudo obtener respuesta del modelo.");
        }

        responseBox.textContent = data.response || "El modelo no devolvio contenido.";
    } catch (error) {
        responseBox.textContent = error.message || "Error inesperado al consultar el modelo.";
    } finally {
        sendButton.disabled = false;
    }
}

sendButton.addEventListener("click", sendMessage);

messageInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        sendMessage();
    }
});