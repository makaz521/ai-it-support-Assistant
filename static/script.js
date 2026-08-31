const questionInput = document.getElementById("question");
const askButton = document.getElementById("askButton");


function addMessage(message, sender) {

    const messageWrapper = document.createElement("div");

    messageWrapper.className =
        sender === "user"
            ? "message-wrapper user-wrapper"
            : "message-wrapper assistant-wrapper";


    const messageBubble = document.createElement("div");

    messageBubble.className =
        sender === "user"
            ? "message user-message"
            : "message assistant-message";


    messageBubble.textContent = message;

    messageWrapper.appendChild(messageBubble);

    const chatMessages =
        document.getElementById("chat-messages");

    chatMessages.appendChild(messageWrapper);

    chatMessages.scrollTop =
        chatMessages.scrollHeight;
}


function addThinkingMessage() {

    const chatMessages =
        document.getElementById("chat-messages");


    const wrapper =
        document.createElement("div");

    wrapper.id = "thinking-message";

    wrapper.className =
        "message-wrapper assistant-wrapper";


    const bubble =
        document.createElement("div");

    bubble.className =
        "message assistant-message";


    bubble.textContent =
        "AI is thinking...";


    wrapper.appendChild(bubble);

    chatMessages.appendChild(wrapper);

    chatMessages.scrollTop =
        chatMessages.scrollHeight;
}


function removeThinkingMessage() {

    const thinking =
        document.getElementById("thinking-message");


    if (thinking) {
        thinking.remove();
    }
}


async function askAssistant() {

    const question =
        questionInput.value.trim();


    if (!question) {
        return;
    }


    addMessage(question, "user");

    questionInput.value = "";

    askButton.disabled = true;

    addThinkingMessage();


    try {

        const response =
            await fetch("/ask", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    question: question
                })

            });


        const data =
            await response.json();


        removeThinkingMessage();


        if (!response.ok) {

            addMessage(
                "Sorry, I could not process your request.",
                "assistant"
            );

            return;
        }


        addMessage(
            data.answer,
            "assistant"
        );


    } catch (error) {

        console.error(error);

        removeThinkingMessage();

        addMessage(
            "Unable to connect to the IT support service. Please try again.",
            "assistant"
        );

    } finally {

        askButton.disabled = false;

        questionInput.focus();

    }
}


askButton.addEventListener(
    "click",
    askAssistant
);


questionInput.addEventListener(
    "keydown",
    function(event) {

        if (
            event.key === "Enter" &&
            !event.shiftKey
        ) {

            event.preventDefault();

            askAssistant();

        }

    }
);