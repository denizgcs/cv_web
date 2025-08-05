document.getElementById("chatbot-button").addEventListener("click", () => {
    document.getElementById("chatbot-window").classList.toggle("hidden");
});
document.getElementById("close-chat").addEventListener("click", () => {
    document.getElementById("chatbot-window").classList.add("hidden");
});
document.getElementById("send-btn").addEventListener("click", sendMessage);
document.getElementById("user-input").addEventListener("keypress", function(e) {
    if (e.key === "Enter") sendMessage();
});
let chatHistory = [];
function sendMessage() {
    const input = document.getElementById("user-input");
    const message = input.value.trim();
    if (!message) return;
    addMessage("user", message);
    chatHistory.push({role: "user", text: message});
    input.value = "";
    fetch("/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message})
    })
    .then(res => res.json())
    .then(data => {
        addMessage("bot", data.reply);
        chatHistory.push({role: "bot", text: data.reply});
    })
    .catch(err => {
        addMessage("bot", "Hata oluştu.");
    });
}
function addMessage(role, text) {
    const msgDiv = document.createElement("div");
    msgDiv.className = `message ${role}`;
    msgDiv.textContent = text;
    document.getElementById("chat-messages").appendChild(msgDiv);
    msgDiv.scrollIntoView();
}
