/* ── DRINKOO Website – Global Design System ── */
:root {
  --primary:     #1e7e34;
  --primary-dk:  #155724;
  --accent:      #ff6b00;
  --accent-lt:   #fff3e8;
  --success:     #1e7e34;
  --danger:      #de350b;
  --bg:          #f4f7f5;
  --card:        #ffffff;
  --text:        #1a2e1a;
  --muted:       #5a7a5a;
  --border:      #d4e4d4;
  --radius:      12px;
  --shadow-sm:   0 1px 4px rgba(0,60,0,.12);
  --shadow:      0 4px 20px rgba(0,60,0,.15);
  --shadow-lg:   0 8px 40px rgba(0,60,0,.2);
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:'Segoe UI',Arial,sans-serif;background:var(--bg);color:var(--text);min-height:100vh}

/* ── NAV ── */
.navbar{background:var(--primary);color:#fff;padding:.75rem 2rem;display:flex;align-items:center;justify-content:space-between;position:sticky;top:0;z-index:100;box-shadow:var(--shadow-sm)}
.navbar .brand{font-size:1.4rem;font-weight:800;letter-spacing:1px;display:flex;align-items:center;gap:.4rem;text-decoration:none;color:#fff}
.navbar .nav-links{display:flex;align-items:center;gap:1.5rem}
.navbar .nav-links a{color:rgba(255,255,255,.85);text-decoration:none;font-size:.92rem;font-weight:500;transition:color .15s}
.navbar .nav-links a:hover{color:#fff}
.navbar .nav-links .btn-nav{background:var(--accent);color:#fff;padding:.4rem 1rem;border-radius:6px;font-weight:700}
.navbar .nav-links .btn-nav:hover{background:#e05e00;color:#fff}
.user-pill{background:rgba(255,255,255,.15);border-radius:20px;padding:.3rem .8rem;font-size:.82rem;font-weight:600}

/* ── HERO ── */
.hero{background:linear-gradient(135deg,#1e7e34 0%,#28a745 55%,#ff6b00 100%);color:#fff;padding:5rem 2rem 4rem;text-align:center;position:relative;overflow:hidden}
.hero::before{content:'';position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.04'%3E%3Ccircle cx='30' cy='30' r='20'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E") repeat}
.hero-content{position:relative;max-width:700px;margin:0 auto}
.hero h1{font-size:3rem;font-weight:900;margin-bottom:1rem;line-height:1.1}
.hero h1 span{color:#ffcc00}
.hero p{font-size:1.15rem;opacity:.9;margin-bottom:2rem;max-width:520px;margin-left:auto;margin-right:auto}
.hero-btns{display:flex;gap:1rem;justify-content:center;flex-wrap:wrap}
.hero-stats{display:flex;gap:3rem;justify-content:center;margin-top:3rem;flex-wrap:wrap}
.hero-stats .stat{text-align:center}
.hero-stats .stat .num{font-size:2rem;font-weight:800;color:#ffcc00}
.hero-stats .stat .lbl{font-size:.82rem;opacity:.8;margin-top:.2rem}

/* ── SECTION ── */
.section{padding:4rem 2rem;max-width:1100px;margin:0 auto}
.section-title{font-size:1.8rem;font-weight:800;margin-bottom:.4rem;color:var(--text)}
.section-sub{color:var(--muted);margin-bottom:2rem;font-size:.95rem}

/* ── PRODUCT CARDS ── */
.products-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:1.2rem}
.product-card{background:var(--card);border-radius:var(--radius);box-shadow:var(--shadow-sm);padding:1.4rem;transition:transform .2s,box-shadow .2s;cursor:pointer;border:1px solid var(--border)}
.product-card:hover{transform:translateY(-4px);box-shadow:var(--shadow)}
.product-card .cat-badge{display:inline-block;padding:.2rem .6rem;border-radius:20px;font-size:.72rem;font-weight:700;text-transform:uppercase;margin-bottom:.6rem}
.cat-soda{background:#e3f2fd;color:#1565c0}
.cat-juice{background:#fff3e0;color:#e65100}
.cat-sparkling{background:#e8f5e9;color:#2e7d32}
.product-card h3{font-size:1rem;font-weight:700;margin-bottom:.4rem}
.product-card .flavor{color:var(--muted);font-size:.82rem;margin-bottom:.8rem}
.product-card .price{font-size:1.3rem;font-weight:800;color:var(--primary)}
.product-card .price small{font-size:.75rem;font-weight:400;color:var(--muted)}
.product-card .meta{display:flex;gap:.6rem;flex-wrap:wrap;margin-top:.8rem}
.tag{background:var(--bg);border-radius:20px;padding:.15rem .5rem;font-size:.72rem;color:var(--muted)}
.tag.low-sugar{background:#e8f5e9;color:#2e7d32}
.tag.bulk{background:#e3f2fd;color:#1565c0}

/* ── PROMO BANNER ── */
.promos-row{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:1rem}
.promo-card{background:linear-gradient(135deg,#ff6b00,#ff9500);color:#fff;border-radius:var(--radius);padding:1.4rem;box-shadow:var(--shadow-sm)}
.promo-card .code{font-size:1.4rem;font-weight:900;letter-spacing:2px;background:rgba(255,255,255,.2);display:inline-block;padding:.2rem .8rem;border-radius:6px;margin-bottom:.5rem}
.promo-card .disc{font-size:2rem;font-weight:900;line-height:1}
.promo-card h4{margin-top:.3rem;font-size:.95rem;opacity:.9}
.promo-card small{opacity:.75;font-size:.78rem}

/* ── CHAT WIDGET ── */
.chat-fab{position:fixed;bottom:2rem;right:2rem;width:60px;height:60px;background:var(--primary);color:#fff;border-radius:50%;border:none;cursor:pointer;box-shadow:var(--shadow-lg);font-size:1.6rem;display:flex;align-items:center;justify-content:center;z-index:999;transition:transform .2s,background .2s}
.chat-fab:hover{background:var(--primary-dk);transform:scale(1.1)}
.chat-fab .badge-dot{position:absolute;top:4px;right:4px;width:12px;height:12px;background:#00c853;border-radius:50%;border:2px solid #fff}
.chat-widget{position:fixed;bottom:6rem;right:2rem;width:380px;max-height:580px;background:var(--card);border-radius:var(--radius);box-shadow:var(--shadow-lg);display:flex;flex-direction:column;z-index:998;overflow:hidden;transform:scale(0);transform-origin:bottom right;transition:transform .25s cubic-bezier(.34,1.56,.64,1);pointer-events:none}
.chat-widget.open{transform:scale(1);pointer-events:all}
.chat-header{background:var(--primary);color:#fff;padding:1rem 1.2rem;display:flex;align-items:center;justify-content:space-between}
.chat-header .chat-title{font-weight:700;font-size:.95rem}
.chat-header .chat-sub{font-size:.75rem;opacity:.8}
.chat-close{background:none;border:none;color:#fff;font-size:1.2rem;cursor:pointer;opacity:.8;line-height:1}
.chat-close:hover{opacity:1}
.chat-messages{flex:1;overflow-y:auto;padding:1rem;display:flex;flex-direction:column;gap:.7rem;background:#f8fafd}
.msg-row{display:flex;gap:.5rem;align-items:flex-end}
.msg-row.user{flex-direction:row-reverse}
.msg-bubble{max-width:80%;padding:.6rem .9rem;border-radius:16px;font-size:.88rem;line-height:1.45;word-break:break-word}
.msg-row.bot .msg-bubble{background:#fff;color:var(--text);border-radius:16px 16px 16px 4px;box-shadow:var(--shadow-sm)}
.msg-row.user .msg-bubble{background:var(--primary);color:#fff;border-radius:16px 16px 4px 16px}
.avatar{width:28px;height:28px;border-radius:50%;background:var(--primary);color:#fff;display:flex;align-items:center;justify-content:center;font-size:.75rem;font-weight:700;flex-shrink:0}
.avatar.user-av{background:var(--accent)}
.typing-dots{display:flex;gap:3px;padding:.5rem .8rem}
.typing-dots span{width:6px;height:6px;background:var(--muted);border-radius:50%;animation:bounce .9s infinite}
.typing-dots span:nth-child(2){animation-delay:.15s}
.typing-dots span:nth-child(3){animation-delay:.3s}
@keyframes bounce{0%,80%,100%{transform:translateY(0)}40%{transform:translateY(-6px)}}
.chat-suggestions{padding:.5rem .8rem;display:flex;gap:.4rem;flex-wrap:wrap;border-top:1px solid var(--border);background:#fff}
.chip{padding:.25rem .7rem;border:1px solid var(--border);border-radius:20px;font-size:.72rem;cursor:pointer;background:#fff;color:var(--muted);transition:all .15s;white-space:nowrap}
.chip:hover{background:var(--primary);color:#fff;border-color:var(--primary)}
.chat-input-area{padding:.8rem;border-top:1px solid var(--border);display:flex;gap:.5rem;background:#fff}
.chat-input-area input{flex:1;padding:.5rem .8rem;border:1.5px solid var(--border);border-radius:8px;font-size:.88rem;outline:none}
.chat-input-area input:focus{border-color:var(--primary)}
.chat-send{background:var(--primary);color:#fff;border:none;border-radius:8px;padding:.5rem .9rem;cursor:pointer;font-size:.95rem;transition:background .15s}
.chat-send:hover{background:var(--primary-dk)}
.chat-send:disabled{opacity:.5;cursor:not-allowed}

/* ── GENERAL ── */
.container{max-width:1100px;margin:0 auto;padding:0 2rem}
.btn{display:inline-block;padding:.65rem 1.6rem;border:none;border-radius:8px;cursor:pointer;font-size:.95rem;font-weight:700;text-decoration:none;transition:all .15s}
.btn-primary{background:var(--primary);color:#fff}
.btn-primary:hover{background:var(--primary-dk)}
.btn-accent{background:var(--accent);color:#fff}
.btn-accent:hover{background:#e05e00}
.btn-white{background:#fff;color:var(--primary)}
.btn-white:hover{background:#f0f4ff}
.btn-outline{background:transparent;border:2px solid var(--primary);color:var(--primary)}
.btn-outline:hover{background:var(--primary);color:#fff}
.card{background:var(--card);border-radius:var(--radius);box-shadow:var(--shadow-sm);padding:2rem;margin-bottom:1.5rem}
.form-group{margin-bottom:1rem}
.form-group label{display:block;font-weight:600;margin-bottom:.3rem;font-size:.88rem}
.form-group input{width:100%;padding:.6rem .9rem;border:1.5px solid var(--border);border-radius:8px;font-size:.95rem;outline:none;transition:border-color .15s}
.form-group input:focus{border-color:var(--primary)}
.alert{padding:.75rem 1rem;border-radius:8px;margin-bottom:1rem;font-size:.9rem}
.alert-success{background:#e3fcef;color:#006644;border:1px solid #abf5d1}
.alert-error{background:#ffebe6;color:#bf2600;border:1px solid #ffbdad}
.hidden{display:none!important}
.modal-overlay{position:fixed;inset:0;background:rgba(9,30,66,.5);z-index:500;display:flex;align-items:center;justify-content:center;padding:1rem}
.modal-overlay.hidden{display:none!important}
.modal{background:#fff;border-radius:var(--radius);box-shadow:var(--shadow-lg);width:100%;max-width:420px;padding:2rem;position:relative}
.modal-close{position:absolute;top:.8rem;right:.8rem;background:none;border:none;font-size:1.4rem;cursor:pointer;color:var(--muted);line-height:1}
footer{background:var(--text);color:rgba(255,255,255,.7);text-align:center;padding:2rem;font-size:.85rem}
footer strong{color:#fff}
@media(max-width:600px){
  .hero h1{font-size:2rem}
  .chat-widget{width:calc(100vw - 2rem);right:1rem;bottom:5rem}
  .chat-fab{bottom:1rem;right:1rem}
  .hero-stats{gap:1.5rem}
  .navbar{padding:.75rem 1rem}
  .navbar .nav-links{gap:.8rem}
}
