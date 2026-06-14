<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>DRINKOO – Upload Image</title>
  <link rel="stylesheet" href="/static/style.css"/>
</head>
<body>
<nav>
  <span class="brand">🥤 DRINKOO Upload</span>
  <span class="nav-links">
    <a href="/chat-page">Chat</a>
    <a href="/status-page">Status</a>
    <a href="#" onclick="logout()">Logout</a>
  </span>
</nav>

<div class="container" style="max-width:560px">
  <div class="card" style="margin-top:2rem">
    <h2>Upload Product Image</h2>
    <p style="color:var(--muted);font-size:.9rem;margin-bottom:1.2rem">
      Upload a JPEG, PNG, GIF, or WebP image. Maximum size: 5 MB.
    </p>

    <div id="alert-box" class="alert hidden"></div>

    <div class="drop-zone" id="drop-zone" onclick="document.getElementById('file-input').click()">
      <svg width="48" height="48" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"
           style="color:var(--muted)">
        <path d="M4 16v2a2 2 0 002 2h12a2 2 0 002-2v-2M12 12V4m0 0L8 8m4-4l4 4"/>
      </svg>
      <p>Click or drag &amp; drop an image here</p>
      <p style="font-size:.8rem">JPEG · PNG · GIF · WebP · max 5 MB</p>
    </div>

    <input id="file-input" type="file" accept="image/*" style="display:none" onchange="previewFile(event)"/>

    <div id="preview-section" style="display:none;margin-top:1rem">
      <img id="preview-img" src="" alt="preview"
           style="max-width:100%;max-height:240px;border-radius:8px;border:1px solid var(--border)"/>
      <p id="file-info" style="margin-top:.4rem;font-size:.85rem;color:var(--muted)"></p>
    </div>

    <button class="btn btn-primary" id="upload-btn" onclick="uploadImage()"
            style="margin-top:1rem;width:100%;display:none" data-label="Upload Image">
      Upload Image
    </button>

    <div id="result-section" style="display:none;margin-top:1rem">
      <div class="alert alert-success">
        <strong>✅ Upload successful!</strong><br/>
        <span id="result-text"></span>
      </div>
    </div>
  </div>
</div>

<script src="/static/app.js"></script>
<script>
  (async () => { await requireAuth(); })();

  // Drag & drop support
  const dz = document.getElementById("drop-zone");
  dz.addEventListener("dragover",  e => { e.preventDefault(); dz.classList.add("drag-over"); });
  dz.addEventListener("dragleave", () => dz.classList.remove("drag-over"));
  dz.addEventListener("drop", e => {
    e.preventDefault(); dz.classList.remove("drag-over");
    const f = e.dataTransfer.files[0];
    if (f) { document.getElementById("file-input").files = e.dataTransfer.files; previewFile({ target: { files: [f] } }); }
  });

  function previewFile(e) {
    const file = e.target.files[0];
    if (!file) return;

    // Client-side validation
    const allowed = ["image/jpeg","image/png","image/gif","image/webp"];
    if (!allowed.includes(file.type)) { showAlert("alert-box", "Invalid file type. Use JPEG, PNG, GIF, or WebP."); return; }
    if (file.size > 5 * 1024 * 1024) { showAlert("alert-box", "File is too large. Maximum is 5 MB."); return; }

    const reader = new FileReader();
    reader.onload = ev => {
      document.getElementById("preview-img").src = ev.target.result;
      document.getElementById("preview-section").style.display = "";
      document.getElementById("file-info").textContent =
        `${file.name} · ${file.type} · ${(file.size/1024).toFixed(1)} KB`;
      document.getElementById("upload-btn").style.display = "";
      document.getElementById("result-section").style.display = "none";
    };
    reader.readAsDataURL(file);
  }

  async function uploadImage() {
    const fileInput = document.getElementById("file-input");
    const file = fileInput.files[0];
    if (!file) { showAlert("alert-box", "Please select a file first."); return; }

    setLoading("upload-btn", true);
    const formData = new FormData();
    formData.append("file", file);

    try {
      const r = await fetch(API + "/upload/image", {
        method: "POST",
        headers: { "Authorization": "Bearer " + getToken() },
        body: formData,
      });
      if (r.status === 401) { showAlert("alert-box", "Session expired – please log in again"); clearToken(); setTimeout(() => window.location.href = "/", 2000); return; }
      const data = await r.json();
      if (!r.ok) { showAlert("alert-box", data.detail || "Upload failed"); return; }

      document.getElementById("result-text").textContent =
        `Saved as: ${data.filename} · ${data.size_bytes} bytes`;
      document.getElementById("result-section").style.display = "";
    } catch { showAlert("alert-box", "Network error – please try again"); }
    finally { setLoading("upload-btn", false); }
  }
</script>
</body>
</html>
