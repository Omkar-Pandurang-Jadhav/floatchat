import { useState } from "react";
import Message from "./Message";

function ChatBox() {
  const [messages, setMessages] = useState([
    { sender: "bot", text: "Hello! Ask me about ARGO float data." }
  ]);
  const [input, setInput] = useState("");

const sendMessage = async () => {
  if (!input.trim()) return;

  const userText = input;

  setMessages(prev => [
    ...prev,
    { sender: "user", text: userText }
  ]);

  setInput("");

  try {
    const response = await fetch(
      `${import.meta.env.VITE_API_BASE_URL}/chat/?message=${encodeURIComponent(userText)}`,
      { method: "POST" }
    );

    const data = await response.json();

    setMessages(prev => [
      ...prev,
      { sender: "bot", text: data.reply }
    ]);
  } catch {
    setMessages(prev => [
      ...prev,
      { sender: "bot", text: "Error contacting server." }
    ]);
  }
};


  return (
    <div style={{ width: "400px", margin: "20px auto" }}>
      <div
        style={{
          border: "1px solid #ccc",
          padding: "10px",
          height: "300px",
          overflowY: "auto"
        }}
      >
        {messages.map((msg, idx) => (
          <Message
            key={idx}
            sender={msg.sender}
            text={msg.text}
          />
        ))}
      </div>

      <div style={{ display: "flex", marginTop: "10px" }}>
        <input
          style={{ flex: 1, padding: "8px" }}
          value={input}
          onChange={e => setInput(e.target.value)}
          placeholder="Ask something..."
        />
        <button onClick={sendMessage} style={{ marginLeft: "5px" }}>
          Send
        </button>
      </div>
    </div>
  );
}

export default ChatBox;
