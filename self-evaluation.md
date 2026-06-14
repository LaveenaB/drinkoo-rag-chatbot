<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>DRINKOO – Your Beverage Hub</title>
  <link rel="stylesheet" href="/static/style.css"/>
  <style>
    /* ── landing sections ── */
    .features{background:#fff;padding:3rem 2rem}
    .features-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1.5rem;max-width:1100px;margin:0 auto}
    .feature-item{text-align:center;padding:1.5rem 1rem}
    .feature-item .fi{font-size:2.2rem;margin-bottom:.7rem}
    .feature-item h3{font-size:1rem;font-weight:700;margin-bottom:.3rem}
    .feature-item p{color:var(--muted);font-size:.85rem;line-height:1.5}
    .section-wrapper{background:var(--bg);padding:1rem 0}
    .load-placeholder{text-align:center;color:var(--muted);padding:3rem;font-size:.95rem}
    .section-header{display:flex;align-items:flex-end;justify-content:space-between;margin-bottom:1.5rem}
    .view-all{font-size:.85rem;color:var(--primary);text-decoration:none;font-weight:600}
    .empty-state{text-align:center;padding:3rem;color:var(--muted);font-size:.9rem}
    .promo-section{background:linear-gradient(180deg,#fff7f2 0%,#fff 100%);padding:3rem 2rem}
    /* delivery zone cards */
    .delivery-section{background:linear-gradient(180deg,#f0fff4 0%,#fff 100%);padding:3rem 2rem}
    .regions-tabs{display:flex;gap:.5rem;flex-wrap:wrap;margin-bottom:1.5rem}
    .region-tab{padding:.35rem .9rem;border-radius:20px;border:1.5px solid var(--border);background:#fff;cursor:pointer;font-size:.82rem;font-weight:600;color:var(--muted);transition:all .15s}
    .region-tab.active{background:var(--primary);color:#fff;border-color:var(--primary)}
    .zones-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:1rem}
    .zone-card{background:#fff;border-radius:10px;border:1px solid var(--border);padding:1.1rem;box-shadow:var(--shadow-sm)}
    .zone-card .state{font-weight:700;font-size:.95rem;margin-bottom:.3rem;display:flex;align-items:center;gap:.4rem}
    .zone-card .cities-list{color:var(--muted);font-size:.8rem;line-height:1.6;margin-bottom:.6rem}
    .zone-card .delivery-meta{display:flex;gap:.5rem;flex-wrap:wrap}
    .badge-sameday{background:#e6fff2;color:#1e7e34;border-radius:20px;padding:.15rem .5rem;font-size:.72rem;font-weight:700}
    .badge-days{background:#e3f2fd;color:#1565c0;border-radius:20px;padding:.15rem .5rem;font-size:.72rem;font-weight:700}
  </style>
</head>
<body>

<!-- ── NAVBAR ── -->
<nav class="navbar">
  <a href="/home" class="brand">🥤 DRINKOO</a>
  <div class="nav-links">
    <a href="#products">Products</a>
    <a href="#promotions">Promotions</a>
    <a href="#delivery">Delivery</a>
    <a href="/upload-page">Upload</a>
    <a href="/status-page">Status</a>
    <span class="user-pill" id="user-pill">👤 …</span>
    <a href="#" class="btn-nav" onclick="logout(); return false">Logout</a>
  </div>
</nav>

<!-- ── HERO ── -->
<section class="hero">
  <div class="hero-content">
    <h1>Refresh Your Day<br/>with <span>DRINKOO</span></h1>
    <p>Premium beverages crafted with the finest ingredients — sodas, juices, sparkling water and more, delivered fresh to your doorstep.</p>
    <div class="hero-btns">
      <a href="#products" class="btn btn-white">Browse Products</a>
      <button class="btn btn-accent" onclick="openChat()">💬 Ask Our AI</button>
    </div>
    <div class="hero-stats">
      <div class="stat"><div class="num">10+</div><div class="lbl">Products</div></div>
      <div class="stat"><div class="num">100+</div><div class="lbl">Cities</div></div>
      <div class="stat"><div class="num">50k+</div><div class="lbl">Happy Customers</div></div>
      <div class="stat"><div class="num">4.8★</div><div class="lbl">Rating</div></div>
    </div>
  </div>
</section>

<!-- ── FEATURES ── -->
<div class="features">
  <div class="features-grid">
    <div class="feature-item">
      <div class="fi">🌿</div>
      <h3>Natural Ingredients</h3>
      <p>All our drinks are made with real fruit extracts and natural flavours, zero artificial colours.</p>
    </div>
    <div class="feature-item">
      <div class="fi">🚚</div>
      <h3>Fast Delivery</h3>
      <p>Same-day delivery available in 100+ cities across India. Bulk orders welcome!</p>
    </div>
    <div class="feature-item">
      <div class="fi">💡</div>
      <h3>AI-Powered Support</h3>
      <p>Chat with our smart assistant 24/7 to find products, track shipments, and get promotions.</p>
    </div>
    <div class="feature-item">
      <div class="fi">♻️</div>
      <h3>Eco-Friendly</h3>
      <p>Packaging made from 80% recycled materials. We care about the planet as much as your thirst.</p>
    </div>
  </div>
</div>

<!-- ── PRODUCTS ── -->
<div class="section-wrapper" id="products">
  <div class="section container">
    <div class="section-header">
      <div>
        <div class="section-title">Our Products</div>
        <div class="section-sub">Hand-crafted beverages for every occasion</div>
      </div>
    </div>
    <div id="products-container">
      <div class="load-placeholder">⏳ Loading products…</div>
    </div>
  </div>
</div>

<!-- ── PROMOTIONS ── -->
<div class="promo-section" id="promotions">
  <div class="section container" style="padding:0">
    <div class="section-header">
      <div>
        <div class="section-title">🎉 Current Promotions</div>
        <div class="section-sub">Use these codes at checkout for exclusive discounts</div>
      </div>
    </div>
    <div id="promos-container">
      <div class="load-placeholder">⏳ Loading promotions…</div>
    </div>
  </div>
</div>

<!-- ── DELIVERY ZONES ── -->
<div class="delivery-section" id="delivery">
  <div class="section container" style="padding:0">
    <div class="section-header">
      <div>
        <div class="section-title">🚚 Where We Deliver</div>
        <div class="section-sub">DRINKOO delivers across 20 states in India — same-day in major metros</div>
      </div>
    </div>
    <div class="regions-tabs" id="region-tabs">
      <button class="region-tab active" onclick="filterRegion('all',this)">All Regions</button>
    </div>
    <div id="zones-container">
      <div class="load-placeholder">⏳ Loading delivery zones…</div>
    </div>
  </div>
</div>

<!-- ── FOOTER ── -->
<footer>
  <strong>DRINKOO</strong> · Premium Beverages · © 2024 All rights reserved<br/>
  <span style="font-size:.78rem;opacity:.6">Powered by Drinie AI · Built with FastAPI</span>
</footer>

<!-- ── FLOATING CHAT BUTTON ── -->
<button class="chat-fab" onclick="toggleChat()" title="Chat with DRINKOO AI" id="chat-fab">
  💬
  <span class="badge-dot"></span>
</button>

<!-- ── CHAT WIDGET ── -->
<div class="chat-widget" id="chat-widget">
  <div class="chat-header">
    <div>
      <div class="chat-title">🥤 Drinie</div>
      <div class="chat-sub" id="chat-status-lbl">Online · DRINKOO AI Assistant</div>
    </div>
    <button class="chat-close" onclick="toggleChat()">✕</button>
  </div>

  <div class="chat-messages" id="chat-messages">
    <div class="msg-row bot">
      <div class="avatar">🥤</div>
      <div class="msg-bubble">
        Hey there! 👋 I'm <strong>Drinie</strong>, your DRINKOO assistant!<br/><br/>I can help you with products, promotions, delivery areas, ingredients, orders, and more. What can I get you? 😊
      </div>
    </div>
  </div>

  <div class="chat-suggestions" id="chat-chips">
    <button class="chip" onclick="sendChip(this)">What products do you serve?</button>
    <button class="chip" onclick="sendChip(this)">Which areas do you deliver?</button>
    <button class="chip" onclick="sendChip(this)">Natural products?</button>
    <button class="chip" onclick="sendChip(this)">Current promotions?</button>
    <button class="chip" onclick="sendChip(this)">Low sugar options?</button>
  </div>

  <div class="chat-input-area">
    <input id="chat-input" type="text" placeholder="Ask anything about DRINKOO…" onkeydown="if(event.key==='Enter')sendMessage()"/>
    <button class="chat-send" id="chat-send-btn" onclick="sendMessage()">➤</button>
  </div>
</div>

<script src="/static/app.js"></script>
<script>
(async () => {
  const ok = await requireAuth();
  if (!ok) return;
  const user = getUser();
  if (user) document.getElementById("user-pill").textContent = "👤 " + (user.username || user.name || "User");
  loadProducts();
  loadPromos();
  loadDelivery();
})();

// ── Products ──────────────────────────────────────────────────────────────
async function loadProducts() {
  const box = document.getElementById("products-container");
  try {
    const r = await fetch("/api/products");
    const data = await r.json();
    if (!data.length) { box.innerHTML = '<div class="empty-state">No products found.</div>'; return; }
    box.innerHTML = '<div class="products-grid">' + data.map(p => productCard(p)).join("") + '</div>';
  } catch {
    box.innerHTML = '<div class="empty-state">Could not load products. Please refresh.</div>';
  }
}

function catClass(cat) {
  const m = { soda:"cat-soda", juice:"cat-juice", sparkling:"cat-sparkling", water:"cat-sparkling" };
  return m[(cat||"").toLowerCase()] || "cat-soda";
}

function productCard(p) {
  const tags = [];
  if (p.sugar_g_per_100ml !== undefined && p.sugar_g_per_100ml < 5) tags.push('<span class="tag low-sugar">Low Sugar</span>');
  if (p.is_bulk_available) tags.push('<span class="tag bulk">Bulk Available</span>');
  return `
    <div class="product-card" onclick="askAbout('${escHtml(p.product_name)}')">
      <span class="cat-badge ${catClass(p.category)}">${escHtml(p.category||'')}</span>
      <h3>${escHtml(p.product_name||'')}</h3>
      <div class="flavor">${escHtml(p.flavor||'')} · ${p.size_ml||''}ml</div>
      ${p.description ? `<div style="color:var(--muted);font-size:.8rem;margin-bottom:.5rem">${escHtml(p.description)}</div>` : ''}
      <div class="price">₹${p.price_inr||''} <small>/ bottle</small></div>
      <div class="meta">${tags.join('')}</div>
    </div>`;
}

// ── Promotions ────────────────────────────────────────────────────────────
async function loadPromos() {
  const box = document.getElementById("promos-container");
  try {
    const r = await fetch("/api/promotions");
    const data = await r.json();
    if (!data.length) { box.innerHTML = '<div class="empty-state">No active promotions right now. Check back soon!</div>'; return; }
    box.innerHTML = '<div class="promos-row">' + data.map(pr => promoCard(pr)).join("") + '</div>';
  } catch {
    box.innerHTML = '<div class="empty-state">Could not load promotions.</div>';
  }
}

function promoCard(pr) {
  return `
    <div class="promo-card">
      <div class="code">${escHtml(pr.promo_code||'')}</div>
      <div class="disc">${pr.discount_pct||0}% OFF</div>
      <h4>${escHtml(pr.title||'')}</h4>
      <p style="margin:.3rem 0 .5rem;font-size:.85rem">${escHtml(pr.description||'')}</p>
      ${pr.min_qty ? `<small>Min quantity: ${pr.min_qty} bottles</small><br/>` : ''}
      <small>Valid until: ${pr.valid_until||'TBC'}</small>
    </div>`;
}

// ── Chat Widget ───────────────────────────────────────────────────────────
let chatOpen = false;
let chatHistory = [];

function toggleChat() {
  chatOpen = !chatOpen;
  const w = document.getElementById("chat-widget");
  w.classList.toggle("open", chatOpen);
  if (chatOpen) {
    setTimeout(() => document.getElementById("chat-input").focus(), 300);
  }
}

function openChat() {
  chatOpen = false;
  toggleChat();
}

function sendChip(el) {
  document.getElementById("chat-input").value = el.textContent;
  // hide chips after use
  document.getElementById("chat-chips").style.display = "none";
  sendMessage();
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
    const headers = { "Content-Type": "application/json" };
    const token = getToken();
    if (token) headers["Authorization"] = "Bearer " + token;
    const r = await fetch("/chatbot/public", {
      method: "POST",
      headers,
      body: JSON.stringify({ message: msg, history: chatHistory.slice(-6) })
    });
    if (!r.ok) {
      const err = await r.json().catch(() => ({}));
      throw new Error(err.detail || "Server error");
    }
    const data = await r.json();
    typing.remove();
    const reply = data.reply || data.response || data.message || "I couldn't get a response.";
    chatHistory.push({ role: "assistant", content: reply });
    appendMsg("bot", reply);
    updateStatusLabel(data.retrieved_context);
    showPostReplySuggestions(msg);
  } catch (e) {
    typing.remove();
    appendMsg("bot", "⚠️ " + e.message + ". Please try again.");
  } finally {
    document.getElementById("chat-send-btn").disabled = false;
    document.getElementById("chat-input").focus();
  }
}

function appendMsg(role, text) {
  const box = document.getElementById("chat-messages");
  const row = document.createElement("div");
  row.className = "msg-row " + (role === "user" ? "user" : "bot");
  row.innerHTML = role === "user"
    ? `<div class="avatar user-av">You</div><div class="msg-bubble">${escHtml(text)}</div>`
    : `<div class="avatar">🥤</div><div class="msg-bubble">${formatBotMsg(text)}</div>`;
  box.appendChild(row);
  box.scrollTop = box.scrollHeight;
  return row;
}

function appendTyping() {
  const box = document.getElementById("chat-messages");
  const row = document.createElement("div");
  row.className = "msg-row bot";
  row.innerHTML = `<div class="avatar">🥤</div><div class="msg-bubble" style="padding:.3rem .6rem"><div class="typing-dots"><span></span><span></span><span></span></div></div>`;
  box.appendChild(row);
  box.scrollTop = box.scrollHeight;
  return row;
}

function updateStatusLabel(ctx) {
  if (!ctx) return;
  const lbl = document.getElementById("chat-status-lbl");
  lbl.textContent = "✓ Drinie found your answer";
  setTimeout(() => { lbl.textContent = "Online · DRINKOO AI Assistant"; }, 4000);
}

// Show context-aware follow-up suggestions after each reply
const SUGGESTION_MAP = [
  { keywords: ['product','drink','offer','cola','juice','soda','sparkling','serve','menu','catalogue'], chips: ['Prices for all products?','Low sugar options?','Natural products?','Bulk order discounts?','Any promotions?'] },
  { keywords: ['promo','discount','code','off','deal','save'], chips: ['How do I use a promo code?','Which products have discounts?','Bulk order discounts?','What products do you serve?'] },
  { keywords: ['deliver','city','state','area','where','mumbai','delhi','bangalore','hyderabad','pune','chennai','kolkata'], chips: ['Same-day delivery areas?','How many days for delivery?','Do you deliver in Bengaluru?','Delivery in North India?'] },
  { keywords: ['natural','organic','ingredient','allergen','made of','contain','artificial'], chips: ['Which drinks are 100% natural?','Any allergen-free options?','Sugar-free drinks?','Products with no artificial colours?'] },
  { keywords: ['bulk','wholesale','quantity','large order'], chips: ['Minimum bulk order quantity?','Bulk delivery options?','Bulk pricing?','Contact for wholesale?'] },
  { keywords: ['price','cost','rate','how much','inr','rupee'], chips: ['Cheapest product?','Premium options?','Bulk discounts?','Any promotions?'] },
  { keywords: ['sugar','calorie','diet','healthy','fitness'], chips: ['Lowest sugar drink?','Zero calorie options?','Natural products?','Sparkling water details?'] },
];

function showPostReplySuggestions(lastMsg) {
  const chips = document.getElementById("chat-chips");
  const lower = lastMsg.toLowerCase();
  let suggestions = ['What products do you serve?','Which areas do you deliver?','Natural products?','Current promotions?'];
  for (const entry of SUGGESTION_MAP) {
    if (entry.keywords.some(k => lower.includes(k))) {
      suggestions = entry.chips;
      break;
    }
  }
  chips.innerHTML = suggestions.map(s => `<button class="chip" onclick="sendChip(this)">${s}</button>`).join('');
  chips.style.display = 'flex';
}

function askAbout(product) {
  document.getElementById("chat-input").value = "Tell me about " + product;
  document.getElementById("chat-chips").style.display = "none";
  if (!chatOpen) toggleChat();
  setTimeout(sendMessage, 300);
}

function formatBotMsg(text) {
  return escHtml(text)
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.*?)\*/g, '<em>$1</em>')
    .replace(/\n/g, '<br/>');
}

function escHtml(s) {
  const d = document.createElement("div");
  d.textContent = String(s||"");
  return d.innerHTML;
}

// ── Delivery Zones ────────────────────────────────────────────────────────
let allZones = [];

async function loadDelivery() {
  const box = document.getElementById("zones-container");
  try {
    const r = await fetch("/api/delivery");
    allZones = await r.json();
    if (!allZones.length) { box.innerHTML = '<div class="empty-state">No delivery info found.</div>'; return; }
    buildRegionTabs();
    renderZones(allZones);
  } catch {
    box.innerHTML = '<div class="empty-state">Could not load delivery info.</div>';
  }
}

function buildRegionTabs() {
  const tabs = document.getElementById("region-tabs");
  const regions = [...new Set(allZones.map(z => z.region))].sort();
  regions.forEach(r => {
    const btn = document.createElement("button");
    btn.className = "region-tab";
    btn.textContent = r;
    btn.onclick = function() { filterRegion(r, this); };
    tabs.appendChild(btn);
  });
}

function filterRegion(region, btn) {
  document.querySelectorAll(".region-tab").forEach(b => b.classList.remove("active"));
  btn.classList.add("active");
  const filtered = region === 'all' ? allZones : allZones.filter(z => z.region === region);
  renderZones(filtered);
}

function renderZones(zones) {
  const box = document.getElementById("zones-container");
  box.innerHTML = '<div class="zones-grid">' + zones.map(z => zoneCard(z)).join('') + '</div>';
}

function zoneCard(z) {
  const badge = z.same_day
    ? '<span class="badge-sameday">⚡ Same-day</span>'
    : `<span class="badge-days">🕐 ${z.delivery_days} days</span>`;
  return `
    <div class="zone-card">
      <div class="state">📍 ${escHtml(z.state_name)}</div>
      <div class="cities-list">${escHtml(z.cities)}</div>
      <div class="delivery-meta">${badge}</div>
    </div>`;
}
</script>
</body>
</html>
