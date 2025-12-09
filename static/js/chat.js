// static/js/chat.js

let conversationHistory = []; // {sender: 'user'|'bot', text: '...'}

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("chat-form");
  const input = document.getElementById("user-input");
  const chatContainer = document.getElementById("chat-container");
  const thinking = document.getElementById("thinking");

  function addMessage(sender, text) {
    const wrapper = document.createElement("div");
    wrapper.classList.add("mb-2");

    const bubble = document.createElement("div");
    bubble.classList.add("p-2", "rounded-3");

    if (sender === "user") {
      wrapper.classList.add("text-end");
      bubble.classList.add("bg-primary", "text-white", "d-inline-block");
    } else {
      wrapper.classList.add("text-start");
      bubble.classList.add("bg-light", "border", "d-inline-block");
    }

    bubble.textContent = text;
    wrapper.appendChild(bubble);
    chatContainer.appendChild(wrapper);

    // Scroll al final
    chatContainer.scrollTop = chatContainer.scrollHeight;
  }

  async function sendMessage(message) {
    conversationHistory.push({ sender: "user", text: message });
    addMessage("user", message);

    thinking.classList.remove("d-none");

    try {
      const response = await fetch("/api/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message,
          history: conversationHistory,
        }),
      });

      const data = await response.json();

      if (!data.success) {
        addMessage("bot", data.error || "Error en el servidor.");
        return;
      }

      const botMessage = data.response;
      conversationHistory.push({ sender: "bot", text: botMessage });
      addMessage("bot", botMessage);
    } catch (err) {
      console.error(err);
      addMessage(
        "bot",
        "Ocurrió un error al comunicar con el servidor. Intenta de nuevo."
      );
    } finally {
      thinking.classList.add("d-none");
    }
  }

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const message = input.value.trim();
    if (!message) return;
    input.value = "";
    sendMessage(message);
  });
});
