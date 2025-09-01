
document.getElementById('send-btn').onclick = function() {
    const userInput = document.getElementById('user-input').value;
    if (userInput) {
        appendMessage('Tu', userInput, 'user-message');
        document.getElementById('user-input').value = '';

        fetch('/ask', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
            },
            body: `message=${encodeURIComponent(userInput)}`
        })
        .then(response => response.json())
        .then(data => {
            appendMessage('Doci', data.response, 'chatbot-message');
        });
    }
};

function appendMessage(sender, message, messageClass) {
    const chatWindow = document.getElementById('chat-window');
    chatWindow.innerHTML += `
        <p class="message ${messageClass}">
            <strong>${sender}:</strong> ${message}
        </p>
        <div class="clear"></div>
    `;
    chatWindow.scrollTop = chatWindow.scrollHeight;
}

document.getElementById('user-input').addEventListener('keypress', function(event) {
    if (event.key === 'Enter') {
        document.getElementById('send-btn').click();
    }
});
