<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>DRINKOO – System Status</title>
  <link rel="stylesheet" href="/static/style.css"/>
</head>
<body>
<nav>
  <span class="brand">🥤 DRINKOO Status</span>
  <span class="nav-links">
    <a href="/">Login</a>
    <a href="/chat-page">Chat</a>
    <a href="/upload-page">Upload</a>
  </span>
</nav>

<div class="container" style="max-width:700px">
  <div class="card" style="margin-top:2rem">
    <h2>System Health</h2>
    <p style="color:var(--muted);font-size:.9rem;margin-bottom:1.5rem">
      Live status for the DRINKOO RAG Chatbot platform.
    </p>

    <div id="alert-box" class="alert hidden"></div>

    <table id="status-table">
      <thead>
        <tr><th>Component</th><th>Status</th><th>Detail</th></tr>
      </thead>
      <tbody id="status-body">
        <tr><td colspan="3" style="text-align:center;color:var(--muted)">Loading…</td></tr>
      </tbody>
    </table>

    <div id="meta-section" style="margin-top:1.5rem;display:none">
      <h3 style="font-size:1rem;margin-bottom:.5rem">Deployment Info</h3>
      <table>
        <tbody id="meta-body"></tbody>
      </table>
    </div>

    <button class="btn btn-outline" onclick="loadStatus()" style="margin-top:1.2rem">🔄 Refresh</button>
  </div>
</div>

<script src="/static/app.js"></script>
<script>
  async function loadStatus() {
    try {
      const r = await fetch(API + "/status/health");
      const data = await r.json();

      const rows = [
        { component: "API",           status: data.status === "ok" ? "ok" : "error",   detail: data.status },
        { component: "Database",      status: data.database === "connected" ? "ok" : "error", detail: data.database },
        { component: "RAG / OpenRouter", status: data.rag_ready ? "ok" : "warn", detail: data.openrouter_configured ? "Configured" : "API key missing – RAG will use fallback" },
      ];

      document.getElementById("status-body").innerHTML = rows.map(r => `
        <tr>
          <td>${r.component}</td>
          <td><span class="badge badge-${r.status === 'ok' ? 'ok' : r.status === 'warn' ? 'warn' : 'error'}">
            ${r.status.toUpperCase()}</span></td>
          <td>${r.detail}</td>
        </tr>`).join("");

      const meta = [
        ["Version",     data.version],
        ["Environment", data.environment],
      ];
      document.getElementById("meta-body").innerHTML =
        meta.map(([k,v]) => `<tr><td style="font-weight:600">${k}</td><td>${v}</td></tr>`).join("");
      document.getElementById("meta-section").style.display = "";
    } catch (err) {
      showAlert("alert-box", "Could not reach the DRINKOO API – " + err.message, "error");
      document.getElementById("status-body").innerHTML =
        `<tr><td colspan="3" style="color:var(--danger)">⚠️ API unreachable</td></tr>`;
    }
  }

  loadStatus();
</script>
</body>
</html>
