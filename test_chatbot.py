/* DRINKOO – Shared JavaScript utilities */

const API = "";  // Same origin; change to e.g. "http://localhost:8000" if running separately

// ── Token helpers ──────────────────────────────────────────────────────────
function getToken() { return localStorage.getItem("drinkoo_token") || ""; }
function setToken(t) { localStorage.setItem("drinkoo_token", t); }
function clearToken()  { localStorage.removeItem("drinkoo_token"); localStorage.removeItem("drinkoo_user"); }
function getUser()  { return JSON.parse(localStorage.getItem("drinkoo_user") || "null"); }
function setUser(u) { localStorage.setItem("drinkoo_user", JSON.stringify(u)); }

function authHeaders() {
  return { "Authorization": "Bearer " + getToken(), "Content-Type": "application/json" };
}

// ── Auth guard ─────────────────────────────────────────────────────────────
async function requireAuth() {
  const token = getToken();
  if (!token) { window.location.href = "/"; return false; }
  try {
    const r = await fetch(API + "/auth/me", { headers: authHeaders() });
    if (!r.ok) { clearToken(); window.location.href = "/"; return false; }
    const data = await r.json();
    setUser(data);
    return true;
  } catch { clearToken(); window.location.href = "/"; return false; }
}

// ── Logout ─────────────────────────────────────────────────────────────────
async function logout() {
  try {
    await fetch(API + "/auth/logout", { method: "POST", headers: authHeaders() });
  } finally {
    clearToken();
    window.location.href = "/";
  }
}

// ── Show/hide UI helpers ───────────────────────────────────────────────────
function showAlert(elId, msg, type = "error") {
  const el = document.getElementById(elId);
  if (!el) return;
  el.textContent = msg;
  el.className = "alert alert-" + type;
  el.classList.remove("hidden");
  setTimeout(() => el.classList.add("hidden"), 5000);
}

function setLoading(btnId, loading) {
  const btn = document.getElementById(btnId);
  if (!btn) return;
  btn.disabled = loading;
  btn.textContent = loading ? "Please wait…" : btn.dataset.label || btn.textContent;
}
