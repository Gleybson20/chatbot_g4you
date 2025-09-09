// Função para enviar a mensagem do usuário
function sendMessage() {
    const user_input = document.getElementById('user_input').value;

    if (user_input.trim() === "") {
        return; // Não envia se o campo de entrada estiver vazio
    }

    // Exibe a mensagem do usuário no chat
    const chat = document.getElementById('chat');
    chat.innerHTML += `<div class="message user-message"><strong>Você:</strong> ${user_input}</div>`;

    // Limpa o campo de entrada
    document.getElementById('user_input').value = '';

    // Adiciona uma mensagem de carregamento enquanto aguarda a resposta do chatbot
    chat.innerHTML += `<div class="message loading-message">Carregando...</div>`;
    chat.scrollTop = chat.scrollHeight; // Rola para a última mensagem

    // Envia a pergunta para o servidor
    fetch('/ask', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: 'question=' + encodeURIComponent(user_input)
    })
    .then(response => response.json())
    .then(data => {
        // Remove a mensagem de carregamento
        const loadingMessage = document.querySelector('.loading-message');
        if (loadingMessage) {
            loadingMessage.remove();
        }

        // Exibe a resposta do chatbot
        chat.innerHTML += `<div class="message chatbot-message"><strong>Chatbot:</strong> ${data.response}</div>`;
        chat.scrollTop = chat.scrollHeight; // Rola para a última mensagem
    })
    .catch(error => {
        // Remove a mensagem de carregamento e exibe um erro
        const loadingMessage = document.querySelector('.loading-message');
        if (loadingMessage) {
            loadingMessage.remove();
        }
        chat.innerHTML += `<div class="message chatbot-message"><strong>Chatbot:</strong> Desculpe, houve um erro ao processar sua pergunta.</div>`;
    });
}

// Adiciona o evento para enviar a mensagem ao pressionar Enter
document.getElementById('user_input').addEventListener('keydown', function(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
});
