const chatBox = document.getElementById("chat-box");

const input = document.getElementById("message");

const sendBtn = document.getElementById("send");

function addMessage(text, sender){

    const message = document.createElement("div");

    message.className = sender + " message";

    const bubble = document.createElement("div");

    bubble.className = "bubble";

    bubble.textContent = text;

    message.appendChild(bubble);

    chatBox.appendChild(message);

    chatBox.scrollTop = chatBox.scrollHeight;

}

async function sendMessage(){

    const text = input.value.trim();

    if(text==="") return;

    addMessage(text,"user");

    input.value="";

    const loading = document.createElement("div");

    loading.className="bot message";

    loading.innerHTML=`
        <div class="bubble loading">
            AI is typing...
        </div>
    `;

    chatBox.appendChild(loading);

    chatBox.scrollTop = chatBox.scrollHeight;

    try{

        const response = await fetch("/chat",{

            method:"POST",

            headers:{

                "Content-Type":"application/json"

            },

            body:JSON.stringify({

                message:text

            })

        });

        const data = await response.json();

        loading.remove();

        addMessage(data.reply,"bot");

    }

    catch(error){

        loading.remove();

        addMessage("⚠️ Unable to connect.","bot");

    }

}

sendBtn.addEventListener("click",sendMessage);

input.addEventListener("keypress",function(e){

    if(e.key==="Enter"){

        sendMessage();

    }

});