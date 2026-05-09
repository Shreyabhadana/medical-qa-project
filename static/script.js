async function sendMessage() {

    const input = document.getElementById("user-input");
    const chatBox = document.getElementById("chat-box");

    const message = input.value;

    if(message.trim() === ""){
        return;
    }

    // User Message
    chatBox.innerHTML += `
        <div class="user">
            ${message}
        </div>
    `;

    input.value = "";

    try{

        const response = await fetch("/ask", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });

        const data = await response.json();

        // Bot Reply
        chatBox.innerHTML += `
            <div class="bot">
                ${data.answer.replace(/\n/g, "<br>")}
            </div>
        `;

        chatBox.scrollTop = chatBox.scrollHeight;

    }
    catch(error){

        chatBox.innerHTML += `
            <div class="bot">
                Error connecting to backend
            </div>
        `;
    }
}
