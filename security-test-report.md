<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>DRINKOO – Chat</title>
  <link rel="stylesheet" href="/static/style.css"/>
</head>
<body>
<nav>
  <span class="brand">🥤 DRINKOO Chat</span>
  <span class="nav-links" id="nav-links">
    <a href="/upload-page">Upload Image</a>
    <a href="/status-page">Status</a>
    <a href="#" id="logout-btn" onclick="logout()">Logout</a>
  </span>
</nav>

<div class="container">
  <div class="card">
    <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:.5rem">
      <h2 style="margin:0">Ask DRINKOO Assistant</h2>
      <span id="user-badge" style="color:var(--muted);font-size:.88rem"></span>
    </div>
    <p style="color:var(--muted);font-size:.88rem;margin-bottom:1rem">
      Ask about products, ingredients, promotions, orders, or support topics.
    </p>

    <div id="alert-box" class="alert hidden"></div>

    <div id="chat-box">
      <div class="msg bot">
        <div class="bubble">👋 Hi! I'm your DRINKOO assistant. How can I help you today?<br/>
        <small style="opacity:.7">Try: "Which products are low sugar?" or "Are there any promotions?"</small></div>
      </div>
    </div>

    <div id="typing-indicator" class="typing hidden">DRINKOO Assistant is typing…</div>

    <div class="chat-input-row" style="margin-top:.5rem">
      <input id="user-input" type="text" placeholder="Type your question…" autocomplete="off"
             onkeydown="if(event.key==='Enter')sendMessage()"/>
      <button class="btn btn-primary" id="send-btn" onclick="sendMessage()" data-label="Send">Send</button>
    </div>

    <p style="color:var(--muted);font-size:.78rem;margin-top:.6rem">
      💡 Answers are grounded in DRINKOO product data.
    </p>
  </div>

  <!-- Suggestion chips -->
  <div style="display:flex;flex-wrap:wrap;gap:.5rem;margin-bottom:1rem">
    <button class="btn btn-outline" style="font-size:.82rem;padding:.3rem .8rem"
            onclick="prefill('Which DRINKOO products are low sugar?')">Low sugar products</button>
    <button class="btn btn-outline" style="font-size:.82rem;padding:.3rem .8rem"
            onclick="prefill('What ingredients are used in citrus drinks?')">Citrus ingredients</button>
    <button class="btn btn-outline" style="font-size:.82rem;padding:.3rem .8rem"
            onclick="prefill('Are there active promotions for sparkling beverages?')">Sparkling promos</button>
    <button class="btn btn-outline" style="font-size:.82rem;padding:.3rem .8rem"
            onclick="prefill('What should I do if my order arrives damaged?')">Damaged order help</button>
    <button class="btn btn-outline" style="font-size:.82rem;padding:.3rem .8rem"
            onclick="prefill('Which products are available for bulk orders?')">Bulk ordering</button>
  </div>
</div>

<script src="/static/app.js"></script>
<script>
  let history = [];

  (async () => {
    const ok = await requireAuth();
    if (!ok) return;
    const user = getUser();
    if (user) document.getElementById("user-badge").textContent = "👤 " + user.username;
  })();

  function prefill(text) {
    document.getElementById("user-input").value = text;
    document.getElementById("user-input").focus();
  }

  function appendMsg(role, text) {
    const box = document.getElementById("chat-box");
    const div = document.createElement("div");
    div.className = "msg " + role;
    div.innerHTML = `<div class="bubble">${escapeHtml(text)}</div>`;
    box.appendChild(div);
    box.scrollTop = box.scrollHeight;
  }

  function escapeHtml(str) {
    return str.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")
              .replace(/\n/g,"<br/>");
  }

  async function sendMessage() {
    const input = document.getElementById("user-input");
    const msg = input.value.trim();
    if (!msg) return;
    input.value = "";
    appendMsg("user", msg);

    setLoading("send-btn", true);
    document.getElementById("typing-indicator").classList.remove("hidden");

    try {
      const r = await fetch(API + "/chatbot/message", {
        method: "POST",
        headers: authHeaders(),
        body: JSON.stringify({ message: msg, history }),
      });
      if (r.status === 401) { showAlert("alert-box", "Session expired – redirecting to login"); setTimeout(() => { clearToken(); window.location.href = "/"; }, 1500); return; }
      const data = await r.json();
      const reply = data.reply || "Sorry, I couldn't get a response.";
      appendMsg("bot", reply);
      history.push({ role: "user", content: msg });
      history.push({ role: "assistant", content: reply });
      if (history.length > 16) history = history.slice(-16);
    } catch {
      appendMsg("bot", "⚠️ Network error – please try again.");
    } finally {
      setLoading("send-btn", false);
      document.getElementById("typing-indicator").classList.add("hidden");
    }
  }
</script>
</body>
</html>
