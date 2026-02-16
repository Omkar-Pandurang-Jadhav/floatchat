function Message({ sender, text }) {
  const isUser = sender === "user";

  return (
    <div
      style={{
        textAlign: isUser ? "right" : "left",
        margin: "8px 0"
      }}
    >
      <span
        style={{
          display: "inline-block",
          padding: "10px",
          borderRadius: "8px",
          backgroundColor: isUser ? "#DCF8C6" : "#F1F0F0",
          maxWidth: "70%"
        }}
      >
        {text}
      </span>
    </div>
  );
}

export default Message;
