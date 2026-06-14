<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>DRINKOO – Premium Beverages</title>
  <link rel="stylesheet" href="/static/style.css"/>
  <style>
    .lp-nav{background:rgba(21,87,36,.95);color:#fff;padding:.75rem 2rem;display:flex;align-items:center;justify-content:space-between;position:sticky;top:0;z-index:100}
    .lp-nav .brand{font-size:1.4rem;font-weight:800;letter-spacing:1px;color:#fff;text-decoration:none}
    .lp-nav .nav-links{display:flex;align-items:center;gap:1rem}
    .lp-nav .nav-links a{color:rgba(255,255,255,.85);text-decoration:none;font-size:.9rem}
    .lp-hero{background:linear-gradient(135deg,#1e7e34 0%,#28a745 55%,#ff6b00 100%);color:#fff;padding:6rem 2rem;text-align:center}
    .lp-hero h1{font-size:3.2rem;font-weight:900;line-height:1.1;margin-bottom:1rem}
    .lp-hero h1 span{color:#ffcc00}
    .lp-hero p{font-size:1.1rem;opacity:.9;max-width:520px;margin:0 auto 2rem}
    .lp-benefits{display:flex;gap:2.5rem;justify-content:center;margin-top:3.5rem;flex-wrap:wrap}
    .lp-benefits .b{text-align:center}
    .lp-benefits .b .ic{font-size:1.8rem}
    .lp-benefits .b .bt{font-size:.82rem;opacity:.8;margin-top:.3rem}
    /* Login modal */
    .login-modal-overlay{position:fixed;inset:0;background:rgba(9,30,66,.5);z-index:500;display:flex;align-items:center;justify-content:center;padding:1rem}
    .login-modal-overlay.hidden{display:none!important}
    .login-box{background:#fff;border-radius:12px;box-shadow:0 8px 40px rgba(9,30,66,.2);width:100%;max-width:420px;padding:2rem;position:relative}
    .login-tabs{display:flex;gap:.75rem;margin-bottom:1.5rem}
    .login-tabs button{flex:1}
  </style>
</head>
<body>

<!-- ── NAV ── -->
<nav class="lp-nav">
  <span class="brand">🥤 DRINKOO</span>
  <div class="nav-links">
    <a href="#why">Why DRINKOO</a>
    <a href="#login-section" onclick="openLoginModal();return false" class="btn btn-accent" style="padding:.4rem 1.2rem;border-radius:6px;font-weight:700;color:#fff;text-decoration:none;background:var(--accent)">Get Started</a>
  </div>
</nav>

<!-- ── HERO ── -->
<section class="lp-hero">
  <h1>Refreshing Beverages<br/><span>Delivered Fresh</span></h1>
  <p>Premium sodas, juices, sparkling water and more — crafted from natural ingredients and delivered straight to your door.</p>
  <div style="display:flex;gap:1rem;justify-content:center;flex-wrap:wrap">
    <button class="btn btn-white" onclick="openLoginModal()">Sign In</button>
    <button class="btn btn-accent" onclick="showSignupModal()">Create Account</button>
  </div>
  <div class="lp-benefits">
    <div class="b"><div class="ic">🌿</div><div class="bt">Natural Ingredients</div></div>
    <div class="b"><div class="ic">🚚</div><div class="bt">Fast Delivery</div></div>
    <div class="b"><div class="ic">💡</div><div class="bt">AI Support 24/7</div></div>
    <div class="b"><div class="ic">♻️</div><div class="bt">Eco-Friendly</div></div>
    <div class="b"><div class="ic">🥤</div><div class="bt">10+ Products</div></div>
  </div>
</section>

<!-- ── WHY ── -->
<section id="why" style="background:#fff;padding:4rem 2rem;text-align:center">
  <div style="max-width:700px;margin:0 auto">
    <h2 style="font-size:1.9rem;font-weight:800;margin-bottom:.5rem">Why Choose DRINKOO?</h2>
    <p style="color:var(--muted);margin-bottom:2.5rem">We're more than just beverages — we're a complete refreshment experience</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:1.5rem;text-align:left">
      <div class="card" style="margin-bottom:0;border-left:4px solid #1e7e34">
        <div style="font-size:1.4rem;margin-bottom:.5rem">🏆</div>
        <h4 style="margin-bottom:.3rem">Premium Quality</h4>
        <p style="color:var(--muted);font-size:.85rem">ISO-certified manufacturing with strict quality controls at every step.</p>
      </div>
      <div class="card" style="margin-bottom:0;border-left:4px solid var(--accent)">
        <div style="font-size:1.4rem;margin-bottom:.5rem">💰</div>
        <h4 style="margin-bottom:.3rem">Best Prices</h4>
        <p style="color:var(--muted);font-size:.85rem">Competitive pricing with bulk discounts and exclusive member promotions.</p>
      </div>
      <div class="card" style="margin-bottom:0;border-left:4px solid #00875a">
        <div style="font-size:1.4rem;margin-bottom:.5rem">🤖</div>
        <h4 style="margin-bottom:.3rem">Smart Assistant</h4>
        <p style="color:var(--muted);font-size:.85rem">Our AI chatbot knows every product, promo, and shipment update in real time.</p>
      </div>
    </div>
  </div>
</section>

<!-- ── FOOTER ── -->
<footer>
  <strong>DRINKOO</strong> · Premium Beverages · © 2024 All rights reserved<br/>
  <span style="font-size:.78rem;opacity:.6">Powered by AI · Built with FastAPI</span>
</footer>

<!-- ── LOGIN MODAL ── -->
<div class="login-modal-overlay hidden" id="modal-overlay" onclick="handleOverlayClick(event)">
  <div class="login-box" id="modal-box">
    <div class="login-tabs">
      <button class="btn btn-primary" id="tab-login" onclick="showTab('login')">Sign In</button>
      <button class="btn btn-outline" id="tab-signup" onclick="showTab('signup')">Create Account</button>
    </div>

    <div id="alert-box" class="alert hidden"></div>

    <!-- LOGIN FORM -->
    <form id="login-form" onsubmit="handleLogin(event)">
      <h2 style="margin-bottom:.3rem">Welcome back</h2>
      <p style="color:var(--muted);margin-bottom:1.2rem;font-size:.88rem">Sign in to your DRINKOO account</p>
      <div class="form-group">
        <label for="login-username">Username</label>
        <input id="login-username" type="text" placeholder="your username" required autocomplete="username"/>
      </div>
      <div class="form-group">
        <label for="login-password">Password</label>
        <input id="login-password" type="password" placeholder="••••••••" required autocomplete="current-password"/>
      </div>
      <button class="btn btn-primary" id="btn-login" type="submit" data-label="Sign In" style="width:100%;margin-top:.5rem">Sign In</button>
      <p style="text-align:center;margin-top:.8rem;font-size:.82rem;color:var(--muted)">No account? <a href="#" onclick="showTab('signup');return false" style="color:var(--primary)">Sign up free</a></p>
    </form>

    <!-- SIGNUP FORM -->
    <form id="signup-form" onsubmit="handleSignup(event)" style="display:none">
      <h2 style="margin-bottom:.3rem">Join DRINKOO</h2>
      <p style="color:var(--muted);margin-bottom:1.2rem;font-size:.88rem">Create your free account today</p>
      <div class="form-group">
        <label for="signup-username">Username</label>
        <input id="signup-username" type="text" placeholder="alphanumeric only" required autocomplete="username"/>
      </div>
      <div class="form-group">
        <label for="signup-email">Email</label>
        <input id="signup-email" type="email" placeholder="you@example.com" required autocomplete="email"/>
      </div>
      <div class="form-group">
        <label for="signup-password">Password <small style="font-weight:400">(min 8 chars)</small></label>
        <input id="signup-password" type="password" placeholder="at least 8 characters" required autocomplete="new-password"/>
      </div>
      <button class="btn btn-primary" id="btn-signup" type="submit" data-label="Create Account" style="width:100%;margin-top:.5rem">Create Account</button>
      <p style="text-align:center;margin-top:.8rem;font-size:.82rem;color:var(--muted)">Already have an account? <a href="#" onclick="showTab('login');return false" style="color:var(--primary)">Sign in</a></p>
    </form>
  </div>
</div>

<script src="/static/app.js"></script>
<script>
  // Redirect if already logged in
  if (getToken()) {
    fetch(API + "/auth/me", { headers: authHeaders() })
      .then(r => { if (r.ok) window.location.href = "/home"; else clearToken(); })
      .catch(() => clearToken());
  }

  function openLoginModal() {
    showTab("login");
    document.getElementById("modal-overlay").classList.remove("hidden");
    setTimeout(() => document.getElementById("login-username").focus(), 100);
  }

  function showSignupModal() {
    showTab("signup");
    document.getElementById("modal-overlay").classList.remove("hidden");
    setTimeout(() => document.getElementById("signup-username").focus(), 100);
  }

  function closeModal() {
    document.getElementById("modal-overlay").classList.add("hidden");
  }

  function handleOverlayClick(e) {
    if (e.target === document.getElementById("modal-overlay")) closeModal();
  }

  function showTab(tab) {
    document.getElementById("login-form").style.display  = tab === "login"  ? "" : "none";
    document.getElementById("signup-form").style.display = tab === "signup" ? "" : "none";
    document.getElementById("tab-login").className  = "btn " + (tab === "login"  ? "btn-primary" : "btn-outline");
    document.getElementById("tab-signup").className = "btn " + (tab === "signup" ? "btn-primary" : "btn-outline");
    document.getElementById("alert-box").classList.add("hidden");
  }

  document.addEventListener("keydown", e => { if (e.key === "Escape") closeModal(); });

  async function handleLogin(e) {
    e.preventDefault();
    setLoading("btn-login", true);
    const body = {
      username: document.getElementById("login-username").value.trim(),
      password: document.getElementById("login-password").value,
    };
    try {
      const r = await fetch(API + "/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      const data = await r.json();
      if (!r.ok) { showAlert("alert-box", data.detail || "Login failed"); return; }
      setToken(data.access_token);
      setUser({ username: data.username, role: data.role });
      window.location.href = "/home";
    } catch { showAlert("alert-box", "Network error – please try again"); }
    finally { setLoading("btn-login", false); }
  }

  async function handleSignup(e) {
    e.preventDefault();
    setLoading("btn-signup", true);
    const body = {
      username: document.getElementById("signup-username").value.trim(),
      email:    document.getElementById("signup-email").value.trim(),
      password: document.getElementById("signup-password").value,
    };
    try {
      const r = await fetch(API + "/auth/signup", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      const data = await r.json();
      if (!r.ok) { showAlert("alert-box", data.detail || "Signup failed"); return; }
      setToken(data.access_token);
      setUser({ username: data.username, role: data.role });
      window.location.href = "/home";
    } catch { showAlert("alert-box", "Network error – please try again"); }
    finally { setLoading("btn-signup", false); }
  }

  // ── Drinie Chat Widget (no login needed) ──────────────────────────────
  let chatOpen = false;
  let chatHistory = [];

  function toggleChat() {
    chatOpen = !chatOpen;
    document.getElementById("chat-widget").classList.toggle("open", chatOpen);
    if (chatOpen) setTimeout(() => document.getElementById("chat-input").focus(), 300);
  }

  function sendChip(el) {
    document.getElementById("chat-input").value = el.textContent;
    document.getElementById("chat-chips").style.display = "none";
    sendMessage();
  }

  const SUGGESTIONS = {
    product:  ["Prices for all products?","Low sugar options?","Natural products?","Bulk discounts?"],
    promo:    ["How to use a promo code?","Which products have discounts?","Bulk order discounts?"],
    delivery: ["Same-day delivery areas?","Delivery in South India?","How long does delivery take?"],
    natural:  ["Which drinks are 100% natural?","Any allergen-free options?","Sugar-free drinks?"],
    default:  ["What products do you serve?","Which areas do you deliver?","Natural products?","Current promotions?"],
  };

  function getChips(msg) {
    const l = msg.toLowerCase();
    if (/natural|organic|ingredient|allergen/.test(l)) return SUGGESTIONS.natural;
    if (/product|drink|cola|juice|soda|sparkling|serve|menu/.test(l)) return SUGGESTIONS.product;
    if (/promo|discount|code|deal|off/.test(l)) return SUGGESTIONS.promo;
    if (/deliver|city|state|area|mumbai|delhi/.test(l)) return SUGGESTIONS.delivery;
    return SUGGESTIONS.default;
  }

  async function sendMessage() {
    const inp = document.getElementById("chat-input");
    const msg = inp.value.trim();
    if (!msg) return;
    inp.value = "";
    document.getElementById("chat-send-btn").disabled = true;
    appendMsg("user", msg);
    const typing = appendTyping();
    chatHistory.push({ role: "user", content: msg });
    try {
      const r = await fetch("/chatbot/public", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: msg, history: chatHistory.slice(-6) })
      });
      const data = await r.json();
      typing.remove();
      const reply = data.reply || "I couldn't get a response.";
      chatHistory.push({ role: "assistant", content: reply });
      appendMsg("bot", reply);
      const chips = document.getElementById("chat-chips");
      chips.innerHTML = getChips(msg).map(s => `<button class="chip" onclick="sendChip(this)">${s}</button>`).join("");
      chips.style.display = "flex";
    } catch (e) {
      typing.remove();
      appendMsg("bot", "⚠️ Could not reach Drinie. Please try again.");
    } finally {
      document.getElementById("chat-send-btn").disabled = false;
      document.getElementById("chat-input").focus();
    }
  }

  function appendMsg(role, text) {
    const box = document.getElementById("chat-messages");
    const row = document.createElement("div");
    row.className = "msg-row " + (role === "user" ? "user" : "bot");
    const safe = (s) => { const d = document.createElement("div"); d.textContent = s; return d.innerHTML; };
    row.innerHTML = role === "user"
      ? `<div class="avatar user-av">You</div><div class="msg-bubble">${safe(text)}</div>`
      : `<div class="avatar">🦤</div><div class="msg-bubble">${safe(text).replace(/\*\*(.*?)\*\*/g,"<strong>$1</strong>").replace(/\n/g,"<br/>")}</div>`;
    box.appendChild(row);
    box.scrollTop = box.scrollHeight;
  }

  function appendTyping() {
    const box = document.getElementById("chat-messages");
    const row = document.createElement("div");
    row.className = "msg-row bot";
    row.innerHTML = `<div class="avatar">🦤</div><div class="msg-bubble" style="padding:.3rem .6rem"><div class="typing-dots"><span></span><span></span><span></span></div></div>`;
    box.appendChild(row);
    box.scrollTop = box.scrollHeight;
    return row;
  }
</script>

<!-- ── DRINIE CHAT FAB ── -->
<button class="chat-fab" onclick="toggleChat()" title="Ask Drinie">🦤<span class="badge-dot"></span></button>

<div class="chat-widget" id="chat-widget">
  <div class="chat-header">
    <div>
      <div class="chat-title">🦤 Drinie</div>
      <div class="chat-sub">Online · DRINKOO AI Assistant</div>
    </div>
    <button class="chat-close" onclick="toggleChat()">✕</button>
  </div>
  <div class="chat-messages" id="chat-messages">
    <div class="msg-row bot">
      <div class="avatar">🦤</div>
      <div class="msg-bubble">Hey! 👋 I'm <strong>Drinie</strong>, DRINKOO's AI assistant.<br/>Ask me about our drinks, promotions, delivery areas, or anything else!</div>
    </div>
  </div>
  <div class="chat-suggestions" id="chat-chips">
    <button class="chip" onclick="sendChip(this)">What products do you serve?</button>
    <button class="chip" onclick="sendChip(this)">Which areas do you deliver?</button>
    <button class="chip" onclick="sendChip(this)">Natural products?</button>
    <button class="chip" onclick="sendChip(this)">Current promotions?</button>
  </div>
  <div class="chat-input-area">
    <input id="chat-input" type="text" placeholder="Ask Drinie anything…" onkeydown="if(event.key==='Enter')sendMessage()"/>
    <button class="chat-send" id="chat-send-btn" onclick="sendMessage()">➤</button>
  </div>
</div>

</body>
</html>
