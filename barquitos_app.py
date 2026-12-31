import base64
import io
import secrets
import tempfile
import threading
import time
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components
from PIL import Image

# Favicon: el mismo logo amarillo de la portada
LOGO = Image.open(io.BytesIO(base64.b64decode(
    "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")))

st.set_page_config(page_title="Barquitos Cartesianos", page_icon=LOGO, layout="wide")
st.markdown("""<style>
.stApp{background:#060913}header,footer,#MainMenu{display:none!important}
.block-container{padding:0!important;max-width:100%!important}
</style>""", unsafe_allow_html=True)

html_code = r"""<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700;800;900&family=JetBrains+Mono:wght@600;700;800&display=swap');
*{box-sizing:border-box;font-family:'Outfit',system-ui,-apple-system,sans-serif}
html,body{height:100%;overflow-x:hidden}body{margin:0;height:100vh;min-height:100vh;padding:18px 16px 28px;color:#f8fafc;text-align:center;overflow-y:auto;overscroll-behavior:contain;
 background:radial-gradient(circle at 50% 28%,#162342 0%,#050811 85%) fixed #050811}

/* --- PORTADA: mismo estilo que Make 24 y EquilibraX --- */
#menu{max-width:940px;margin:14px auto 0;padding:8px 0}
.logo{width:82px;height:72px;margin:0 auto 12px;border-radius:20px;display:grid;place-items:center;
 background:linear-gradient(145deg,#fde047 0%,#eab308 55%,#ca8a04 100%);
 border:2.5px solid #fef08a;
 box-shadow:0 18px 40px rgba(234,179,8,.38),inset 0 2px 4px rgba(255,255,255,.55)}
.hero-title{margin:0 auto;width:fit-content;font-size:2.3rem;font-weight:900;letter-spacing:-0.5px;
 background:linear-gradient(90deg,#ffffff 0%,#93c5fd 50%,#fbbf24 100%);
 -webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.hero-sub{color:#94a3b8;margin:6px auto 18px;max-width:540px;font-size:0.94rem;line-height:1.4}

.toggle-btn{padding:6px 11px;font-size:.78rem;border-radius:10px;border:1px solid #334155;background:#070c17;color:#cbd5e1}
.toggle-btn.on{border-color:#38bdf8;color:#e0f2fe;background:rgba(56,189,248,.16)}
#saveBtn:disabled{opacity:1}

/* Estadísticas locales */
.stats-row{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:18px auto 0;max-width:760px}
.stat-pill{padding:6px 12px;border-radius:999px;background:rgba(13,19,34,.9);
 border:1px solid rgba(148,163,184,.2);font-size:0.68rem;color:#cbd5e1;font-weight:800}
.stat-pill b{color:#fbbf24;font-family:'JetBrains Mono',monospace;font-weight:800}

.mode-grid{display:grid;grid-template-columns:repeat(3,minmax(210px,260px));gap:18px;justify-content:center}
/* Cada tarjeta elige un tono; el tono decide borde, fondo, etiqueta y progreso */
.mode-card{--tono:148,163,184;--tono-fondo:23,33,56;--tono-etiqueta:linear-gradient(135deg,#2563eb,#38bdf8);--tono-texto:#7dd3fc;
 position:relative;display:block;padding:18px 14px;border-radius:18px;text-align:center;cursor:pointer;color:#f8fafc;white-space:normal;
 background:linear-gradient(160deg,rgba(var(--tono-fondo),.5) 0%,rgba(23,33,56,.88) 100%);
 border:1px solid rgba(var(--tono),.45);
 transition:transform .16s ease,border-color .16s ease,box-shadow .16s ease}
.mode-card:hover,.mode-card:active,.mode-card:focus-visible{transform:translateY(-3px);border-color:rgb(var(--tono));box-shadow:0 14px 30px rgba(var(--tono),.26)}
.tono-azul{--tono:56,189,248;--tono-fondo:12,74,110}
.tono-verde{--tono:52,211,153;--tono-fondo:6,78,59;--tono-etiqueta:linear-gradient(135deg,#059669,#10b981);--tono-texto:#6ee7b7}
.tono-ambar{--tono:251,191,36;--tono-fondo:120,53,15;--tono-etiqueta:linear-gradient(135deg,#b45309,#d97706);--tono-texto:#fde68a}
.tono-violeta{--tono:192,132,252;--tono-fondo:46,16,101;--tono-etiqueta:linear-gradient(135deg,#9333ea,#c084fc);--tono-texto:#e9d5ff}
.tono-rosa{--tono:251,113,133;--tono-fondo:136,19,55;--tono-etiqueta:linear-gradient(135deg,#e11d48,#f43f5e);--tono-texto:#fda4af}
.tono-principal{--tono:125,211,252;--tono-etiqueta:#facc15;--tono-texto:#fff;border:2px solid #7dd3fc;
 background:linear-gradient(160deg,#1d4ed8 0%,#0369a1 100%);box-shadow:0 0 26px rgba(56,189,248,.45)}
/* La etiqueta se apoya en el borde superior para no tapar nunca el icono */
.new-pill{position:absolute;top:-9px;right:14px;background:var(--tono-etiqueta);color:#fff;font-size:.62rem;font-weight:900;
 padding:3px 9px;border-radius:999px;letter-spacing:.5px;text-transform:uppercase;box-shadow:0 4px 12px rgba(0,0,0,.35)}
.tono-principal .new-pill{color:#1e1b04}
.mode-card .icon{display:grid;place-items:center;height:40px;margin-bottom:8px;font-size:2rem;line-height:1;color:var(--tono-texto)}
.mode-card .icon svg{width:36px;height:36px;cursor:inherit}
.mode-card b{display:block;font-size:1.02rem;font-weight:800;margin-bottom:5px}
.mode-card small{display:block;color:#94a3b8;font-size:.78rem;line-height:1.38;font-weight:400}
.tono-principal small{color:#e0f2fe}
.mode-progress-badge{display:inline-block;margin-top:8px;padding:3px 10px;border-radius:999px;font-family:'JetBrains Mono',monospace;
 font-size:.7rem;font-weight:800;background:rgba(var(--tono),.14);border:1px solid rgba(var(--tono),.42);color:var(--tono-texto)}

@media (max-width:900px){
  .logo{width:68px;height:60px;border-radius:17px}
  .hero-title{font-size:1.85rem;line-height:1.15}
  .hero-sub{font-size:.84rem}
  .mode-grid{grid-template-columns:minmax(0,370px)}
  .mode-card{display:flex;align-items:center;text-align:left;gap:14px;padding:13px 16px}
  .mode-card .icon{flex:0 0 36px;margin:0;font-size:1.8rem}
}

/* --- BOTONES / INPUTS --- */
.row{display:flex;flex-wrap:wrap;gap:16px;justify-content:center;align-items:flex-start}
button,input{font-size:.9rem;font-weight:700;border-radius:12px;border:1px solid #334155;background:linear-gradient(180deg,#1e293b 0%,#0f172a 100%);color:#e2e8f0;padding:9px 14px;transition:border-color .14s ease,color .14s ease,filter .14s ease}
button{cursor:pointer}button:hover:not(:disabled){border-color:#38bdf8;color:#fff}button:disabled{opacity:.4;cursor:default}
input{background:#060913;color:#fff}
:focus-visible{outline:3px solid #fff;outline-offset:2px}
.primary{background:linear-gradient(135deg,#2563eb,#3b82f6);border-color:#60a5fa;color:#fff}
.teal-btn{background:linear-gradient(135deg,#10b981,#059669);border-color:#6ee7b7}
.bar{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:8px 0}
input{width:190px;font-family:'JetBrains Mono',monospace}
.kbd-hint{font-size:.76rem;color:#94a3b8;margin:2px 0 8px}
.kbd-hint kbd{background:#0f172a;border:1px solid #334155;border-radius:5px;padding:1px 5px;color:#e2e8f0;font-family:'JetBrains Mono',monospace;font-size:.72rem}

/* --- JUEGO / PANELES ILUMINADOS --- */
#game{max-width:1420px;margin:0 auto}
.topbar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;margin:0 auto 8px;max-width:1020px;
 padding:8px 12px;border:1px solid rgba(148,163,184,.2);border-radius:16px;background:rgba(13,19,34,.94)}
.topbar-right{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:center}
.mode-tag{font-size:.76rem;font-weight:800;padding:6px 11px;border-radius:11px;
 background:linear-gradient(135deg,#1d4ed8,#6d28d9);border:1.5px solid #a5b4fc;color:#fff;box-shadow:0 4px 14px rgba(79,70,229,.32)}
.quad-hint{font-size:.78rem;font-weight:700;padding:5px 11px;border-radius:999px;min-height:28px;
 background:rgba(251,191,36,.12);border:1px solid rgba(251,191,36,.35);color:#fde047}
#status{font-weight:900;font-size:1.05rem;min-height:1.5em;margin:6px 0 6px;color:#fde047}

/* Barra de progreso del modo aprendizaje */
.learn-bar{max-width:540px;margin:6px auto 10px;padding:10px 14px;border-radius:14px;
 background:rgba(13,148,136,.14);border:1px solid rgba(45,212,191,.4)}
.learn-top{display:flex;justify-content:space-between;align-items:center;font-size:.82rem;font-weight:700;color:#99f6e4;margin-bottom:6px}
.learn-progress{height:7px;border-radius:999px;background:#07191d;overflow:hidden}
.learn-progress i{display:block;height:100%;background:linear-gradient(90deg,#2dd4bf,#fbbf24);transition:width .25s ease}
.learn-mission{font-size:.94rem;color:#f8fafc;margin-top:8px;font-weight:700}

/* Tarjeta resumen de fin de partida */
.summary-card{max-width:580px;margin:10px auto 14px;padding:16px 18px;border-radius:18px;
 background:linear-gradient(160deg,#131e38 0%,#090e1c 100%);
 border:1.5px solid #fbbf24;box-shadow:0 0 28px rgba(251,191,36,.22)}
.summary-card h3{margin:0 0 10px;font-size:1.25rem;color:#fff}
.summary-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));gap:10px;margin-bottom:12px}
.summary-box{background:#070c17;border:1px solid rgba(148,163,184,.22);border-radius:12px;padding:8px}
.summary-box b{display:block;font-size:1.2rem;color:#38bdf8}
.summary-box small{color:#94a3b8;font-size:.75rem}

.panel{width:min(450px,100%);background:#0d1322;border:1.5px solid rgba(148,163,184,.22);
 border-radius:20px;padding:12px;transition:border-color .25s ease,box-shadow .25s ease,opacity .25s ease}
.panel-head{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px;padding:0 4px}
.panel-head h2{margin:0;font-size:1rem;font-weight:900;display:flex;align-items:center;gap:8px}
.turn-dot{width:9px;height:9px;border-radius:50%;background:#475569;display:inline-block;transition:background .2s,box-shadow .2s}
.fleet-count{font-size:.8rem;font-weight:700;padding:3px 10px;border-radius:999px;
 background:rgba(15,23,42,.9);border:1px solid rgba(148,163,184,.25);color:#cbd5e1}

/* Estado iluminado cuando te toca disparar (enemigo) */
.panel.active-enemy{
 border-color:#38bdf8;
 box-shadow:0 0 0 2px rgba(56,189,248,.35),0 0 30px rgba(56,189,248,.32);
 opacity:1}
.panel.active-enemy .turn-dot{background:#38bdf8;box-shadow:0 0 10px #38bdf8}
.panel.active-enemy h2{color:#e0f2fe}

/* Estado iluminado cuando te disparan o colocas (tu flota) */
.panel.active-mine{
 border-color:#fbbf24;
 box-shadow:0 0 0 2px rgba(251,191,36,.32),0 0 30px rgba(251,191,36,.28);
 opacity:1}
.panel.active-mine .turn-dot{background:#fbbf24;box-shadow:0 0 10px #fbbf24}
.panel.active-mine h2{color:#fef3c7}

/* Panel modo aprendizaje */
.panel.active-learn{
 border-color:#2dd4bf;
 box-shadow:0 0 0 2px rgba(45,212,191,.35),0 0 30px rgba(45,212,191,.28);
 opacity:1}
.panel.active-learn .turn-dot{background:#2dd4bf;box-shadow:0 0 10px #2dd4bf}
.panel.active-learn h2{color:#ccfbf1}

.panel.dim{opacity:.72}

@keyframes flashHit{0%{box-shadow:0 0 0 3px #f43f5e,0 0 40px rgba(244,63,94,.65)}100%{}}
@keyframes flashWater{0%{box-shadow:0 0 0 3px #fbbf24,0 0 34px rgba(251,191,36,.5)}100%{}}
.panel.flash-hit{animation:flashHit .45s ease-out}
.panel.flash-water{animation:flashWater .45s ease-out}

@keyframes pulseRing{
  0%{r:9;opacity:.95;stroke-width:2.8}
  100%{r:17;opacity:0;stroke-width:1.2}
}
.last-ring{animation:pulseRing 1.35s ease-out infinite;pointer-events:none}

.fleet-bar{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:2px 0 8px}
.fleet-chip{display:inline-flex;align-items:center;gap:5px;padding:3px 8px;border-radius:999px;
 background:#070c17;border:1px solid rgba(148,163,184,.24);font-size:.76rem;font-weight:700;color:#e2e8f0}
.fleet-chip.done{opacity:.38;text-decoration:line-through;border-color:#334155}
.fleet-dots{display:inline-flex;gap:2.5px}
.fleet-dots i{display:block;width:6px;height:6px;border-radius:1.5px;background:#22c55e}
.fleet-chip.enemy-chip .fleet-dots i{background:#f43f5e}
.fleet-chip.done .fleet-dots i{background:#64748b}

/* --- DOCK DE BARCOS Y LATERALES DE DISPAROS --- */
.stage-wrap{display:flex;flex-wrap:wrap;gap:16px;justify-content:center;align-items:flex-start;margin:10px auto 12px;max-width:1380px}
.stage-wrap.is-setup .row{flex:1 1 470px;max-width:500px;margin:0}
.stage-wrap:not(.is-setup){display:grid;grid-template-columns:200px minmax(0,1fr) 200px;gap:14px;align-items:start}
.stage-wrap.is-learn{display:flex!important;justify-content:center}
@media (max-width:1180px){
  .stage-wrap:not(.is-setup){grid-template-columns:1fr}
}
.side-feed{
  background:#0d1322;border:1.5px solid rgba(148,163,184,.22);
  border-radius:18px;padding:12px;text-align:left;max-height:520px;overflow:auto;
  transition:border-color .22s ease,box-shadow .22s ease;
}
.side-feed.active-feed{
  border-color:#38bdf8;
  box-shadow:0 0 0 1px rgba(56,189,248,.28),0 0 18px rgba(56,189,248,.16);
}
.side-feed.active-enemy-feed{
  border-color:#fbbf24;
  box-shadow:0 0 0 1px rgba(251,191,36,.28),0 0 18px rgba(251,191,36,.16);
}
.side-feed h3{margin:0 0 8px;font-size:.86rem;font-weight:900;color:#e2e8f0;display:flex;justify-content:space-between;align-items:center}
.side-feed h3 span{font-size:.74rem;color:#94a3b8;font-weight:700}
.feed-list{display:flex;flex-direction:column;gap:6px}
.feed-item{
  display:flex;justify-content:space-between;align-items:center;gap:6px;
  padding:6px 8px;border-radius:10px;
  background:#070c17;border:1px solid rgba(148,163,184,.16);font-size:.78rem;
}
.feed-item:first-child{border-color:#38bdf8;box-shadow:0 0 0 1px rgba(56,189,248,.25)}
.feed-left{display:inline-flex;align-items:center;gap:6px;min-width:0}
.feed-num{font-family:'JetBrains Mono',monospace;font-size:.72rem;font-weight:800;color:#94a3b8;min-width:1.8em;text-align:right}
.feed-item b{font-family:'JetBrains Mono',monospace;color:#f8fafc;white-space:nowrap}
.feed-empty{color:#64748b;font-size:.78rem;text-align:center;padding:8px 0}

.ship-dock{flex:0 0 290px;width:min(320px,100%);background:#0d1322;border:1.5px solid rgba(56,189,248,.35);
 border-radius:20px;padding:14px;text-align:left;position:sticky;top:12px}
@media (max-width:860px){.ship-dock{position:static;flex:1 1 100%;max-width:500px}}
.ship-dock h3{margin:0 0 8px;font-size:.94rem;color:#e0f2fe}
.ship-dock p{margin:0 0 10px;font-size:.78rem;color:#94a3b8;line-height:1.35}
.dock-row{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:9px;align-items:center}
.dock-ship{display:inline-flex;align-items:center;justify-content:center;height:36px;padding:0 2px;border-radius:12px;
 border:2px solid transparent;cursor:grab;user-select:none;transition:transform .12s ease,opacity .15s ease}
.dock-ship svg{display:block;cursor:inherit;pointer-events:none}
.dock-ship:hover{background:rgba(56,189,248,.14)}
.dock-ship:active{cursor:grabbing;transform:scale(1.04)}
.dock-ship.placed{opacity:0;visibility:hidden;pointer-events:none;transition:opacity .2s ease}
.dock-ship.picking{border-color:#fbbf24;background:rgba(251,191,36,.16)}

/* --- PARPADEO DE BARCOS TOCADOS --- */
@keyframes hitBlink{
  0%,100%{filter:drop-shadow(0 0 2px #f43f5e);opacity:1}
  50%{filter:drop-shadow(0 0 10px #fb7185);opacity:.42}
}
@keyframes cellBlink{
  0%,100%{transform:scale(1);opacity:1}
  50%{transform:scale(1.16);opacity:.55}
}
.ship-hit-blink{animation:hitBlink 1.05s ease-in-out infinite}
.cell-hit-blink{animation:cellBlink .95s ease-in-out infinite;transform-box:fill-box;transform-origin:center}

/* --- MARCADOR VISUAL DE FLOTA POR TAMAÑOS --- */
.fleet-mini{display:flex;flex-direction:column;gap:4px;margin:2px 0 8px;align-items:center}
.fleet-mini-row{display:flex;gap:8px;justify-content:center;flex-wrap:wrap}
.mini-ship{display:inline-flex;gap:2.5px;padding:2px 4px;border-radius:5px;background:#070c17;border:1px solid rgba(148,163,184,.22)}
.mini-ship i{display:block;width:7px;height:7px;border-radius:50%;background:#22c55e}
.mini-ship.enemy i{background:#64748b}
.mini-ship.hit{border-color:#f43f5e;animation:hitBlink 1.05s ease-in-out infinite}
.mini-ship.hit i.dmg{background:#f43f5e}
.mini-ship.sunk{opacity:.45;border-color:#f43f5e;background:rgba(244,63,94,.16)}
.mini-ship.sunk i{background:#f43f5e}

svg{width:100%;touch-action:manipulation;font-family:'JetBrains Mono',monospace;cursor:crosshair}.stage-wrap.is-setup #mine{touch-action:none}
.hide{display:none!important}

.badge{display:inline-block;padding:1px 7px;border-radius:999px;font-size:.72rem;font-weight:800;letter-spacing:.02em}
.badge-hit{background:rgba(244,63,94,.22);color:#fda4af;border:1px solid rgba(244,63,94,.45)}
.badge-sunk{background:rgba(244,63,94,.38);color:#fff;border:1px solid #f43f5e}
.badge-water{background:rgba(251,191,36,.16);color:#fde68a;border:1px solid rgba(251,191,36,.38)}
.reset-stats-btn{padding:4px 10px;font-size:.74rem;border-radius:999px;background:rgba(15,23,42,.8);border:1px solid rgba(148,163,184,.25);color:#94a3b8}
.reset-stats-btn:hover{border-color:#f43f5e;color:#fda4af}
.learn-quiz{margin-top:8px;padding-top:8px;border-top:1px solid rgba(45,212,191,.28);display:flex;flex-wrap:wrap;gap:6px;justify-content:center;align-items:center;font-size:.82rem;color:#ccfbf1}
.learn-quiz button{padding:4px 9px;font-size:.76rem;border-radius:8px;border-color:rgba(45,212,191,.45);background:#07191d}
.learn-quiz button.ok{background:rgba(34,197,94,.28);border-color:#22c55e;color:#bbf7d0}
.learn-quiz button.err{background:rgba(244,63,94,.25);border-color:#f43f5e;color:#fecdd3}
#start:not(:disabled){background:linear-gradient(135deg,#facc15,#f59e0b)!important;color:#1e1b04!important;border-color:#fef08a!important;box-shadow:0 0 22px rgba(250,204,21,.75);animation:listo 1.4s ease-in-out infinite}
@keyframes listo{50%{box-shadow:0 0 6px rgba(250,204,21,.35)}}
@media (prefers-reduced-motion:reduce){#start:not(:disabled),.face::before,.pet-avatar-aura-wrap::before{animation:none!important}}
.duel-box{max-width:660px;margin:16px auto;padding:14px;border-radius:18px;border:1px solid rgba(251,113,133,.6);background:linear-gradient(160deg,rgba(136,19,55,.5) 0%,rgba(23,33,56,.88) 100%)}
.duel-box p{margin:6px 0;color:#cbd5e1;font-size:.88rem}
.duel-box select{background:#172138;color:#f8fafc;border-radius:10px;padding:8px}
#enemyPanel.waiting,#minePanel.waiting{border:3px solid #fde047!important;box-shadow:0 0 28px rgba(250,204,21,.7);animation:espera 1.3s ease-in-out infinite}
@keyframes espera{50%{box-shadow:0 0 8px rgba(250,204,21,.3)}}
@media (prefers-reduced-motion:reduce){#enemyPanel.waiting,#minePanel.waiting{animation:none}}
#duelInfo{margin:8px auto;text-align:center}
#duelInfo .answer{font-size:2rem;font-weight:900;color:#fb7185}
#duelInfo .answer.water{color:#7dd3fc}
#duelInfo .turn{font-size:1.25rem;font-weight:800;color:#f8fafc}
#duelInfo small{color:#94a3b8}
/* Contra la máquina: tu disparo y el suyo, uno al lado del otro */
#duelInfo .shots{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 28px;max-width:1000px;margin:0 auto}
#duelInfo .shot small{display:block;font-weight:700}
#duelInfo .shot .answer{font-size:clamp(1.05rem,2.5vw,1.7rem);line-height:1.2;white-space:nowrap}
#duelInfo .answer.none{color:#475569}
@media(max-width:760px){#duelInfo .shot span{display:block}#duelInfo .shot .sep{display:none}#duelInfo .shots{gap:4px 8px}#duelInfo .turn{font-size:1.05rem}}
@media(max-width:480px){#duelInfo .shot .answer{font-size:min(4.1vw,1.05rem)}}
#menu.duel-view>*:not(#duelBox){display:none!important}
#versus{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:center;margin:8px auto}
.face{position:relative;display:inline-grid;place-items:center;flex:0 0 42px;width:42px;height:42px;border-radius:50%;font-size:1.55rem;line-height:1;
 background:radial-gradient(circle at 30% 25%,#334155,#0f172a);box-shadow:0 0 14px color-mix(in srgb,var(--pet-aura) 40%,transparent)}
.face::before{content:"";position:absolute;inset:0;border:2px solid var(--pet-aura);border-radius:50%;animation:petAuraPulse 2.8s ease-in-out infinite;pointer-events:none}
.face i{position:absolute;top:-15px;font-style:normal;font-size:1rem}
#versus em{font-style:normal;font-weight:900;color:#fbbf24}
.news{font-weight:900;font-size:1.15rem;color:#fde047;margin-bottom:10px}
  #duelPopup{position:relative;inset:auto;z-index:2;display:flex;justify-content:center;align-items:center;padding:0;margin:12px auto;overflow:visible;background:transparent;pointer-events:auto}
  #duelPopup.hide{display:none}
  #duelPopup .pop{width:min(420px,100%);max-height:calc(100dvh - 32px);overflow-y:auto;padding:26px;border-radius:24px;text-align:center;background:linear-gradient(160deg,#131e38 0%,#090e1c 100%);border:1.5px solid #fbbf24;box-shadow:0 0 40px rgba(250,204,21,.35)}
  #duelPopup .emoji{font-size:3.6rem}#duelPopup h2{margin:6px 0;font-size:1.8rem;color:#fde047}
  #duelPopup.lost .pop{border-color:#38bdf8;box-shadow:0 0 40px rgba(56,189,248,.3)}#duelPopup.lost h2{color:#7dd3fc}
  #duelPopup button{margin:6px}
  .steps{display:flex;gap:5px;justify-content:center;margin-bottom:6px}
  .step{display:grid;place-items:center;flex:0 1 34px;aspect-ratio:1;min-width:0;border-radius:9px;border:2px solid #334155;color:#94a3b8;font-weight:800;font-size:.85rem}
  .step.done{background:var(--c,#fde047);border-color:var(--c,#fde047);color:#0f172a}
  .step.now{border-color:var(--c);color:#fff;box-shadow:0 0 14px var(--c)}
  .accuracy{display:block;margin-top:10px;color:#e0f2fe;font-weight:700}
  .free-level{margin:10px auto;text-align:center;color:#cbd5e1;font-size:.85rem}.free-level select{background:#172138;color:#f8fafc;border-radius:10px;padding:7px}
  .stage-wrap.is-learn .row{flex:1 1 470px;max-width:500px;margin:0}
  .stage-wrap.is-learn #enemyPanel{width:100%}
  .overlay{position:fixed;inset:0;z-index:60;display:flex;justify-content:center;align-items:center;padding:16px 12px;overflow-y:auto;overscroll-behavior:contain;background:rgba(2,6,23,.86);backdrop-filter:blur(8px);text-align:center}
  .overlay.hide{display:none}.overlay .box{width:min(520px,100%);padding:20px;border-radius:22px;background:linear-gradient(160deg,#131e38 0%,#090e1c 100%);border:1px solid rgba(56,189,248,.45);box-shadow:0 24px 60px rgba(0,0,0,.6)}
  #quizPlane{width:min(440px,100%,58vh);touch-action:manipulation;cursor:crosshair}#dipCanvas{width:100%;height:auto;border-radius:12px}
  #quiz h3{margin:8px 0}
  #myCode{font:900 3.4rem 'JetBrains Mono',monospace;letter-spacing:8px;color:#fde047}
  #rivalCode{text-transform:uppercase;width:150px;font-size:1.4rem;text-align:center}
#codeBox{position:static;inset:auto;z-index:auto;display:block;padding:0;margin:12px auto;background:transparent;overflow:visible}
#codeBox .box{width:min(520px,100%);margin:auto}
.duel-intro{max-width:560px;margin:6px auto 16px}
.duel-identity-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;max-width:560px;margin:14px auto}
.duel-identity-card{min-width:0;padding:13px 12px;border:1px solid rgba(148,163,184,.28);border-radius:15px;background:rgba(7,12,23,.58);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px}
.duel-identity-card h4{margin:0;color:#e2e8f0;font-size:.86rem;font-weight:800;letter-spacing:.02em}
.duel-self-line{display:flex;align-items:center;justify-content:center;gap:9px;min-height:48px}
.duel-self-line b{font-size:1rem}
.duel-self-line .face{width:42px;height:42px;flex-basis:42px}
.duel-edit-profile{font-size:.78rem;padding:7px 12px;border-radius:999px;background:rgba(56,189,248,.12);border-color:rgba(56,189,248,.45);color:#bae6fd}
.rival-identity{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:8px;margin:0 auto}
.rival-identity input{width:145px;max-width:100%}
.rival-identity select{font-size:1.2rem;padding:7px;background:#172138;color:#f8fafc;border:1px solid #334155;border-radius:10px}
.duel-code-heading{margin:16px 0 7px;font-size:.88rem;color:#e2e8f0}
.duel-box hr{border:0;border-top:1px solid #475569;margin:16px 0}
@media(max-width:520px){.duel-identity-grid{grid-template-columns:1fr;gap:9px}.duel-identity-card{padding:10px}.duel-intro{font-size:.82rem}}

  .learn-rules{max-width:900px;margin:0 auto 12px;padding:12px 16px;text-align:left;
    border:1px solid rgba(94,234,212,.35);border-radius:14px;
    background:rgba(13,148,136,.12);color:#cbd5e1;font-size:.9rem;line-height:1.45}
  .learn-rules b{display:block;color:#5eead4;margin-bottom:4px}
  .learn-rules p{margin:0}
  #summaryCard:empty{display:none!important}
  #duelBox{max-width:560px;margin:8px auto;padding:20px;text-align:center}
  #duelBox #duelBack{display:block;margin:0;padding:7px 12px;font-size:.85rem}
  .duel-head h2{margin:8px 0 2px;font-size:1.7rem;font-weight:900}.duel-head p{margin:0;color:#fda4af}
  .duel-player{display:flex;flex-direction:column;align-items:center;gap:8px;margin:18px 0}
  .duel-player .face{width:64px;height:64px;flex-basis:64px;font-size:2.3rem}.duel-player b{font-size:1.2rem}
  .duel-steps{counter-reset:paso;list-style:none;margin:0 0 18px;padding:0;text-align:left;display:grid;gap:8px}
  .duel-steps li{counter-increment:paso;display:flex;gap:12px;align-items:center;padding:10px 12px;border-radius:14px;background:rgba(7,12,23,.55);color:#cbd5e1;line-height:1.35}
  .duel-steps li::before{content:counter(paso);flex:0 0 28px;height:28px;display:grid;place-items:center;border-radius:50%;background:#f43f5e;color:#fff;font-weight:900}
  .duel-steps b{color:#fff}
  .duel-action{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;align-items:center}
  .duel-action label{font-weight:700;color:#cbd5e1}#duelBox .duel-action select{padding:11px}
  #duelBox .duel-action .primary{padding:12px 22px;font-size:1rem}
  #duelError:empty{display:none}
  .resume-card{display:flex;align-items:center;justify-content:center;gap:4px 8px;margin:-8px auto 16px;font-size:.85rem;color:#94a3b8}
  #resumeText{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .resume-card button{flex:none;background:none;border-color:transparent;padding:6px 10px;font-size:.85rem}
  #resumeGo{color:#7dd3fc;text-decoration:underline;text-underline-offset:3px}#resumeDrop{color:#94a3b8}
  .howto{flex-basis:100%;color:#cbd5e1;font-size:.85rem}.howto summary{cursor:pointer;color:#7dd3fc;font-weight:800}.howto p{max-width:480px;margin:6px auto}
  @media (hover:none),(max-width:700px){#kbdHint{display:none!important}}
  /* móvil: el plano primero; botones, barcos e historial debajo */
  @media (max-width:700px){
    #game:not(.hide){display:flex;flex-direction:column}
    #game>*{order:1}#game>#fire{order:2}#game>#stageWrap{order:3}#game>#setup{order:4}
    #game .topbar{margin-bottom:4px}#game #versus{margin:2px auto}#game #versus .face{width:32px;height:32px;flex-basis:32px;font-size:1.15rem}
    #game #status{font-size:.95rem;margin:4px 0}#game #fire{margin:2px 0}
    #stageWrap{margin:4px auto}#stageWrap>.row{order:1;width:100%}#stageWrap>.ship-dock{order:2}#stageWrap>.side-feed{order:3}
    #stageWrap .panel{display:flex;flex-direction:column;padding:8px}#stageWrap .panel .fleet-bar{order:3}
  }

  /* --- PERFIL: bloque compartido con Make 24 y EquilibraX (si cambia en una, cambiarlo en las tres) --- */
  @keyframes petAuraPulse {
    0%, 100% { opacity: 0.55; transform: scale(0.97); }
    50% { opacity: 1; transform: scale(1.04); }
  }
  .splash-profile-panel {
    display: flex;
    align-items: center;
    gap: 12px;
    width: max-content;
    max-width: 100%;
    margin: 0 auto 24px;
    padding: 8px 12px;
    border: 1px solid rgba(56, 189, 248, 0.38);
    border-radius: 999px;
    background: rgba(15, 23, 42, 0.78);
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.2);
  }
  .splash-profile-greeting { color: #dbeafe; font-size: 0.9rem; font-weight: 900; overflow-wrap: anywhere; min-width: 0; }
  .splash-profile-edit {
    border: 1px solid rgba(245, 158, 11, 0.48);
    border-radius: 999px;
    padding: 8px 12px;
    color: #fde68a;
    background: rgba(120, 53, 15, 0.25);
    font-weight: 900;
    font-size: 0.78rem;
  }
  .splash-profile-edit:hover:not(:disabled) { background: rgba(120, 53, 15, 0.42); border-color: #fbbf24; }
  .profile-card {
    width: min(480px, 100%);
    max-height: 92dvh;
    overflow-y: auto;
    margin: 0 auto;
    padding: 22px;
    background: linear-gradient(160deg, #131e38 0%, #090e1c 100%);
    border: 1px solid rgba(56, 189, 248, 0.45);
    border-radius: 22px;
    color: #f8fafc;
    text-align: center;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.6);
  }
  .profile-card h2 { margin: 0 0 6px; font-size: 1.45rem; font-weight: 900; }
  .profile-card p { color: #cbd5e1; margin: 0 0 14px; font-size: 0.88rem; line-height: 1.45; }
  .profile-label { display: block; margin: 0 0 7px; font-size: 0.88rem; font-weight: 800; color: #e2e8f0; }
  .profile-name-input {
    width: 100%;
    padding: 12px 14px;
    margin: 0 0 16px;
    border-radius: 12px;
    border: 2px solid #334155;
    background: #060913;
    color: #fff;
    font-size: 1rem;
    font-weight: 700;
    text-align: center;
    outline: none;
  }
  .profile-name-input:focus { border-color: var(--accent-cyan); box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.15); }
  .avatar-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px; margin: 0 0 16px; }
  .avatar-choice {
    flex-direction: column;
    gap: 3px;
    min-width: 0;
    padding: 9px 4px;
    border: 2px solid rgba(148, 163, 184, 0.25);
    border-radius: 14px;
    background: rgba(30, 41, 59, 0.65);
  }
  .avatar-choice .animal { font-size: 1.9rem; line-height: 1.2; }
  .avatar-choice .animal-name { font-size: 0.74rem; font-weight: 800; color: #cbd5e1; }
  .avatar-choice.selected {
    border-color: #38bdf8;
    background: linear-gradient(145deg, rgba(3, 105, 161, 0.55), rgba(30, 41, 59, 0.9));
    box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.16);
  }
  .btn-profile {
    width: 100%;
    padding: 12px 18px;
    border: 1px solid #60a5fa;
    border-radius: 14px;
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    color: #fff;
    font-weight: 900;
    font-size: 0.98rem;
  }
  .btn-profile:hover:not(:disabled) { filter: brightness(1.12); }

  .pet-profile-card {
    width: min(1040px, 100%);
    max-height: 93dvh;
    overflow-y: auto;
    background: linear-gradient(160deg, #131e38 0%, #090e1c 100%);
    border: 1px solid rgba(56, 189, 248, 0.45);
    border-radius: 22px;
    padding: 20px;
    color: #f8fafc;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.7);
  }
  .pet-profile-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-bottom: 6px; }
  .pet-profile-head h2 { margin: 0; font-size: 1.4rem; font-weight: 900; }
  .pet-profile-intro { margin: 0 0 14px; color: #bdcbe0; font-size: 0.84rem; line-height: 1.45; }
  .pet-profile-grid { display: grid; grid-template-columns: minmax(290px, 0.8fr) minmax(0, 1.2fr); gap: 16px; align-items: stretch; }
  .pet-profile-left, .pet-profile-right {
    background: rgba(7, 14, 29, 0.55);
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 18px;
    padding: 14px;
    min-width: 0;
  }
  .pet-profile-left { display: flex; flex-direction: column; gap: 10px; }
  .pet-profile-right h3 { margin: 0 0 4px; font-size: 1.08rem; font-weight: 900; }
  .pet-learning-intro { margin: 0 0 12px; color: #aab8ca; font-size: 0.8rem; line-height: 1.4; }
  .pet-preview {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 20px;
    min-height: 146px;
    padding: 18px 12px 12px;
    border-radius: 16px;
    background: rgba(15, 23, 42, 0.8);
    border: 1px solid rgba(148, 163, 184, 0.2);
  }
  .pet-preview-name { font-size: 1.3rem; font-weight: 900; overflow-wrap: anywhere; }
  .pet-info-box {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px 14px;
    border: 1px solid rgba(148, 163, 184, 0.28);
    border-radius: 16px;
    background: rgba(30, 41, 59, 0.55);
    color: #aab8ca;
    font-size: 0.78rem;
    line-height: 1.42;
    text-align: left;
  }
  .pet-info-box strong { color: #e2e8f0; font-size: 0.92rem; }
  .pet-info-box .pet-info-icon { font-size: 1.6rem; flex-shrink: 0; }
  .pet-info-box.activo { border-color: rgba(251, 191, 36, 0.8); background: linear-gradient(115deg, rgba(120, 83, 10, 0.34), rgba(88, 58, 8, 0.2)); color: #fef3c7; }
  .pet-info-box.activo strong { color: #fff; }
  .pet-info-box:not(.activo) .pet-info-icon { filter: grayscale(0.7); opacity: 0.7; }
  .aura-dots { display: flex; flex-wrap: wrap; gap: 5px; margin: 7px 0 4px; }
  .aura-dots span { width: 13px; height: 13px; border-radius: 50%; border: 1px solid rgba(255, 255, 255, 0.55); }
  .aura-dots .actual { outline: 2px solid #fff; outline-offset: 1px; }
  .pet-course-row { margin-top: 8px; padding: 10px 11px; border-radius: 14px; background: rgba(30, 41, 59, 0.72); }
  .pet-course-top, .pet-course-note { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
  .pet-course-name { font-size: 0.86rem; font-weight: 900; color: #f1f5f9; }
  .pet-course-value { font-size: 0.8rem; font-weight: 900; color: #cbd5e1; white-space: nowrap; }
  .pet-course-bar { height: 7px; margin-top: 7px; border-radius: 99px; background: rgba(148, 163, 184, 0.2); overflow: hidden; }
  .pet-course-bar span { display: block; height: 100%; border-radius: inherit; background: linear-gradient(90deg, #38bdf8, #34d399); }
  .pet-course-note { align-items: flex-start; margin-top: 5px; font-size: 0.72rem; line-height: 1.35; color: #aab8ca; }
  .pet-course-note strong { color: #7dd3fc; font-weight: 800; text-align: right; }
  .pet-profile-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    margin-top: 14px;
    padding-top: 12px;
    border-top: 1px solid rgba(148, 163, 184, 0.2);
  }
  .pet-reset-hint { font-size: 0.72rem; color: #94a3b8; line-height: 1.35; }
  .pet-reset-btn { padding: 10px 14px; border: 1px solid rgba(248, 113, 113, 0.58); background: rgba(127, 29, 29, 0.25); color: #fecaca; font-weight: 900; border-radius: 12px; }
  .pet-reset-btn:hover:not(:disabled) { background: rgba(127, 29, 29, 0.48); border-color: #f87171; }
  .pet-reset-dialog {
    width: min(400px, 100%);
    padding: 20px;
    border-radius: 18px;
    background: linear-gradient(160deg, #1e293b 0%, #0f172a 100%);
    border: 1px solid rgba(248, 113, 113, 0.55);
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.6);
    text-align: center;
  }
  .pet-reset-dialog h3 { margin: 0 0 8px; font-size: 1.08rem; }
  .pet-reset-dialog p { margin: 0 0 16px; font-size: 0.86rem; color: #cbd5e1; line-height: 1.5; }
  .pet-reset-dialog-actions { display: flex; gap: 9px; }
  .pet-reset-dialog-actions button { flex: 1; padding: 11px; border-radius: 12px; }
  .pet-reset-confirm-btn { background: #b91c1c; border-color: #f87171; color: #fff; }

  .profile-actions { display: flex; gap: 10px; }
  .profile-cancel { flex: 1; border-radius: 14px; background: #334155; border-color: #64748b; }
  .pet-avatar-aura-wrap { position: relative; flex: 0 0 104px; width: 104px; height: 104px; display: grid; place-items: center; }
  .pet-avatar-aura-wrap::before {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: 50%;
    border: 3px solid var(--pet-aura, #38bdf8);
    box-shadow: 0 0 18px var(--pet-aura, #38bdf8), inset 0 0 12px color-mix(in srgb, var(--pet-aura, #38bdf8) 35%, transparent);
    animation: petAuraPulse 2.8s ease-in-out infinite;
  }
  .pet-preview-avatar { position: relative; z-index: 1; font-size: 4rem; line-height: 1; }
  .pet-master-crown { position: absolute; z-index: 3; top: -15px; left: 50%; transform: translateX(-50%); font-size: 1.8rem; line-height: 1; display: none; }
  .pet-avatar-aura-wrap.is-master .pet-master-crown { display: block; }
  @media (max-width: 760px) {
    .splash-profile-panel { gap: 9px; padding: 7px 10px; }
    .splash-profile-greeting { font-size: 0.8rem; }
    .splash-profile-edit { padding: 7px 10px; font-size: 0.72rem; }
    .profile-card { padding: 18px 15px; }
    .pet-profile-card { padding: 14px; }
    .pet-profile-grid { grid-template-columns: 1fr; }
    .pet-profile-footer { align-items: stretch; flex-direction: column; }
  }

  /* --- PERFIL: lo propio de Barquitos --- */
  #profileModal{z-index:55}#editModal{z-index:57}#resetModal{z-index:58}
  #profileModal .pet-profile-card{margin:auto;text-align:left}
  #editModal .profile-card,#resetModal .pet-reset-dialog{margin:auto}
  .profile-name-input{font-family:'Outfit',system-ui,sans-serif}
  .avatar-choice{display:flex;align-items:center}
  .stage-row.here{outline:1px solid rgba(56,189,248,.7);background:rgba(12,74,110,.4)}
  .stage-row .steps{justify-content:flex-start;margin:9px 0 0}
  .step{flex-basis:32px}
  .pf-actions{display:flex;gap:9px;margin-top:auto}
  .pf-actions .btn-continue{flex:1;padding:12px 18px;font-size:.98rem;border-radius:14px;background:linear-gradient(135deg,#10b981 0%,#059669 100%);border-color:#6ee7b7;color:#fff}
  .pf-actions #menuDiploma{border-radius:14px;border-color:#fbbf24;color:#fde68a}
</style></head><body>

<div id="quiz" class="overlay hide" role="dialog" aria-modal="true"><div class="box">
    <b>⏱️ Reto de coordenadas · <span id="quizTime"></span></b><h3 id="quizAsk" aria-live="polite"></h3>
    <svg id="quizPlane" viewBox="0 0 460 460"></svg><div class="bar" id="quizOptions"></div><p id="quizNote"></p>
    <button type="button" id="quizEnd">Saltar</button>
  </div></div>
  <div id="diploma" class="overlay hide" role="dialog" aria-modal="true"><div class="box">
    <canvas id="dipCanvas" width="1000" height="700" role="img" aria-label="Diploma de la corona"></canvas>
    <div class="bar"><button type="button" class="primary" id="dipSave">Descargar diploma</button><button type="button" id="dipClose">Cerrar</button></div>
  </div></div>
  <div id="profileModal" class="overlay hide" role="dialog" aria-modal="true" aria-labelledby="profileTitle">
    <div class="pet-profile-card">
      <div class="pet-profile-head"><h2 id="profileTitle">👤 Mi perfil</h2><button type="button" id="profileClose">Cerrar ✕</button></div>
      <p class="pet-profile-intro">Tu mascota evoluciona contigo: gana batallas en la Aventura para conseguir las 10 auras y la corona.</p>
      <div class="pet-profile-grid">
        <section class="pet-profile-left">
          <div class="pet-preview">
            <div class="pet-avatar-aura-wrap" id="profileBig"><span class="pet-preview-avatar" id="profileBigAvatar"></span><span class="pet-master-crown" role="img" aria-label="Corona">👑</span></div>
            <strong class="pet-preview-name" id="profileBigName"></strong>
          </div>
          <button type="button" class="btn-profile" id="profileEditOpen">✏️ Editar nombre y mascota</button>
          <div class="pet-info-box activo" id="auraInfo"></div>
          <div class="pet-info-box" id="crownInfo"></div>
          <div class="pf-actions">
            <button type="button" class="btn-continue" id="pfPlay"></button>
            <button type="button" id="menuDiploma" class="hide">🎓 Mi diploma</button>
          </div>
        </section>
        <section class="pet-profile-right" aria-labelledby="pathTitle">
          <h3 id="pathTitle">🧭 Camino a la corona</h3><p class="pet-learning-intro">Tu nivel en la Aventura y lo que has conseguido en cada plano.</p>
          <div class="pet-course-row">
            <div class="pet-course-top"><span class="pet-course-name" id="pfLevel"></span><span class="pet-course-value" id="pfWins"></span></div>
            <div class="pet-course-bar"><span id="pfFill"></span></div>
          </div>
          <div id="levelPath"></div>
          <div class="pet-course-row" id="learnRow"></div>
        </section>
      </div>
      <div class="pet-profile-footer"><span class="pet-reset-hint">Para dispositivos compartidos: deja el perfil como nuevo.</span><button type="button" class="pet-reset-btn" id="resetProfile">↻ Reiniciar mi progreso</button></div>
    </div>
  </div>
  <div id="editModal" class="overlay hide" role="dialog" aria-modal="true" aria-labelledby="editTitle">
    <div class="profile-card">
      <div style="font-size:2.4rem;margin-bottom:5px" id="editPreview" aria-hidden="true"></div>
      <h2 id="editTitle">Tu perfil</h2>
      <p>Puedes cambiar tu nombre o mascota cuando quieras. Tu progreso no se modifica.</p>
      <label for="nameInput" class="profile-label">Tu nombre o apodo</label>
      <input id="nameInput" class="profile-name-input" maxlength="16" autocomplete="nickname" placeholder="Por ejemplo, Alex">
      <div class="profile-label">Elige tu mascota</div>
      <div class="avatar-grid" id="avatarRow"></div>
      <div class="profile-actions"><button type="button" class="profile-cancel" id="editCancel">Cancelar</button><button type="button" class="btn-profile" id="editSave">Guardar cambios</button></div>
    </div>
  </div>
  <div id="resetModal" class="overlay hide" role="dialog" aria-modal="true" aria-labelledby="resetTitle">
    <div class="pet-reset-dialog"><h3 id="resetTitle">⚠️ ¿Reiniciar tu progreso?</h3>
      <p>Volverás al nivel 1 y perderás la corona y tus mejores marcas. También se borran tu nombre, tu mascota y la partida guardada.</p>
      <div class="pet-reset-dialog-actions"><button type="button" id="resetCancel">Cancelar</button><button type="button" class="pet-reset-confirm-btn" id="resetConfirm">Sí, reiniciar</button></div></div>
  </div>
  <section id="menu">
  <div class="logo" aria-hidden="true">
    <svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="#1e1b04" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
      <path d="M2 20c2 0 2-1.5 4-1.5s2 1.5 4 1.5 2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 4-1.5"/>
      <path d="M4 16l2-7h12l2 7"/>
      <path d="M12 9V4l5 2.5L12 9"/>
    </svg>
  </div>
  <h1 class="hero-title">Barquitos Cartesianos</h1>
  <p class="hero-sub">Aprende las coordenadas (x, y) en batallas navales</p>
  <div class="splash-profile-panel" role="region" aria-label="Mi perfil de jugador"><div id="profileChip" style="display:contents"></div><button type="button" class="splash-profile-edit" id="editProfile">👤 Mi perfil</button></div>

  <div id="resumeCard" class="resume-card hide" role="region" aria-label="Partida sin terminar">
    <span id="resumeText"></span><button type="button" id="resumeGo">Continuar</button><button type="button" id="resumeDrop" aria-label="Descartar la partida" title="Descartar la partida">✕</button>
  </div>
  <div class="mode-grid">
    <button type="button" class="mode-card tono-verde" id="startLearn">
      <span class="new-pill">Empieza aquí</span>
      <span class="icon" aria-hidden="true">🎓</span>
      <span class="mode-text"><b>Modo Aprendizaje</b><small>10 barcos objetivo, distintos en cada partida: cuadrantes, ejes y negativos</small><span class="mode-progress-badge">Escribe (x, y)</span></span>
    </button>
    <button type="button" class="mode-card tono-principal" id="advCard">
      <span class="new-pill">Modo principal</span>
      <span class="icon" aria-hidden="true">👑</span>
      <span class="mode-text"><b>Aventura</b><small>Sube tu nivel ganando batallas</small><span class="mode-progress-badge" id="advLevel"></span></span>
    </button>
    <button type="button" class="mode-card tono-rosa" id="duelCard">
      <span class="new-pill">En pareja</span>
      <span class="icon" aria-hidden="true">🤝</span>
      <span class="mode-text"><b>Contra un compañero</b><small>Colocad vuestras flotas, intercambiad códigos y disparad en voz alta</small><span class="mode-progress-badge">2 jugadores</span></span>
    </button>
    <button type="button" class="mode-card tono-azul" data-min="0">
      <span class="new-pill">Batalla</span>
      <span class="icon" aria-hidden="true"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20h16M4 20V4"/><circle cx="10" cy="14" r="2" fill="#fbbf24" stroke="none"/><circle cx="16" cy="8" r="2" fill="#38bdf8" stroke="none"/></svg></span>
      <span class="mode-text"><b>Plano de 0 a 10</b><small>Solo coordenadas positivas en el primer cuadrante. Ideal para empezar a jugar</small><span class="mode-progress-badge">0 ≤ x, y ≤ 10</span></span>
    </button>
    <button type="button" class="mode-card tono-ambar" data-min="-5" data-max="5">
      <span class="new-pill">Como en papel</span>
      <span class="icon" aria-hidden="true"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M12 3v18M3 12h18"/><circle cx="16.5" cy="7.5" r="1.8" fill="#fbbf24" stroke="none"/><circle cx="7.5" cy="16.5" r="1.8" fill="#38bdf8" stroke="none"/></svg></span>
      <span class="mode-text"><b>Plano de −5 a 5</b><small>Cuatro cuadrantes, con puntos más grandes</small><span class="mode-progress-badge">−5 ≤ x, y ≤ 5</span></span>
    </button>
    <button type="button" class="mode-card tono-violeta" data-min="-10">
      <span class="new-pill">4 cuadrantes</span>
      <span class="icon" aria-hidden="true"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v18M3 12h18"/><circle cx="7" cy="7" r="1.8" fill="#fbbf24" stroke="none"/><circle cx="17" cy="16" r="1.8" fill="#f43f5e" stroke="none"/><circle cx="8" cy="17" r="1.8" fill="#38bdf8" stroke="none"/></svg></span>
      <span class="mode-text"><b>Plano de −10 a 10</b><small>Cuatro cuadrantes completos con números positivos y negativos</small><span class="mode-progress-badge">−10 ≤ x, y ≤ 10</span></span>
    </button>
  </div>

  <div class="duel-box hide" id="duelBox">
    <button type="button" id="duelBack">← Volver</button>
    <div class="duel-head">
      <h2>Contra un compañero</h2>
      <p>Dos cuadrículas, dos flotas y una sola batalla</p>
    </div>
    <div class="duel-player">
      <div class="duel-self-line" id="duelOwnIdentity"></div>
      <button type="button" class="duel-edit-profile" id="duelEditProfile">Cambiar nombre o mascota</button>
    </div>
    <ol class="duel-steps">
      <li><span><b>Elegid el mismo modo</b> y colocad cada uno vuestros barcos</span></li>
      <li><span><b>Intercambiad los códigos</b> de 4 caracteres</span></li>
      <li><span><b>Decid los disparos en voz alta</b> y marcadlos en la pantalla</span></li>
    </ol>
    <div class="duel-action">
      <label for="placedPlane">Plano</label>
      <select id="placedPlane"><option value="0,10">De 0 a 10</option><option value="-5,5">De −5 a 5</option><option value="-10,10">De −10 a 10</option></select>
      <button type="button" class="primary" id="placedStart">Colocar mis barcos</button>
    </div>
    <p id="duelError" aria-live="polite"></p>
  </div>
  <div class="free-level"><label>Máquina en los planos libres
    <select id="freeSkill"><option value="0">Fácil</option><option value="0.5" selected>Normal</option><option value="1">Difícil</option></select></label></div>
  <div id="statsRow" class="stats-row" aria-label="Estadísticas guardadas"></div>
</section>

<section id="game" class="hide">
  <div id="learnRules" class="learn-rules hide" role="note">
    <b>📘 Recuerda las reglas</b>
    <p>Se escribe (x, y): primero la horizontal y después la vertical. Los barcos van en horizontal o vertical y no pueden tocarse, ni en diagonal. Quien toca un barco vuelve a disparar hasta que falle</p>
  </div>
  <div class="topbar">
    <button id="back">← Menú</button>
    <div class="topbar-right">
      <span class="quad-hint hide" id="quadHint"></span>
      <button type="button" id="guideBtn" class="toggle-btn hide">Cuadrantes</button>
      <button type="button" id="saveBtn" class="toggle-btn hide">💾 Guardar partida</button>
      <button type="button" id="soundBtn" class="toggle-btn on">Sonido</button>
      <button type="button" id="duelUndo" class="hide">Deshacer disparo</button>
      <span class="mode-tag" id="modeTag"></span>
    </div>
  </div>

  <div id="learnBar" class="learn-bar hide">
    <div class="learn-top">
      <span id="learnStep">Barco 1 / 10</span>
      <span id="learnScore">Aciertos a la 1.ª: 0</span>
    </div>
    <div class="learn-progress"><i id="learnFill" style="width:0%"></i></div>
    <div class="learn-mission" id="learnMission"></div>
    <div class="learn-quiz hide" id="learnQuiz"></div>
  </div>

  <div id="versus"></div>
  <div id="duelInfo" class="hide" aria-live="polite"></div>
  <div id="status" aria-live="polite"></div>

  <div id="summaryCard" class="summary-card hide"></div>

  <div class="bar" id="setup">
    <button id="undo" disabled>Deshacer</button>
    <button id="autofill">Completar al azar</button>
    <button id="rand">Todo al azar</button>
    <button id="clear">Vaciar</button>
    <button id="start" class="primary">Empezar la batalla</button>
    <details class="howto"><summary>❓ Cómo se juega</summary>
      <p>Los barcos van en horizontal o vertical y no pueden tocarse, ni en diagonal.</p>
      <p>Para mover un barco puesto, arrástralo. Para girarlo, tócalo: gira en sentido horario. Para quitar el último, usa «Deshacer».</p>
      <p>Cada punto es (x, y): primero la horizontal. Quien toca un barco vuelve a disparar.</p>
    </details>
  </div>

  <div id="duelPopup" class="hide" role="dialog" aria-modal="true" aria-labelledby="popTitle">
    <div class="pop"><div class="emoji" id="popEmoji"></div><h2 id="popTitle"></h2><p id="popText"></p>
      <button type="button" class="primary" id="popAgain">Revancha</button><button type="button" id="popClose">Ver los planos</button><button type="button" id="popDiploma">Ver diploma</button><button type="button" id="popMenu">Volver al menú</button></div>
  </div>
  <div id="codeBox" class="duel-box hide" role="region" aria-label="Código de duelo"><div class="box">
    <h2>Tu código</h2><div id="myCode"></div><p>Díselo a tu compañero y escribe el suyo</p>
    <div class="bar"><input id="rivalCode" maxlength="4" placeholder="Su código" aria-label="Código del compañero" autocomplete="off">
    <button type="button" class="primary" id="rivalGo">Empezar duelo</button></div>
    <p id="codeError" aria-live="polite"></p><button type="button" id="codeCancel">Cancelar</button>
  </div></div>
  <form class="bar" id="fire">
    <input id="coord" placeholder="(x, y)" aria-label="Coordenadas (x, y)" autocomplete="off">
    <button id="send" class="primary">Disparar</button>
  </form>
  <div id="kbdHint" class="kbd-hint hide">
    Teclado: <kbd>↑</kbd><kbd>↓</kbd><kbd>←</kbd><kbd>→</kbd> mover mira · <kbd>Enter</kbd> disparar · en colocación: clic en un barco para girarlo · arrástralo para moverlo · Mayús + clic para quitarlo
  </div>

  <div class="stage-wrap is-setup" id="stageWrap">
    <aside class="ship-dock hide" id="dockWrap" aria-label="Bandeja de barcos">
      <h3>Tus barcos</h3>
      <p>Arrastra un barco a <b>Tu flota</b>, o tócalo y después toca el plano</p>
      <p>Una vez puesto, <b>un clic lo gira</b> ↻ y arrastrándolo se mueve</p>
      <div id="dockShips"></div>
    </aside>

    <aside class="side-feed hide" id="leftFeed" aria-label="Tus disparos">
      <h3 id="leftFeedTitle">Tus disparos <span id="leftFeedCount">0</span></h3>
      <div class="feed-list" id="leftFeedList"></div>
    </aside>

    <div class="row">
      <div class="panel" id="enemyPanel">
        <div class="panel-head">
          <h2><span class="turn-dot"></span><span id="enemyTitle">Flota enemiga</span></h2>
          <span class="fleet-count" id="enemyCount"></span>
        </div>
        <div class="fleet-bar" id="enemyFleetBar"></div>
        <svg id="enemy" viewBox="0 0 460 460"></svg>
      </div>

      <div class="panel" id="minePanel">
        <div class="panel-head">
          <h2><span class="turn-dot"></span>Tu flota</h2>
          <span class="fleet-count" id="mineCount"></span>
        </div>
        <div class="fleet-bar" id="mineFleetBar"></div>
        <svg id="mine" viewBox="0 0 460 460"></svg>
      </div>
    </div>

    <aside class="side-feed hide" id="rightFeed" aria-label="Disparos del rival">
      <h3 id="rightFeedTitle">Disparos del rival <span id="rightFeedCount">0</span></h3>
      <div class="feed-list" id="rightFeedList"></div>
    </aside>
  </div>


</section>

<script>
const $=id=>document.getElementById(id);
const CLASSIC_FLEET=[4,3,3,2,2,2,1,1,1,1];
// En −10 a 10 no hay barcos de 1 punto: en 441 puntos cuesta demasiado encontrarlos
const BIG_FLEET=[5,4,4,3,3,3,2,2,2,2];
let FLEET=CLASSIC_FLEET;
const fleetRows=()=>[...new Set(FLEET)].map(n=>FLEET.filter(x=>x===n));
let MAX=10,readySign='';
const STATS_KEY='barquitos_cartesianos_stats_v1';
const PREFS_KEY='barquitos_cartesianos_prefs_v1';

// Los 10 pasos del Modo Aprendizaje: qué se practica en cada uno.
// zone = signos de (x, y). Dentro de su zona, el sitio exacto se sortea en cada partida
const LEARN_PLAN=[
  {min:0,   zone:[1,1],   len:1, hint:'Nivel 1 · Primer cuadrante: apunta al barco en (x, y)'},
  {min:0,   zone:[1,1],   len:2, hint:'Nivel 2 · Primer cuadrante: dispara a una casilla del barco'},
  {min:0,   zone:[0,1],   len:1, hint:'Nivel 3 · Sobre el eje Y: ¿cuánto vale x cuando estás en el eje vertical?'},
  {min:0,   zone:[1,0],   len:1, hint:'Nivel 4 · Sobre el eje X: ¿cuánto vale y cuando estás en el eje horizontal?'},
  {min:0,   zone:[0,0],   len:1, hint:'Nivel 5 · El origen: el punto donde se cruzan ambos ejes'},
  {min:-10, zone:[-1,1],  len:2, hint:'Nivel 6 · Cuadrante II (−, +): x negativa, y positiva'},
  {min:-10, zone:[1,-1],  len:2, hint:'Nivel 7 · Cuadrante IV (+, −): x positiva, y negativa'},
  {min:-10, zone:[-1,-1], len:2, hint:'Nivel 8 · Cuadrante III (−, −): ambas coordenadas negativas'},
  {min:-10, zone:[0,-1],  len:1, hint:'Nivel 9 · Eje Y negativo: lee con cuidado el signo'},
  {min:-10, zone:[-1,1],  len:1, from:7, hint:'Nivel 10 · Reto final: barco cerca de la esquina del cuadrante II'},
];

let MIN=0,mine=[],enemy=[],myShots=new Set(),cpuShots=new Set(),phase='setup',busy=false,timer;
let hoverCell=null,aiTargets=[],aiHits=[],lastMyShot=null,lastCpuShot=null,historyStack=[];
let aiLevel='veteran',soundOn=true,guideOn=false,audioCtx=null;
let cursorCell={x:0,y:0};
let typingGuide=null;
let learnSteps=[],learnIdx=0,learnAttempts=0,learnFirstTry=0,learnFirstFlag=true,learnHitCells=new Set(),learnDone=false;
let learnFails=0,dragLen=null,shipDrag=null,turnFail=null,turnFailTimer=null,suppressBoardClick=false,learnGhost=null,learnGhostTimer=null,learnRun=0;
let sideFeeds={mine:[],enemy:[]};
let cpuAnswered=false; // la máquina ya ha contestado a tu último disparo

const key=(x,y)=>x+','+y;
const fmt=n=>String(n).replace('-','−');
const pt=(x,y)=>`(${fmt(x)}, ${fmt(y)})`;
const inside=(x,y)=>x>=MIN&&x<=MAX&&y>=MIN&&y<=MAX;
const px=x=>30+(x-MIN)*400/(MAX-MIN), py=y=>430-(y-MIN)*400/(MAX-MIN);
const rnd=()=>MIN+Math.floor(Math.random()*(MAX-MIN+1));

/* --- AUDIO WEB AUDIO --- */
function getCtx(){
  if(!audioCtx){
    const C=window.AudioContext||window.webkitAudioContext;
    if(C)audioCtx=new C();
  }
  return audioCtx;
}
function playTone(freq,dur,type='sine',vol=0.08,slide=null){
  if(!soundOn)return;
  const ctx=getCtx(); if(!ctx)return;
  if(ctx.state==='suspended')ctx.resume();
  const o=ctx.createOscillator(),g=ctx.createGain();
  o.type=type; o.frequency.setValueAtTime(freq,ctx.currentTime);
  if(slide)o.frequency.exponentialRampToValueAtTime(slide,ctx.currentTime+dur);
  g.gain.setValueAtTime(vol,ctx.currentTime);
  g.gain.exponentialRampToValueAtTime(0.0001,ctx.currentTime+dur);
  o.connect(g); g.connect(ctx.destination);
  o.start(); o.stop(ctx.currentTime+dur);
}
function sfxWater(){playTone(260,0.16,'sine',0.06,150);}
function sfxHit(){playTone(420,0.14,'triangle',0.09,180);}
function sfxSunk(){playTone(520,0.12,'sawtooth',0.07,260);setTimeout(()=>playTone(300,0.22,'triangle',0.08,140),110);}
function sfxWin(){[523,659,784,1047].forEach((f,i)=>setTimeout(()=>playTone(f,0.18,'triangle',0.08),i*100));}
function sfxLose(){[392,330,262].forEach((f,i)=>setTimeout(()=>playTone(f,0.22,'sawtooth',0.06),i*130));}

/* --- ESTADÍSTICAS LOCALSTORAGE --- */
function loadStats(){
  try{
    const raw=localStorage.getItem(STATS_KEY);
    if(raw){const st=JSON.parse(raw);if(!st.mid)st.mid={played:0,won:0,streak:0};return st;}
  }catch(_){}
  return {pos:{played:0,won:0,streak:0},neg:{played:0,won:0,streak:0},mid:{played:0,won:0,streak:0},learn:{best:0,done:0}};
}
function saveStats(st){
  try{localStorage.setItem(STATS_KEY,JSON.stringify(st));}catch(_){}
}
function recordResult(won){
  const st=loadStats();
  const bucket=MIN===-5?st.mid:(MIN<0?st.neg:st.pos);
  bucket.played++;
  if(won){bucket.won++;bucket.streak++;}
  else{bucket.streak=0;}
  saveStats(st);
  renderStatsMenu();
}
function recordLearnResult(score){
  const st=loadStats();
  if(!st.learn)st.learn={best:0,done:0};
  st.learn.done++;
  if(score>st.learn.best)st.learn.best=score;
  saveStats(st);
  renderStatsMenu();
}
function loadPrefs(){
  try{
    const raw=localStorage.getItem(PREFS_KEY);
    if(raw){
      const p=JSON.parse(raw);
      if(typeof p.soundOn==='boolean')soundOn=p.soundOn;
    }
  }catch(_){}
}
function savePrefs(){
  try{localStorage.setItem(PREFS_KEY,JSON.stringify({aiLevel,guideOn,soundOn}));}catch(_){}
}
function renderStatsMenu(){
  const st=loadStats();
  const items=[];
  if(st.learn&&st.learn.done)items.push(`<span class="stat-pill">Aprendizaje: mejor <b>${st.learn.best}/10</b></span>`);
  if(st.pos.played)items.push(`<span class="stat-pill">0–10: <b>${st.pos.won}/${st.pos.played}</b> victor. · racha ${st.pos.streak}</span>`);
  if(st.mid.played)items.push(`<span class="stat-pill">−5–5: <b>${st.mid.won}/${st.mid.played}</b> victor. · racha ${st.mid.streak}</span>`);
  if(st.neg.played)items.push(`<span class="stat-pill">−10–10: <b>${st.neg.won}/${st.neg.played}</b> victor. · racha ${st.neg.streak}</span>`);
  if(items.length)items.push(`<button type="button" class="reset-stats-btn" id="resetStatsBtn" title="Borrar estadísticas guardadas">Reiniciar stats</button>`);
  $('statsRow').innerHTML=items.join('');
  const rb=$('resetStatsBtn');
  if(rb)rb.onclick=()=>{
    try{localStorage.removeItem(STATS_KEY);}catch(_){}
    renderStatsMenu();
  };
}

/* --- PREFERENCIAS EN PARTIDA --- */
function syncPrefButtons(){
  $('guideBtn').classList.toggle('on',guideOn);
  $('soundBtn').classList.toggle('on',soundOn);
  $('quadHint').classList.toggle('hide',!guideOn);
}
$('guideBtn').onclick=()=>{guideOn=!guideOn;savePrefs();syncPrefButtons();updateQuadHint();};
$('soundBtn').onclick=()=>{soundOn=!soundOn;savePrefs();syncPrefButtons();};

function quadrantLabel(x,y){
  if(x===0&&y===0)return 'Origen (0, 0)';
  if(x===0)return 'Eje Y';
  if(y===0)return 'Eje X';
  if(x>0&&y>0)return 'Cuadrante I (+, +)';
  if(x<0&&y>0)return 'Cuadrante II (−, +)';
  if(x<0&&y<0)return 'Cuadrante III (−, −)';
  return 'Cuadrante IV (+, −)';
}
function updateQuadHint(){
  if(!guideOn)return;
  const active=typingGuide&&(typingGuide.x!==null||typingGuide.y!==null)
    ?{x:typingGuide.x??0,y:typingGuide.y??0}
    :((phase==='battle'&&!hoverCell)?cursorCell:hoverCell);
  if(active&&inside(active.x,active.y)){
    $('quadHint').textContent=`${pt(active.x,active.y)} · ${quadrantLabel(active.x,active.y)}`;
  }else{
    $('quadHint').textContent='Pasa por el plano para ver el cuadrante';
  }
}

/* --- PARSEO PARCIAL MIENTRAS SE ESCRIBE --- */
function parseTypingGuide(raw){
  const s=raw.trim().replace(/−/g,'-').replace(/[()]/g,'');
  if(!s)return null;
  const parts=s.split(/\s*[,; ]\s*/).filter(Boolean);
  const numRe=/^-?\d+$/;
  let x=null,y=null;
  if(parts.length>=1&&numRe.test(parts[0])){
    const candX=Number(parts[0]);
    if(candX>=MIN&&candX<=MAX)x=candX;
  }
  if(parts.length>=2&&numRe.test(parts[1])){
    const candY=Number(parts[1]);
    if(candY>=MIN&&candY<=MAX)y=candY;
  }
  if(x===null&&y===null)return null;
  return {x,y};
}

/* --- FLOTA Y REGLAS --- */
function remainingSizes(fleet){
  const left=[...FLEET];
  for(const s of fleet){
    const idx=left.indexOf(s.length);
    if(idx!==-1)left.splice(idx,1);
  }
  return left;
}
function makeShip(fleet,x,y,len,hor){
  const cells=[...Array(len)].map((_,i)=>hor?[x+i,y]:[x,y+i]);
  const ok=cells.every(([a,b])=>inside(a,b)&&!fleet.some(s=>s.some(([c,d])=>Math.abs(a-c)<2&&Math.abs(b-d)<2)));
  return ok?cells:null;
}
// Barco nuevo que pasa por (x, y): en horizontal si cabe, deslizándolo lo justo; si no, en vertical
function newShipAt(x,y,len){
  for(const hor of [true,false])for(let i=0;i<len;i++){
    const ship=hor?makeShip(mine,x-i,y,len,true):makeShip(mine,x,y-i,len,false);
    if(ship)return ship;
  }
  return null;
}
function fillFleet(baseFleet=[]){
  const sizes=remainingSizes(baseFleet);
  if(!sizes.length)return baseFleet.map(s=>s.map(c=>[...c]));
  for(let attempt=0;attempt<60;attempt++){
    const fleet=baseFleet.map(s=>s.map(c=>[...c]));
    let okAll=true;
    for(const len of sizes){
      let placed=null;
      for(let tries=0;tries<260;tries++){
        const cand=makeShip(fleet,rnd(),rnd(),len,Math.random()<.5);
        if(cand){placed=cand;break;}
      }
      if(!placed){okAll=false;break;}
      fleet.push(placed);
    }
    if(okAll)return fleet;
  }
  return null;
}
function randomFleet(){return fillFleet([])||[];}

const shipAt=(fleet,x,y)=>fleet.find(s=>s.some(([a,b])=>a===x&&b===y));
const sunk=(s,shots)=>s.every(([a,b])=>shots.has(key(a,b)));
const allSunk=(fleet,shots)=>fleet.every(s=>sunk(s,shots));

function pushHistory(){
  historyStack.push(mine.map(s=>s.map(c=>[...c])));
  if(historyStack.length>20)historyStack.shift();
}
// Gira el barco 90° en sentido horario alrededor del punto tocado. Si así no cabe, lo desliza
// lo justo para que quepa girado; si tampoco, prueba alrededor de los demás puntos del barco.
function rotateShipAt(ship,x,y){
  const n=ship.length,others=mine.filter(s=>s!==ship),isHor=ship[0][1]===ship[1][1];
  const pivots=[...ship].sort(([a,b],[c,d])=>Math.abs(a-x)+Math.abs(b-y)-Math.abs(c-x)-Math.abs(d-y));
  let fail=null;
  for(const [cx,cy] of pivots){
    const before=isHor?cx-ship[0][0]:cy-ship[0][1];   // puntos del barco antes del pivote
    const ideal=isHor?cy-(n-1-before):cx-before;      // inicio exacto del giro horario
    const free=isHor?cy:cx;
    const starts=[...Array(n)].map((_,i)=>free-i).sort((a,b)=>Math.abs(a-ideal)-Math.abs(b-ideal));
    for(const start of starts){
      const [sx,sy]=isHor?[cx,start]:[start,cy];
      const turned=makeShip(others,sx,sy,n,!isHor);
      if(turned){
        pushHistory();mine[mine.indexOf(ship)]=turned;
        return {ship:turned,pivot:[cx,cy]};
      }
      const cells=makeShip([],sx,sy,n,!isHor);
      if(cells&&!fail)fail={cells,blockers:others.filter(s=>s.some(([a,b])=>cells.some(([c,d])=>Math.abs(a-c)<2&&Math.abs(b-d)<2)))};
    }
  }
  return {fail};
}
function clearTurnFail(){clearTimeout(turnFailTimer);turnFail=null;}
function turnShip(ship,x,y){
  if(ship.length===1)return say('Un barco de 1 punto no hace falta girarlo.');
  const done=rotateShipAt(ship,x,y);
  if(done.fail){
    turnFail=done.fail;render();
    turnFailTimer=setTimeout(()=>{turnFail=null;if(phase==='setup')render();},2600);
    return say(`No puede girar: tocaría ${done.fail.blockers.length>1?'los barcos marcados':'el barco marcado'} en rojo. Arrástralo a otro sitio.`);
  }
  render();
  const line=$('mine').querySelector(`[data-ship="${mine.indexOf(done.ship)}"]`);
  if(line?.animate&&!matchMedia('(prefers-reduced-motion:reduce)').matches){
    line.style.transformOrigin=`${px(done.pivot[0])}px ${py(done.pivot[1])}px`;
    line.animate([{transform:'rotate(-90deg)'},{transform:'none'}],{duration:220,easing:'ease-out'});
  }
}

function buildVisualFleetBar(fleet,shots,isEnemy){
  const rows=fleetRows();
  const byLen={5:[],4:[],3:[],2:[],1:[]};
  for(const s of fleet)byLen[s.length].push(s);
  return `<div class="fleet-mini">`+rows.map(r=>`<div class="fleet-mini-row">`+r.map(len=>{
    const s=byLen[len].shift();
    if(!s)return `<span class="mini-ship ${isEnemy?'enemy':''}" style="opacity:.25">${Array.from({length:len},()=>'<i></i>').join('')}</span>`;
    const isSunk=sunk(s,shots);
    const hits=s.filter(([a,b])=>shots.has(key(a,b))).length;
    const isHit=hits>0&&!isSunk;
    const cls=`mini-ship ${isEnemy?'enemy':''} ${isSunk?'sunk':(isHit?'hit':'')}`;
    const dots=s.map((_,i)=>{
      const damaged=isSunk||(isHit&&(isEnemy?(i<hits):shots.has(key(s[i][0],s[i][1]))));
      return `<i class="${damaged?'dmg':''}"></i>`;
    }).join('');
    return `<span class="${cls}" title="${isSunk?'Hundido':(isHit?'Tocado':'Intacto')}">${dots}</span>`;
  }).join('')+`</div>`).join('')+`</div>`;
}

/* --- LATERALES VISUALES DE DISPAROS --- */
function pushSideFeed(side,who,x,y,res){
  const cls=res==='tocado y hundido'?'badge-sunk':(res==='tocado'?'badge-hit':'badge-water');
  const tag=res==='tocado y hundido'?'Hundido':(res==='tocado'?'Tocado':'Agua');
  const num=sideFeeds[side].length+1;
  sideFeeds[side].unshift({num,who,coord:pt(x,y),tag,cls});
  renderSideFeeds();
}
function renderSideFeeds(){
  const show=(phase==='battle'||(phase==='end'&&!learnDone))&&phase!=='learn';
  $('leftFeed').classList.toggle('hide',!show);
  $('rightFeed').classList.toggle('hide',!show);
  if(!show)return;
  const myTurn=phase==='battle'&&(duel?turn===me:!busy);
  const enemyTurn=phase==='battle'&&(duel?turn!==me:busy);
  $('leftFeed').classList.toggle('active-feed',myTurn);
  $('rightFeed').classList.toggle('active-enemy-feed',enemyTurn);
  $('leftFeedTitle').innerHTML=`<span>${profile.avatar} Tus disparos</span> <span id="leftFeedCount">${sideFeeds.mine.length}</span>`;
  $('rightFeedTitle').innerHTML=`<span>${duel?`${rivalAvatar} ${esc(rivalName||'Compañero')}`:'🤖 Máquina'}</span> <span id="rightFeedCount">${sideFeeds.enemy.length}</span>`;
  const paint=(elId,arr)=>{
    $(elId).innerHTML=arr.length
      ?arr.map(i=>`<div class="feed-item"><span class="feed-left"><span class="feed-num">#${i.num}</span><b>${i.coord}</b></span><span class="badge ${i.cls}">${i.tag}</span></div>`).join('')
      :'<div class="feed-empty">Sin disparos aún</div>';
  };
  paint('leftFeedList',sideFeeds.mine);
  paint('rightFeedList',sideFeeds.enemy);
}

const dockShip=len=>{
  const w=len*30;
  return `<svg viewBox="0 0 ${w} 30" style="width:${w}px;height:30px">${shipDots([...Array(len)].map((_,i)=>[15+i*30,15]),'#22c55e',8.5)}</svg>`;
};
function renderDock(){
  const wrap=$('dockWrap'),box=$('dockShips');
  if(!wrap||!box)return;
  wrap.classList.toggle('hide',phase!=='setup');
  const stage=$('stageWrap');
  if(stage){
    stage.classList.toggle('is-setup',phase==='setup');
    stage.classList.toggle('is-learn',phase==='learn'||(phase==='end'&&learnDone));
  }
  if(phase!=='setup')return;
  const rem=remainingSizes(mine);
  const pool=[...rem];
  const rows=fleetRows();
  box.innerHTML=rows.map(r=>`<div class="dock-row">`+r.map(len=>{
    const idx=pool.indexOf(len);
    const avail=idx!==-1;
    if(avail)pool.splice(idx,1);
    const sel=avail&&dragLen===len;
    const stateCls=!avail?'placed':(sel?'picking':'');
    return `<div class="dock-ship w${len} ${stateCls}"
      draggable="${avail}" data-len="${len}" role="img" aria-label="Barco de ${len} punto${len>1?'s':''}" title="Arrastra al tablero o clic para seleccionar">${dockShip(len)}</div>`;
  }).join('')+`</div>`).join('');
  box.querySelectorAll('.dock-ship:not(.placed)').forEach(el=>{
    el.addEventListener('dragstart',e=>{
      dragLen=+el.dataset.len;
      e.dataTransfer.setData('text/plain',el.dataset.len);
      e.dataTransfer.effectAllowed='copy';
      const img=new Image();
      img.src='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7';
      e.dataTransfer.setDragImage(img,0,0);
      setTimeout(()=>renderDock(),0);
    });
    el.addEventListener('dragend',()=>{dragLen=null;hoverCell=null;renderDock();render();});
    el.addEventListener('click',()=>{
      const len=+el.dataset.len;
      dragLen=(dragLen===len)?null:len;
      renderDock();
      if(dragLen)say(`Barco de ${len} tomado: haz clic en tu tablero para colocarlo.`);
    });
  });
}
function renderFleetCounters(){
  if(phase==='learn'){
    $('enemyCount').textContent=`Barco ${Math.min(learnIdx+1,learnSteps.length)}/${learnSteps.length}`;
    $('enemyFleetBar').innerHTML='';
    return;
  }
  if(phase==='setup'){
    $('mineCount').textContent=`${mine.length}/${FLEET.length} colocados`;
    $('mineFleetBar').innerHTML='';
  }else{
    const mineAlive=mine.filter(s=>!sunk(s,cpuShots)).length;
    const enemyAlive=enemy.filter(s=>!sunk(s,myShots)).length;
    $('mineCount').textContent=`${mineAlive}/${FLEET.length} a flote`;
    $('enemyCount').textContent=`${enemyAlive}/${FLEET.length} a flote`;
    $('mineFleetBar').innerHTML=buildVisualFleetBar(mine,cpuShots,false);
    $('enemyFleetBar').innerHTML=buildVisualFleetBar(enemy,myShots,true);
  }
  renderDock();
  renderSideFeeds();
}

function updatePanelHighlights(){
  const ep=$('enemyPanel'),mp=$('minePanel');
  ep.classList.remove('active-enemy','active-learn','dim','waiting');
  mp.classList.remove('waiting');
  renderDuelInfo();
  renderVersus();
  if(duel&&phase==='battle'){
    mp.classList.remove('active-mine','dim');
    (turn===me?ep:mp).classList.add('waiting');
    (turn===me?mp:ep).classList.add('dim');
    return;
  }
  mp.classList.remove('active-mine','dim');
  if(phase==='learn'){
    ep.classList.add('active-learn');
  }else if(phase==='setup'){
    mp.classList.add('active-mine');
  }else if(phase==='battle'){
    if(busy){
      mp.classList.add('active-mine');
      ep.classList.add('dim');
    }else{
      ep.classList.add('active-enemy');
      mp.classList.add('dim');
    }
  }
}
function flashPanel(panelId,isHit){
  const el=$(panelId);
  el.classList.remove('flash-hit','flash-water');
  void el.offsetWidth;
  el.classList.add(isHit?'flash-hit':'flash-water');
}

/* --- NÚMEROS DE LOS EJES --- */
// Algo mayores que el resto de rótulos; a más de 5 del eje, un disparo en x = −1 taparía el signo menos
const AXIS_FONT=12,AXIS_X_BASE=14,AXIS_Y_GAP=5;
function axisNumbers(v){
  const f=AXIS_FONT;
  return `<g fill="#e2e8f0" font-size="${f}" stroke="#0d1322" stroke-width="3" paint-order="stroke">
      <text x="${px(v)}" y="${py(0)+AXIS_X_BASE}" text-anchor="middle">${fmt(v)}</text>
      ${v?`<text x="${px(0)-AXIS_Y_GAP}" y="${py(v)+f*.35}" text-anchor="end">${fmt(v)}</text>`:''}</g>`;
}
// Recuadro que resalta un número del eje; tapa el número normal que tiene debajo
function axisTag(axis,v,color,line){
  const f=AXIS_FONT,w=Math.max(f+6,fmt(v).length*f*.62+6),hh=f+4;
  const cx=axis==='x'?px(v):px(0)-AXIS_Y_GAP/2-w/2;
  const base=axis==='x'?py(0)+AXIS_X_BASE:py(v)+f*.35;
  return `<rect x="${cx-w/2}" y="${base-f*.35-hh/2}" width="${w}" height="${hh}" rx="4" fill="#0f172a" stroke="${color}" stroke-width="${line}" pointer-events="none"/>
      <text x="${cx}" y="${base}" fill="${color}" font-size="${f}" text-anchor="middle" pointer-events="none">${fmt(v)}</text>`;
}

/* --- GUÍAS A EJES, PREVIEW DE ESCRITURA Y ETIQUETA (x, y) --- */
function drawGuides(x,y,color='#38bdf8'){
  const cx=px(x),cy=py(y),ox=px(0),oy=py(0);
  let g='';
  g+=`<path d="M${cx} ${cy}V${oy}M${cx} ${cy}H${ox}" stroke="${color}" stroke-width="1.3" stroke-dasharray="4 4" opacity=".75" pointer-events="none"/>`;
  g+=axisTag('x',x,color,1);
  if(y!==0)g+=axisTag('y',y,color,1);
  const tx=cx+10>385?cx-64:cx+10;
  const ty=cy-24<22?cy+12:cy-24;
  g+=`<rect x="${tx}" y="${ty}" width="56" height="17" rx="5" fill="#0f172a" fill-opacity=".94" stroke="${color}" stroke-width="1.1" pointer-events="none"/>
      <text x="${tx+28}" y="${ty+12}" fill="#f8fafc" font-size="9.5" text-anchor="middle" pointer-events="none">${pt(x,y)}</text>`;
  return g;
}

function drawTypingPreview(guide,color='#fbbf24'){
  if(!guide)return '';
  const ox=px(0),oy=py(0);
  const hasX=guide.x!==null&&guide.x>=MIN&&guide.x<=MAX;
  const hasY=guide.y!==null&&guide.y>=MIN&&guide.y<=MAX;
  let g='';
  if(hasX&&!hasY){
    const cx=px(guide.x);
    g+=`<line x1="${cx}" y1="30" x2="${cx}" y2="430" stroke="${color}" stroke-width="2" stroke-dasharray="6 4" opacity=".8" pointer-events="none"/>`;
    g+=axisTag('x',guide.x,color,1.4);
  }
  if(hasY&&!hasX){
    const cy=py(guide.y);
    g+=`<line x1="30" y1="${cy}" x2="430" y2="${cy}" stroke="${color}" stroke-width="2" stroke-dasharray="6 4" opacity=".8" pointer-events="none"/>`;
    if(guide.y!==0)g+=axisTag('y',guide.y,color,1.4);
  }
  if(hasX&&hasY){
    const cx=px(guide.x),cy=py(guide.y);
    g+=`<path d="M${cx} ${cy}V${oy}M${cx} ${cy}H${ox}" stroke="${color}" stroke-width="2" stroke-dasharray="5 4" opacity=".88" pointer-events="none"/>`;
    g+=axisTag('x',guide.x,color,1.4);
    if(guide.y!==0)g+=axisTag('y',guide.y,color,1.4);
    g+=`<circle cx="${cx}" cy="${cy}" r="11" fill="${color}" fill-opacity=".22" stroke="${color}" stroke-width="2.4" pointer-events="none"/>`;
    const tx=cx+12>380?cx-68:cx+12;
    const ty=cy-26<22?cy+12:cy-26;
    g+=`<rect x="${tx}" y="${ty}" width="58" height="18" rx="5" fill="#0f172a" stroke="${color}" stroke-width="1.3" pointer-events="none"/>
        <text x="${tx+29}" y="${ty+13}" fill="#fef08a" font-size="9.5" text-anchor="middle" pointer-events="none">${pt(guide.x,guide.y)}</text>`;
  }
  return g;
}

function learnShipCells(step){
  return [...Array(step.len)].map((_,i)=>step.hor?[step.x+i,step.y]:[step.x,step.y+i]);
}
// Sortea los 10 barcos. No repite puntos en la partida ni el sitio que cada paso tuvo en la anterior
function newLearnSteps(previous=[]){
  const used=new Set();
  return LEARN_PLAN.map((plan,i)=>{
    const [sx,sy]=plan.zone,from=plan.from||1;
    if(!sx&&!sy)return {...plan,x:0,y:0,hor:true};
    const before=new Set(previous[i]?learnShipCells(previous[i]).map(c=>c.join()):[]);
    const options=[];
    for(let a=from;a<=10;a++)for(let b=from;b<=10;b++)for(const hor of plan.len>1?[true,false]:[true]){
      const step={...plan,x:sx*a,y:sy*b,hor};
      // Con |x| = |y| no se notaría si el alumno cambia la x por la y
      if(learnShipCells(step).every(([x,y])=>Math.sign(x)===sx&&Math.sign(y)===sy&&Math.max(x,y)<=10
        &&Math.abs(x)!==Math.abs(y)&&!used.has(key(x,y))&&!before.has(key(x,y))))options.push(step);
    }
    const step=options[Math.floor(Math.random()*options.length)];
    learnShipCells(step).forEach(([x,y])=>used.add(key(x,y)));
    return step;
  });
}

const nextToSunk=(fleet,shots,x,y)=>!shipAt(fleet,x,y)&&fleet.some(s=>sunk(s,shots)&&s.some(([a,b])=>Math.abs(a-x)<2&&Math.abs(b-y)<2));
function waterMarks(fleet,shots){
  let g='';
  for(let x=MIN;x<=MAX;x++)for(let y=MIN;y<=MAX;y++)
    if(!shots.has(key(x,y))&&nextToSunk(fleet,shots,x,y))g+=`<circle class="around" cx="${px(x)}" cy="${py(y)}" r="3.5" fill="#60a5fa" opacity=".85" pointer-events="none"/>`;
  return g;
}
// Un barco se dibuja siempre igual: una línea con un punto en cada coordenada que ocupa.
// points: [x, y] ya en unidades del dibujo; size: radio de los puntos
function shipDots(points,color,size,opacity=1,attrs=''){
  const [a,b]=points[0],[c,d]=points[points.length-1];
  return `<g ${attrs} opacity="${opacity}" pointer-events="none"><line x1="${a}" y1="${b}" x2="${c}" y2="${d}" stroke="${color}" stroke-width="${size*1.15}" stroke-linecap="round" opacity=".5"/>`
    +points.map(([x,y])=>`<circle cx="${x}" cy="${y}" r="${size}" fill="${color}" stroke="#0d1322" stroke-width="1.5"/>`).join('')+`</g>`;
}
const boardShip=(cells,color,opacity,attrs)=>shipDots(cells.map(([x,y])=>[px(x),py(y)]),color,Math.min(8.5,150/(MAX-MIN)),opacity,attrs);
function draw(id,fleet,shots,show,hover,lastShot){
  let h='';
  for(let v=MIN;v<=MAX;v++){
    const axis=v===0?'#e2e8f0':'#334155',w=v===0?2.5:1;
    h+=`<path d="M${px(v)} 30V430M30 ${py(v)}H430" stroke="${axis}" stroke-width="${w}" fill="none"/>`;
    h+=axisNumbers(v);
  }
  h+=`<text x="442" y="${py(0)+4}" fill="#fbbf24">X</text><text x="${px(0)-4}" y="18" fill="#fbbf24">Y</text>`;

  for(const [i,s] of fleet.entries()){
    const down=sunk(s,shots);
    const touched=!down&&s.some(([a,b])=>shots.has(key(a,b)));
    if(!show&&!down)continue;
    const dragged=s===shipDrag?.ship&&shipDrag.moved;
    const col=down||(turnFail&&phase==='setup'&&turnFail.blockers.includes(s))?'#f43f5e':(touched?'#fb7185':'#22c55e');
    h+=boardShip(s,col,dragged?.25:1,`data-ship="${i}"${touched?' class="ship-hit-blink"':''}`);
  }

  if(id==='enemy'&&phase==='learn'&&learnIdx<learnSteps.length){
    const step=learnSteps[learnIdx];
    const cells=learnShipCells(step);
    const last=cells[cells.length-1];
    h+=`<line x1="${px(step.x)}" y1="${py(step.y)}" x2="${px(last[0])}" y2="${py(last[1])}" stroke="#2dd4bf" stroke-width="15" stroke-linecap="round" opacity=".38"/>`;
    for(const [cx,cy] of cells){
      const hit=learnHitCells.has(key(cx,cy));
      h+=`<circle cx="${px(cx)}" cy="${py(cy)}" r="9.5" fill="${hit?'#f43f5e':'#2dd4bf'}" fill-opacity="${hit?'.85':'.32'}" stroke="${hit?'#fff':'#5eead4'}" stroke-width="2.2"/>`;
    }
    if(learnGhost&&inside(learnGhost.x,learnGhost.y)){
      const gx=px(learnGhost.x),gy=py(learnGhost.y);
      const ox=px(0),oy=py(0);
      h+=`<path d="M${gx} ${gy}V${oy}M${gx} ${gy}H${ox}" stroke="#fbbf24" stroke-width="1.6" stroke-dasharray="4 4" opacity=".85" pointer-events="none"/>`;
      h+=`<circle cx="${gx}" cy="${gy}" r="8.5" fill="#fbbf24" fill-opacity=".24" stroke="#fbbf24" stroke-width="2" pointer-events="none"/>`;
      const tx=gx+10>385?gx-64:gx+10;
      const ty=gy-24<22?gy+12:gy-24;
      h+=`<rect x="${tx}" y="${ty}" width="56" height="17" rx="5" fill="#0f172a" stroke="#fbbf24" stroke-width="1.2" pointer-events="none"/>
          <text x="${tx+28}" y="${ty+12}" fill="#fde047" font-size="9.5" text-anchor="middle" pointer-events="none">${pt(learnGhost.x,learnGhost.y)}</text>`;
    }
  }

  if(id==='mine'&&phase==='setup'&&fleet.length){
    const excl=new Set();
    for(const s of fleet){
      for(const [sx,sy] of s){
        for(let dx=-1;dx<=1;dx++)for(let dy=-1;dy<=1;dy++){
          const nx=sx+dx,ny=sy+dy;
          if(inside(nx,ny)&&!shipAt(fleet,nx,ny))excl.add(key(nx,ny));
        }
      }
    }
    excl.forEach(k=>{
      const [ex,ey]=k.split(',').map(Number);
      h+=`<circle cx="${px(ex)}" cy="${py(ey)}" r="3.4" fill="#f43f5e" opacity=".32" pointer-events="none"/>`;
    });
  }

  if(id===(duel&&turn!==me?'mine':'enemy')&&(phase==='battle'||phase==='learn')&&!busy&&typingGuide){
    h+=drawTypingPreview(typingGuide,phase==='learn'?'#2dd4bf':'#fbbf24');
  }
  if(id==='mine'&&phase==='setup'&&turnFail){
    h+=boardShip(turnFail.cells,'#f43f5e',.45);
  }

  const activePoint=turnFail&&phase==='setup'?null:hover;
  if(activePoint&&inside(activePoint.x,activePoint.y)){
    const {x,y}=activePoint;
    if(id==='mine'&&phase==='setup'){
      if(shipDrag?.moved){
        const {cells,ok}=dragTarget();
        h+=boardShip(cells,ok?'#22c55e':'#f43f5e',ok?1:.6);
      }else{
      const existing=shipAt(mine,x,y);
      if(existing){
        h+=boardShip(existing,'#fbbf24',1);
      }else{
        const left=remainingSizes(mine);
        if(left.length){
          const len=(dragLen&&left.includes(dragLen))?dragLen:left[0];
          const valid=newShipAt(x,y,len);
          const cells=valid||[...Array(len)].map((_,i)=>[x+i,y]).filter(([a])=>a<=MAX);
          h+=boardShip(cells,valid?'#22c55e':'#f43f5e',.6);
        }
      }
      h+=drawGuides(x,y,'#fbbf24');
      }
    }else if(id===(duel&&turn!==me?'mine':'enemy')&&phase==='battle'&&!busy){
      // En el turno del rival se apunta su disparo en «Tu flota», con las mismas guías
      const already=shots.has(key(x,y));
      const stroke=already?'#94a3b8':'#38bdf8';
      h+=drawGuides(x,y,stroke);
      h+=`<circle cx="${px(x)}" cy="${py(y)}" r="11" fill="${stroke}" fill-opacity=".18" stroke="${stroke}" stroke-width="2.2" stroke-dasharray="${already?'3 3':'none'}"/>`;
      h+=`<path d="M${px(x)-15} ${py(y)}h30M${px(x)} ${py(y)-15}v30" stroke="${stroke}" stroke-width="1.2" opacity=".65"/>`;
    }else if(id==='enemy'&&phase==='learn'){
      h+=drawGuides(x,y,'#2dd4bf');
    }
  }

  for(const k of shots){
    const [x,y]=k.split(',').map(Number),hit=shipAt(fleet,x,y);
    const isBlinking=hit&&!sunk(hit,shots);
    h+=hit?`<circle${isBlinking?' class="cell-hit-blink"':''} cx="${px(x)}" cy="${py(y)}" r="7.2" fill="#f43f5e" stroke="#fff" stroke-width="1.6"/>`
          :`<path d="M${px(x)-4} ${py(y)-4}l8 8m0 -8l-8 8" stroke="#fbbf24" stroke-width="2.5"/>`;
  }

  if(lastShot&&inside(lastShot.x,lastShot.y)){
    const ringColor=shipAt(fleet,lastShot.x,lastShot.y)?'#f43f5e':'#fde047';
    h+=`<circle class="last-ring" cx="${px(lastShot.x)}" cy="${py(lastShot.y)}" r="11" fill="none" stroke="${ringColor}"/>`;
  }

  h+=waterMarks(fleet,shots);
  $(id).innerHTML=h;
}

function render(){
  const isLearn=phase==='learn';
  const setup=phase==='setup';
  draw('enemy',enemy,myShots,phase==='end',hoverCell?.board==='enemy'?hoverCell:null,lastMyShot);
  draw('mine',mine,cpuShots,true,hoverCell?.board==='mine'?hoverCell:null,lastCpuShot);
  renderSaveButton();
  renderFleetCounters();
  updatePanelHighlights();
  updateQuadHint();

  const aiName=adventure?`Aventura · nivel ${profile.level}`:'Juego libre';
  $('modeTag').textContent=duel?`Jugador ${me} · código ${duelCodeText}`:isLearn?`Aprendizaje · ${MIN<0?'−10 a 10':'0 a 10'}`:`${MIN<0?fmt(MIN)+' a '+MAX:'0 a 10'} · ${aiName}`;
  $('enemyTitle').textContent=isLearn?'Barco objetivo en el plano':'Flota enemiga';
  $('learnBar').classList.toggle('hide',!isLearn);
  $('setup').classList.toggle('hide',!setup);
  $('fire').classList.toggle('hide',!(phase==='battle'||isLearn));
  const hideEnemy=setup||(phase==='end'&&learnDone);
  const hideMine=isLearn||(phase==='end'&&learnDone);
  $('enemyPanel').classList.toggle('hide',hideEnemy);
  $('minePanel').classList.toggle('hide',hideMine);
  $('summaryCard').classList.toggle('hide',phase!=='end');
  $('kbdHint').classList.toggle('hide',!(phase==='battle'||setup));
  $('undo').disabled=historyStack.length===0;
  $('autofill').disabled=mine.length===FLEET.length;
  $('start').disabled=mine.length<FLEET.length;
  const fleetSign=setup&&mine.length===FLEET.length?JSON.stringify(mine):'';
  if(fleetSign&&fleetSign!==readySign)setTimeout(()=>{if(phase==='setup')$('start').focus({preventScroll:true});},0);
  readySign=fleetSign;
  if(duel&&phase==='battle'&&turn!==me){
    $('coord').placeholder='Coordenada que dice tu compañero...';
    $('send').textContent='Marcar disparo';
  }else{
    $('coord').placeholder=isLearn?'(x, y)  ej. (3, 2)':(setup?'(x, y)':'(x, y)  ej. (3, '+(MIN<0?-4:4)+')');
    $('send').textContent=setup?'Poner barco':'Disparar';
  }

  if(isLearn&&learnIdx<learnSteps.length){
    const step=learnSteps[learnIdx];
    $('learnStep').textContent=`Barco ${learnIdx+1} / ${learnSteps.length}`;
    $('learnScore').textContent=`Aciertos a la 1.ª: ${learnFirstTry}`;
    $('learnFill').style.width=`${(learnIdx/learnSteps.length)*100}%`;
    $('learnMission').textContent=step.hint;
    renderLearnQuiz(step);
  }else{
    $('learnQuiz').classList.add('hide');
  }
  if(setup){
    const left=remainingSizes(mine);
    $('status').textContent=left.length
      ?`Coloca el barco de ${left[0]} punto(s)${mine.length?'. Toca uno puesto para girarlo ↻':''}`
      :'Flota lista. Toca un barco para girarlo ↻ o pulsa «Empezar la batalla».';
  }
}
const say=t=>$('status').textContent=t;

function place(x,y){
  const left=remainingSizes(mine);
  if(!left.length)return;
  const chosenLen=(dragLen&&left.includes(dragLen))?dragLen:left[0];
  const s=newShipAt(x,y,chosenLen);
  if(!s)return say('Ahí no cabe: tocaría otro barco. Prueba en otro punto.');
  pushHistory();mine.push(s);mine.sort((a,b)=>b.length-a.length);
  dragLen=null;render();
}

function result(fleet,shots,x,y){
  const s=shipAt(fleet,x,y);
  return !s?'agua':sunk(s,shots)?'tocado y hundido':'tocado';
}

function showSummary(won,isLearnDone=false){
  if(isLearnDone){
    $('summaryCard').innerHTML=`
      <h3>🎓 ¡Modo Aprendizaje completado!</h3>
      <div class="summary-grid">
        <div class="summary-box"><b>${learnFirstTry}/10</b><small>A la primera</small></div>
        <div class="summary-box"><b>${learnAttempts}</b><small>Disparos</small></div>
        <div class="summary-box"><b>${learnErrors.swap}</b><small>x e y cambiadas</small></div>
        <div class="summary-box"><b>${learnErrors.sign}</b><small>Signos equivocados</small></div>
        <div class="summary-box"><b>${learnErrors.other}</b><small>Otros fallos</small></div>
      </div>
      <p>${learnErrors.swap>learnErrors.sign?'Para repasar: primero la x (horizontal) y después la y (vertical).':learnErrors.sign?'Para repasar: negativo es a la izquierda en la x y hacia abajo en la y.':'Sin confusiones de orden ni de signo.'}</p>
      <div class="bar" style="margin:0">
        <button type="button" class="primary teal-btn" id="replayBtn">Practicar con otros barcos</button>
        <button type="button" id="summaryMenuBtn">Ir al menú</button>
      </div>`;
    $('leftFeed').classList.add('hide');$('rightFeed').classList.add('hide');
    $('replayBtn').onclick=startLearnMode;
    $('summaryMenuBtn').onclick=()=>{reset();$('game').classList.add('hide');$('menu').classList.remove('hide');};
    return;
  }
  const totalShots=myShots.size;
  let hits=0;
  myShots.forEach(k=>{const [x,y]=k.split(',').map(Number);if(shipAt(enemy,x,y))hits++;});
  const acc=totalShots?Math.round(hits*100/totalShots):0;
  const enemySunk=enemy.filter(s=>sunk(s,myShots)).length;
  $('summaryCard').innerHTML=`
    <h3>${won?'🏆 ¡Victoria! Flota enemiga hundida':'💥 Derrota: la máquina hundió tu flota'}</h3>
    <div class="summary-grid">
      <div class="summary-box"><b>${totalShots}</b><small>Disparos</small></div>
      <div class="summary-box"><b>${hits}</b><small>Aciertos</small></div>
      <div class="summary-box"><b>${acc}%</b><small>Precisión</small></div>
      <div class="summary-box"><b>${enemySunk}/${FLEET.length}</b><small>Hundidos</small></div>
    </div>
    <div class="bar" style="margin:0">
      <button type="button" class="primary" id="replayBtn">Revancha</button>
      <button type="button" id="summaryMenuBtn">Volver al menú</button>
    </div>`;
  $('replayBtn').onclick=()=>{reset();render();};
  $('summaryMenuBtn').onclick=()=>{reset();$('game').classList.add('hide');$('menu').classList.remove('hide');};
}

/* --- PERFIL, AURAS Y NIVELES --- */
const PROFILE_KEY='barquitos_profile';
const AVATARS=['🦊','🐼','🦉','🐱','🐸','🐯','🐰','🐵'];
const AVATAR_NAMES=['Zorro','Panda','Búho','Gato','Rana','Tigre','Conejo','Mono'];
const AURA_NAMES=['Ola','Laguna','Alga','Palmera','Sol','Atardecer','Coral','Medusa','Tormenta','Faro'];
const AURAS=['#38bdf8','#2dd4bf','#4ade80','#a3e635','#facc15','#fb923c','#fb7185','#e879f9','#a78bfa','#fde047'];
let profile={name:'',avatar:'🦊',level:1,crown:false,best:{}};
try{
  const p=JSON.parse(localStorage.getItem(PROFILE_KEY))||{};
  if(typeof p.name==='string')profile.name=p.name.slice(0,16);
  if(AVATARS.includes(p.avatar))profile.avatar=p.avatar;
  if(Number.isInteger(p.level)&&p.level>=1&&p.level<=10)profile.level=p.level;
  profile.crown=p.crown===true;
  if(p.best&&typeof p.best==='object')for(const k of ['0','-5','-10','a0','a-5','a-10'])if(Number.isFinite(p.best[k]))profile.best[k]=p.best[k];
}catch(_){}
const saveProfile=()=>{try{localStorage.setItem(PROFILE_KEY,JSON.stringify(profile));}catch(_){}};
const esc=t=>t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const face=(icon,color,crown)=>`<span class="face" style="--pet-aura:${color}">${crown?'<i>👑</i>':''}${icon}</span>`;
const myFace=()=>face(profile.avatar,AURAS[profile.level-1],profile.crown);
const myName=()=>esc(profile.name||'Jugador');
function renderProfile(){
  $('profileChip').innerHTML=`${myFace()}<span class="splash-profile-greeting">¡Qué bien tenerte aquí${profile.name?`, ${myName()}`:''}!</span>`;
  if($('duelOwnIdentity'))$('duelOwnIdentity').innerHTML=`${myFace()}<b>${myName()}</b>`;
  const cell=i=>{const n=i+1,done=profile.crown||n<profile.level,now=!profile.crown&&n===profile.level;
    return `<span class="step${done?' done':''}${now?' now':''}" style="--c:${AURAS[i]}" title="Nivel ${n}">${done?'✓':n}</span>`;};
  const levelsDone=profile.crown?10:profile.level-1,left=10-levelsDone,aura=AURAS[profile.level-1];
  $('levelPath').innerHTML=[[0,3,'0 a 10','5 barcos','a0'],[3,6,'−5 a 5','7 barcos','a-5'],[6,10,'−10 a 10','10 barcos','a-10']].map(([from,to,plane,ships,mark])=>{
    const here=!profile.crown&&profile.level>from&&profile.level<=to,best=profile.best[mark];
    return `<div class="pet-course-row stage-row${here?' here':''}"><div class="pet-course-top"><span class="pet-course-name">Plano de ${plane}</span><span class="pet-course-value">${Math.max(0,Math.min(to,levelsDone)-from)}/${to-from}</span></div>
      <div class="steps">${[...Array(to-from)].map((_,i)=>cell(from+i)).join('')}${to===10?`<span class="step crown${profile.crown?' done':''}">👑</span>`:''}</div>
      <div class="pet-course-note"><span>Niveles ${from+1} a ${to} · ${ships}</span><strong>${best===undefined?'Sin marca todavía':`Mejor precisión: ${best} %`}</strong></div></div>`;
  }).join('');
  $('pfLevel').textContent=profile.crown?'👑 Aventura completada':`⭐ Nivel ${profile.level} de 10`;
  $('pfWins').textContent=`${levelsDone} / 10 victorias`;
  $('pfFill').style.width=`${levelsDone*10}%`;
  const learn=loadStats().learn||{best:0,done:0};
  $('learnRow').innerHTML=`<div class="pet-course-top"><span class="pet-course-name">🎓 Modo Aprendizaje</span><span class="pet-course-value">${learn.done?`${learn.best}/10`:'—'}</span></div>
    <div class="pet-course-bar"><span style="width:${learn.best*10}%"></span></div>
    <div class="pet-course-note"><span>${learn.done?'Tu mejor resultado a la primera':'Disponible para practicar'}</span><strong>${learn.done?`${learn.done} ${learn.done===1?'vez completado':'veces completado'}`:'10 barcos objetivo'}</strong></div>`;
  $('auraInfo').innerHTML=`<span class="pet-info-icon">✨</span><div><strong>Aura ${AURA_NAMES[profile.level-1]}</strong><div class="aura-dots">${AURAS.map((c,i)=>
    `<span title="Nivel ${i+1}: ${AURA_NAMES[i]}" class="${i===profile.level-1?'actual':''}" style="background:${c}"></span>`).join('')}</div>Cambia de color en cada nivel · ${profile.level} de 10</div>`;
  $('crownInfo').classList.toggle('activo',profile.crown);
  $('crownInfo').innerHTML=`<span class="pet-info-icon">👑</span><div><strong>Corona</strong><br>${profile.crown?'¡Conseguida! Ya la lleva tu mascota.':`Se consigue al ganar el nivel 10. ${left===1?'Te falta 1 victoria.':`Te faltan ${left} victorias.`}`}</div>`;
  $('pfPlay').textContent=profile.crown?'Jugar el nivel final':`▶ Jugar nivel ${profile.level}`;
  $('menuDiploma').classList.toggle('hide',!profile.crown);
  $('profileBig').style.setProperty('--pet-aura',aura);
  $('profileBig').classList.toggle('is-master',profile.crown);
  $('profileBigAvatar').textContent=profile.avatar;
  $('profileBigName').textContent=profile.name||'Jugador';
  $('advLevel').textContent=profile.crown?'Corona conseguida · juega el final':`Jugar nivel ${profile.level}`;
}
function renderVersus(){
  if($('start'))$('start').dataset.duel=duelSetup?'1':'';
  if(duelSetup)$('start').textContent='Crear mi código';
  else if($('start').textContent==='Crear mi código')$('start').textContent='Empezar la batalla';
  const showRival=duel||duelSetup;
  const rival=showRival?`${face(rivalAvatar,'#94a3b8')}<b>${esc(rivalName||'Compañero')}</b>`:`${face('🤖','#f43f5e')}<b>Máquina</b>`;
  $('versus').classList.toggle('hide',phase==='learn');
  $('versus').innerHTML=`${myFace()}<b>${myName()}</b><em>VS</em>${rival}`;
}
/* --- AVENTURA: cada tramo cambia de plano, flota y máquina --- */
let adventure=false;
const STAGES=[{from:1,min:0,max:10,fleet:[4,3,2,2,1]},{from:4,min:-5,max:5,fleet:[4,3,3,2,2,1,1]},{from:7,min:-10,max:10,fleet:BIG_FLEET}];
const SKILL=[0,.1,.2,.3,.4,.5,.65,.75,.85,1];
const cpuSkill=()=>adventure?SKILL[profile.level-1]:+$('freeSkill').value;
function applyStage(){
  const st=[...STAGES].reverse().find(t=>profile.level>=t.from);
  MIN=st.min;MAX=st.max;FLEET=st.fleet;
}
function levelUp(){
  if(profile.level<10){profile.level++;saveProfile();return `⬆️ Subes al nivel ${profile.level}. Nueva aura.`;}
  if(!profile.crown){profile.crown=true;saveProfile();return '👑 ¡Has conseguido la corona!';}
  return '👑 Defiendes la corona.';
}

function showMachineResult(won,news){
  const crowned=won&&news.startsWith('👑 ¡Has conseguido');
  $('popEmoji').innerHTML=crowned?'👑':(won?'🏆':'🤖');
  $('popTitle').textContent=crowned?'¡La corona es tuya!':(won?'¡Enhorabuena, has ganado!':'Gana la máquina');
  $('popText').innerHTML=won?`${myFace()}<br>${news}`:(adventure?`Sigues en el nivel ${profile.level}. ¡A por la revancha!`:'¡A por la revancha!');
  quizPending=adventure&&won&&!crowned&&news.startsWith('⬆️');
  $('popAgain').textContent=quizPending?`Reto y nivel ${profile.level}`:(adventure?`Jugar nivel ${profile.level}`:'Otra partida');
  $('popDiploma').classList.toggle('hide',!(adventure&&profile.crown));
  $('duelPopup').classList.add('hide');
  // Las acciones quedan en la tarjeta de resumen, sin una capa modal bloqueante.
  if(quizPending&&$('replayBtn')){
    $('replayBtn').textContent=`Reto y nivel ${profile.level}`;
    $('replayBtn').onclick=()=>{reset();render();startQuiz();};
  }
  if(adventure&&profile.crown&&!$('summaryDiplomaBtn')){
    $('summaryCard').querySelector('.bar')?.insertAdjacentHTML('beforeend','<button type="button" id="summaryDiplomaBtn">Ver diploma</button>');
    $('summaryDiplomaBtn')?.addEventListener('click',showDiploma);
  }
  $('replayBtn')?.focus({preventScroll:true});
}

// la marca personal solo cuenta en partidas ganadas, y por separado en cada plano
function accuracyReport(won){
  const shots=myShots.size;
  const hits=[...myShots].filter(k=>{const [x,y]=k.split(',').map(Number);return shipAt(enemy,x,y);}).length;
  const pct=shots?Math.round(100*hits/shots):0;
  const mark=(adventure?'a':'')+MIN;
  const before=profile.best[mark];
  let record=before===undefined?'':` · Tu mejor marca: ${before} %`;
  if(won&&(before===undefined||pct>before)){profile.best[mark]=pct;saveProfile();record=before===undefined?' · Primera marca guardada':` · ¡Nueva marca! (antes ${before} %)`;}
  return `🎯 ${hits} aciertos en ${shots} disparos: ${pct} % de precisión${record}`;
}

/* --- RETO ENTRE NIVELES --- */
let quizClock=null,quizLeft=0,quizQ=null,quizGood=0,quizDone=0,quizLock=false,quizPending=false;
const mix=a=>a.map(v=>[Math.random(),v]).sort((p,q)=>p[0]-q[0]).map(p=>p[1]);
const QUADS=['1.er cuadrante','2.º cuadrante','3.er cuadrante','4.º cuadrante'];
const quizPlace=(x,y)=>x===0?'Eje Y':y===0?'Eje X':QUADS[x>0?(y>0?0:3):(y>0?1:2)];
// Tres de las ocho preguntas van sobre los ejes, dos de ellas (una por eje) entre las cuatro primeras
let quizAxis={},quizSeen=new Set();
function pickQuizAxes(){
  const [a,b]=mix(['x','y']),r=n=>Math.floor(Math.random()*n);
  quizAxis={[2*r(2)]:a,[1+2*r(2)]:b,[4+r(4)]:r(2)?'x':'y'};
  quizSeen=new Set();
}
function startQuiz(){
  pickQuizAxes();
  applyStage();quizGood=quizDone=0;quizLeft=60;quizPending=false;
  $('quiz').classList.remove('hide');$('quizEnd').textContent='Saltar';$('quizTime').textContent='60 s';
  clearInterval(quizClock);
  quizClock=setInterval(()=>{$('quizTime').textContent=`${--quizLeft} s`;if(quizLeft<=0)finishQuiz();},1000);
  nextQuestion();
}
function nextQuestion(){
  if(quizDone>=8||quizLeft<=0)return finishQuiz();
  quizLock=false;
  const axis=quizAxis[quizDone];
  let x,y;
  do{x=axis==='y'?0:rnd();y=axis==='x'?0:rnd();}while((!axis&&(!x||!y))||x===y||quizSeen.has(key(x,y)));
  quizSeen.add(key(x,y));
  const type=quizDone%2?(MIN<0?'quad':'read'):'point';
  quizQ={x,y,type};
  $('quizAsk').textContent=type==='point'?`Toca el punto ${pt(x,y)}`:type==='read'?'¿Qué punto es el marcado?':`¿Dónde está ${pt(x,y)}?`;
  drawQuiz(type==='read'?[x,y]:null);
  const options=type==='quad'?[...QUADS,'Eje X','Eje Y']:type==='read'?mix([pt(x,y),pt(y,x),pt(x===MAX?x-1:x+1,y),pt(x,y===MAX?y-1:y+1)]):[];
  $('quizOptions').innerHTML=options.map(o=>`<button type="button">${o}</button>`).join('');
}
function drawQuiz(mark){
  let h='';
  for(let v=MIN;v<=MAX;v++){
    const c=v===0?'#e2e8f0':'#334155';
    h+=`<path d="M${px(v)} 30V430M30 ${py(v)}H430" stroke="${c}" fill="none"/>`;
    h+=axisNumbers(v);
  }
  if(mark)h+=`<circle cx="${px(mark[0])}" cy="${py(mark[1])}" r="7" fill="#fde047"/>`;
  $('quizPlane').innerHTML=h;
}
function answerQuiz(ok){
  if(quizLock)return;
  quizLock=true;quizDone++;if(ok)quizGood++;
  const {x,y,type}=quizQ;
  const right=type!=='quad'?pt(x,y):(x&&y?'':'el ')+quizPlace(x,y);
  const why=x===0?' En el eje Y, la x siempre es 0.':y===0?' En el eje X, la y siempre es 0.':type==='point'?' Primero la x, después la y.':'';
  $('quizNote').textContent=ok?'✅ ¡Bien!':`❌ Era ${right}.${why}`;
  if(ok)sfxHit();else{sfxWater();if(type!=='quad')drawQuiz([x,y]);}
  setTimeout(()=>{if(quizClock)nextQuestion();},ok?500:x&&y?1600:2400);
}
function finishQuiz(){
  clearInterval(quizClock);quizClock=null;quizLock=true;
  $('quizAsk').textContent=`Has acertado ${quizGood} de ${quizDone}.`;
  $('quizOptions').innerHTML='';$('quizNote').textContent='';
  $('quizEnd').textContent=`Jugar nivel ${profile.level}`;
}
function closeQuiz(){clearInterval(quizClock);quizClock=null;$('quiz').classList.add('hide');}

/* --- DIPLOMA --- */
function showDiploma(){
  const c=$('dipCanvas').getContext('2d');
  c.fillStyle='#0f172a';c.fillRect(0,0,1000,700);
  c.strokeStyle='#fde047';c.lineWidth=12;c.strokeRect(30,30,940,640);
  c.textAlign='center';
  const line=(t,y,size,color)=>{c.fillStyle=color;c.font=`bold ${size}px Outfit, sans-serif`;c.fillText(t,500,y,860);};
  line('👑',130,80,'#fde047');
  line('DIPLOMA DE BARQUITOS CARTESIANOS',210,40,'#fde047');
  line(`${profile.avatar}  ${profile.name||'Jugador'}`,330,64,'#ffffff');
  line('ha superado los 10 niveles de la Aventura',420,32,'#e0f2fe');
  line('y domina las coordenadas en los cuatro cuadrantes',465,32,'#e0f2fe');
  const best=profile.best['a-10'];
  if(best!==undefined)line(`Mejor precisión en −10 a 10: ${best} %`,540,28,'#93c5fd');
  line(new Date().toLocaleDateString('es-ES'),615,26,'#94a3b8');
  $('diploma').classList.remove('hide');$('dipClose').focus({preventScroll:true});
}

function end(text,won){
  clearTimeout(timer);timer=null;
  const news=won&&adventure?levelUp():'';
  phase='end';hoverCell=null;typingGuide=null;busy=false;
  forgetSaved();
  recordResult(won);
  showSummary(won,false);
  if(news)$('summaryCard').insertAdjacentHTML('afterbegin',`<div class="news">${myFace()} ${news}</div>`);
  renderProfile();
  render();
  say(news?`${text} ${news}`:text);
  const report=accuracyReport(won);
  $('summaryCard').insertAdjacentHTML('beforeend',`<p class="accuracy">${report}</p>`);
  showMachineResult(won,news);
  $('popText').insertAdjacentHTML('beforeend',`<span class="accuracy">${report}</span>`);
  if(won)sfxWin();else sfxLose();
}

/* --- CONTINUAR LA PARTIDA --- */
// Solo si el alumno pulsa «Guardar partida». Desde ese momento se actualiza tras cada disparo y se borra
// al terminar. Hay una sola partida guardada por dispositivo
const GAME_KEY='barquitos_partida_v2';
let saving=false,saveArmed=0;
const updateSaved=()=>{if(saving)saveGame();};
const forgetSaved=()=>{if(saving)clearGame();};
function renderSaveButton(){
  $('saveBtn').classList.toggle('hide',phase!=='battle'&&phase!=='learn');
  $('saveBtn').classList.toggle('on',saving);
  $('saveBtn').disabled=saving;
  $('saveBtn').textContent=saving?'✓ Guardada':'💾 Guardar partida';
}
function pressSave(){
  $('saveBtn').blur();
  const other=savedGame();
  if(other&&Date.now()-saveArmed>4000){
    saveArmed=Date.now();
    return say(`Ya hay una partida guardada de ${other.name||'Jugador'}. Pulsa «Guardar partida» otra vez para sustituirla.`);
  }
  saveArmed=0;saveGame();renderSaveButton();
  say(saving?'Partida guardada. Puedes salir y continuarla después desde el menú.':'Este navegador no deja guardar la partida.');
}
function saveGame(){
  const game={at:Date.now(),name:profile.name,avatar:profile.avatar,level:profile.level,adventure,phase,MIN,MAX,FLEET,
    myShots:[...myShots],lastMyShot};
  if(phase==='learn')Object.assign(game,{learnSteps,learnIdx,learnAttempts,learnFirstTry,learnFirstFlag,learnFails,learnErrors,learnHitCells:[...learnHitCells]});
  else Object.assign(game,{mine,enemy,cpuShots:[...cpuShots],lastCpuShot,cpuAnswered,sideFeeds,busy,aiTargets,aiHits,skill:$('freeSkill').value});
  if(duel)game.duel={me,turn,duelCodeText,duelLog,rivalName,rivalAvatar};
  try{localStorage.setItem(GAME_KEY,JSON.stringify(game));saving=true;}catch(_){saving=false;}
  renderResume();
}
function clearGame(){
  try{localStorage.removeItem(GAME_KEY);}catch(_){}
  renderResume();
}
function savedGame(){
  try{
    const g=JSON.parse(localStorage.getItem(GAME_KEY));
    if(!g||!['battle','learn'].includes(g.phase)||!Array.isArray(g.myShots))return null;
    if(g.phase==='learn'?!g.learnSteps[g.learnIdx]:!(g.mine.length&&g.enemy.length))return null;
    // Una partida de Aventura solo vale para el nivel en que se empezó
    return g.adventure&&g.level!==profile.level?null:g;
  }catch(_){return null;}
}
function renderResume(){
  const g=savedGame();
  $('resumeCard').classList.toggle('hide',!g);
  if(!g)return;
  const mode=g.phase==='learn'?`Aprendizaje, barco ${g.learnIdx+1}`
    :g.duel?`contra ${g.duel.rivalName}`:g.adventure?`Aventura, nivel ${g.level}`:`plano de ${fmt(g.MIN)} a ${g.MAX}`;
  const when=new Date(g.at).toLocaleString('es-ES',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'});
  $('resumeText').textContent=`Partida de ${g.name||'Jugador'} · ${mode}`;
  $('resumeText').title=`Guardada: ${when}. Si guardas otra partida, sustituye a esta`;
}
function resumeGame(){
  const g=savedGame();
  if(!g)return renderResume();
  adventure=g.adventure;
  reset();
  saving=true;
  ({MIN,MAX,FLEET,phase,lastMyShot}=g);
  myShots=new Set(g.myShots);
  cursorCell=lastMyShot?{...lastMyShot}:{x:MIN<0?0:5,y:MIN<0?0:5};
  if(phase==='learn'){
    ({learnSteps,learnIdx,learnAttempts,learnFirstTry,learnFirstFlag,learnFails,learnErrors}=g);
    learnHitCells=new Set(g.learnHitCells);
    $('learnRules').classList.remove('hide');
  }else{
    ({mine,enemy,lastCpuShot,sideFeeds,busy,aiTargets,aiHits}=g);
    cpuShots=new Set(g.cpuShots);
    cpuAnswered=g.cpuAnswered??!!lastCpuShot;
    $('freeSkill').value=g.skill;
    if(g.duel){
      duel=true;({me,turn,duelCodeText,duelLog,rivalName,rivalAvatar}=g.duel);
      $('duelUndo').classList.remove('hide');
    }
  }
  showDuelScreen(false);$('menu').classList.add('hide');$('game').classList.remove('hide');
  render();
  const back='Partida recuperada. ';
  if(phase==='learn')say(back+'Escribe las coordenadas (x, y) de una casilla del barco objetivo.');
  else if(duel)sayTurn(back);
  else if(busy){say(back+'Dispara la máquina…');timer=setTimeout(cpuTurn,900);}
  else say(back+'Tu turno: toca un punto.');
  $('coord').focus({preventScroll:true});
}

/* --- MODO APRENDIZAJE (BARCOS REALES) --- */
function startLearnMode(){
  $('learnRules').classList.remove('hide');
  adventure=false;
  learnErrors={swap:0,sign:0,other:0};
  FLEET=CLASSIC_FLEET;
  reset();
  phase='learn';
  learnDone=false;
  learnIdx=0;learnAttempts=0;learnFirstTry=0;learnFirstFlag=true;learnHitCells=new Set();learnFails=0;
  sideFeeds={mine:[],enemy:[]};renderSideFeeds();
  learnSteps=newLearnSteps(learnSteps);
  MIN=learnSteps[0].min;MAX=10;
  $('menu').classList.add('hide');$('game').classList.remove('hide');
  render();
  say('Escribe las coordenadas (x, y) de una casilla del barco objetivo.');
  $('coord').focus();
}

let learnErrors={swap:0,sign:0,other:0};
function handleLearnShot(x,y){
  if(learnIdx>=learnSteps.length)return;
  learnShot(x,y);
  if(phase==='learn')updateSaved();
}
function learnShot(x,y){
  const step=learnSteps[learnIdx];
  const cells=learnShipCells(step);
  const isShipCell=cells.some(([a,b])=>a===x&&b===y);
  learnAttempts++;
  lastMyShot={x,y};
  typingGuide=null;

  if(isShipCell){
    learnGhost=null;clearTimeout(learnGhostTimer);
    learnHitCells.add(key(x,y));
    const allDone=cells.every(([a,b])=>learnHitCells.has(key(a,b)));
    if(!allDone){
      sfxHit();
      flashPanel('enemyPanel',true);
      render();
      say(`¡Tocado en ${pt(x,y)}! Dispara al resto del barco.`);
      $('coord').focus();
      return;
    }
    if(learnFirstFlag)learnFirstTry++;
    sfxSunk();
    flashPanel('enemyPanel',true);
    learnIdx++;
    learnFirstFlag=true;
    learnFails=0;
    learnHitCells=new Set();learnDone=false;
    if(learnIdx>=learnSteps.length){
      $('learnFill').style.width='100%';
      recordLearnResult(learnFirstTry);
      learnDone=true;
      phase='end';
      forgetSaved();
      showSummary(true,true);
      render();
      say('¡Excelente! Has hundido los 10 barcos del modo aprendizaje.');
      sfxWin();
      return;
    }
    MIN=learnSteps[learnIdx].min;
    lastMyShot=null;
    render();
    say(`¡Hundido! Pasas al barco ${learnIdx+1} de ${learnSteps.length}.`);
    $('coord').focus();
  }else{
    learnFirstFlag=false;
    learnFails++;
    sfxWater();
    flashPanel('enemyPanel',false);
    const target=cells[0];
    const dx=target[0]-x,dy=target[1]-y;
    const tipX=dx===0?'tu X coincide con el barco':(dx>0?'más a la derecha (+X)':'más a la izquierda (−X)');
    const tipY=dy===0?'tu Y coincide con el barco':(dy>0?'más arriba (+Y)':'más abajo (−Y)');
    const extra=learnFails>=2?` (Pista extra: prueba cerca de x=${fmt(target[0])}, y=${fmt(target[1])})`:'';
    const swapped=cells.some(([a,b])=>a===y&&b===x&&!learnHitCells.has(key(a,b)));
    const signed=!swapped&&cells.some(([a,b])=>!learnHitCells.has(key(a,b))&&Math.abs(a)===Math.abs(x)&&Math.abs(b)===Math.abs(y));
    learnErrors[swapped?'swap':signed?'sign':'other']++;
    learnGhost={x,y};
    clearTimeout(learnGhostTimer);
    learnGhostTimer=setTimeout(()=>{learnGhost=null;if(phase==='learn')render();},2800);
    render();
    say(signed?`Agua en ${pt(x,y)}. Los números están bien, pero revisa los signos.`:swapped
      ?`Agua en ${pt(x,y)}. Has cambiado la x por la y: primero va la horizontal (x) y después la vertical (y).`
      :`Agua en ${pt(x,y)}. Pista: ${tipX} · ${tipY}.${extra}`);
    $('coord').focus();
  }
}

/* --- IA --- */
function isBlockedByDiagonalRule(x,y){
  for(const s of mine){
    if(!sunk(s,cpuShots))continue;
    for(const [sx,sy] of s){
      if(Math.abs(x-sx)<=1&&Math.abs(y-sy)<=1&&!s.some(([a,b])=>a===x&&b===y))return true;
    }
  }
  return false;
}
function updateAiQueue(x,y,ship){
  if(aiLevel==='easy'||!ship)return;
  aiHits.push([x,y]);
  if(sunk(ship,cpuShots)){
    const sunkSet=new Set(ship.map(([a,b])=>key(a,b)));
    aiHits=aiHits.filter(([hx,hy])=>!sunkSet.has(key(hx,hy)));
    aiTargets=aiTargets.filter(([tx,ty])=>!sunkSet.has(key(tx,ty)));
    return;
  }
  const dirs=[[1,0],[-1,0],[0,1],[0,-1]];
  const sameShipHits=aiHits.filter(([hx,hy])=>ship.some(([sx,sy])=>sx===hx&&sy===hy));
  let candidates=[];
  if(sameShipHits.length>=2){
    const sameX=sameShipHits.every(([hx])=>hx===sameShipHits[0][0]);
    const sameY=sameShipHits.every(([,hy])=>hy===sameShipHits[0][1]);
    if(sameX){
      const cx=sameShipHits[0][0];
      const ys=sameShipHits.map(([,hy])=>hy);
      candidates=[[cx,Math.min(...ys)-1],[cx,Math.max(...ys)+1]];
    }else if(sameY){
      const cy=sameShipHits[0][1];
      const xs=sameShipHits.map(([hx])=>hx);
      candidates=[[Math.min(...xs)-1,cy],[Math.max(...xs)+1,cy]];
    }
  }
  if(!candidates.length)candidates=dirs.map(([dx,dy])=>[x+dx,y+dy]);
  for(const [nx,ny] of candidates){
    if(inside(nx,ny)&&!cpuShots.has(key(nx,ny))&&!isBlockedByDiagonalRule(nx,ny)){
      if(!aiTargets.some(([tx,ty])=>tx===nx&&ty===ny))aiTargets.unshift([nx,ny]);
    }
  }
}
function chooseCpuShot(){
  if(Math.random()>cpuSkill()){
    let a,b;do{a=rnd();b=rnd();}while(cpuShots.has(key(a,b)));
    return [a,b];
  }
  if(aiLevel!=='easy'){
    while(aiTargets.length){
      const [tx,ty]=aiTargets.shift();
      if(inside(tx,ty)&&!cpuShots.has(key(tx,ty))&&!isBlockedByDiagonalRule(tx,ty))return [tx,ty];
    }
  }
  if(aiLevel==='veteran'){
    const bigAlive=mine.some(s=>!sunk(s,cpuShots)&&s.length>=2);
    if(bigAlive){
      for(let guard=0;guard<400;guard++){
        const a=rnd(),b=rnd();
        if((a+b)%2===0&&!cpuShots.has(key(a,b))&&!isBlockedByDiagonalRule(a,b))return [a,b];
      }
    }
  }
  let a,b,guard=0;
  do{a=rnd();b=rnd();guard++;}
  while((cpuShots.has(key(a,b))||(aiLevel!=='easy'&&isBlockedByDiagonalRule(a,b)))&&guard<500);
  if(cpuShots.has(key(a,b))){
    do{a=rnd();b=rnd();}while(cpuShots.has(key(a,b)));
  }
  return [a,b];
}

function shoot(x,y){
  if(duel)return duelShot(x,y);
  if(phase==='learn')return handleLearnShot(x,y);
  if(phase!=='battle'||busy)return;
  if(nextToSunk(enemy,myShots,x,y))return say(`En ${pt(x,y)} solo hay agua: los barcos no se tocan. Elige otro punto.`);
  if(myShots.has(key(x,y)))return say(`Ya disparaste a ${pt(x,y)}. Elige otro punto.`);
  myShots.add(key(x,y));
  lastMyShot={x,y};
  cursorCell={x,y};
  typingGuide=null;
  const myShip=shipAt(enemy,x,y);
  const myHit=!!myShip;
  const myRes=result(enemy,myShots,x,y);
  if(myRes==='tocado y hundido')sfxSunk();
  else if(myHit)sfxHit();
  else sfxWater();

  cpuAnswered=false;
  busy=!myHit;render();flashPanel('enemyPanel',myHit);
  pushSideFeed('mine',profile.avatar,x,y,myRes);
  if(allSunk(enemy,myShots))return end('🏆 ¡Has ganado! Has hundido toda la flota.',true);
  updateSaved();
  if(myHit){busy=false;return say('¡Has acertado! Vuelves a disparar.');}
  say('Agua. Ahora dispara la máquina…');
  timer=setTimeout(cpuTurn,700);
}

function cpuTurn(){
  const [a,b]=chooseCpuShot();
  cpuShots.add(key(a,b));
  lastCpuShot={x:a,y:b};cpuAnswered=true;
  const hitShip=shipAt(mine,a,b);
  const cpuRes=result(mine,cpuShots,a,b);
  updateAiQueue(a,b,hitShip);
  busy=!!hitShip;render();flashPanel('minePanel',!!hitShip);
  if(cpuRes==='tocado y hundido')sfxSunk();
  else if(hitShip)sfxHit();
  else sfxWater();
  pushSideFeed('enemy',duel?rivalAvatar:'🤖',a,b,cpuRes);
  if(allSunk(mine,cpuShots))return end('La máquina ha hundido tu flota. ¡Otra partida!',false);
  updateSaved();
  if(!hitShip)return say('Toca un punto o escribe (x, y).');
  say('La máquina ha acertado y vuelve a disparar…');
  timer=setTimeout(cpuTurn,1100);
}
const act=(x,y)=>phase==='setup'?place(x,y):shoot(x,y);

/* --- EVENTOS DE PUNTERO --- */
function getCellFromEvent(e){
  const r=e.currentTarget.getBoundingClientRect();
  const x=Math.round(((e.clientX-r.left)*460/r.width-30)*(MAX-MIN)/400+MIN);
  const y=Math.round((430-(e.clientY-r.top)*460/r.height)*(MAX-MIN)/400+MIN);
  return inside(x,y)?{x,y}:null;
}
// Algunos navegadores (Safari antiguo) no dicen en el clic si fue con el dedo: se recuerda del toque
let lastPointerType='mouse';
document.addEventListener('pointerdown',e=>{lastPointerType=e.pointerType;},true);
function clickBoard(e){
  const touch=(e.pointerType||lastPointerType)==='touch';
  if(suppressBoardClick){suppressBoardClick=false;return;}
  const cell=getCellFromEvent(e);
  if(!cell)return;
  typingGuide=null;
  if(phase==='learn'&&e.currentTarget.id==='enemy'){
    return say('En el Modo Aprendizaje escribe las coordenadas (x, y) arriba y pulsa Enter.');
  }
  if((e.currentTarget.id==='mine')===(duel&&phase==='battle'?turn!==me:phase==='setup')){
    cursorCell={x:cell.x,y:cell.y};
    if(phase==='battle'&&touch){
      if(busy)return;
      hoverCell=null;typingGuide={x:cell.x,y:cell.y};render();
      $('coord').value=`${cell.x}, ${cell.y}`;
      return say(`Apuntas a ${pt(cell.x,cell.y)}. Pulsa «Disparar».`);
    }
    act(cell.x,cell.y);
    if(touch){hoverCell=null;render();}
  }
}
function moveBoard(e){
  if(shipDrag)return;
  if(e.pointerType==='touch')return;
  const board=e.currentTarget.id;
  const cell=getCellFromEvent(e);
  if(!cell){
    if(hoverCell?.board===board){hoverCell=null;render();}
    return;
  }
  if(hoverCell?.board===board&&hoverCell.x===cell.x&&hoverCell.y===cell.y)return;
  hoverCell={board,x:cell.x,y:cell.y};
  if(phase==='battle'&&board==='enemy')cursorCell={x:cell.x,y:cell.y};
  render();
}
function leaveBoard(e){
  if(shipDrag)return;
  if(hoverCell?.board===e.currentTarget.id){hoverCell=null;render();}
}


// Barcos ya colocados: un clic o toque los gira y arrastrar los mueve.
// Con el dedo vale tocar justo al lado: ahí no puede ir otro barco.
function shipUnder(cell,touch){
  const exact=shipAt(mine,cell.x,cell.y);
  if(exact||!touch)return exact;
  const gap=s=>Math.min(...s.map(([a,b])=>Math.hypot(a-cell.x,b-cell.y)));
  return mine.filter(s=>gap(s)<2).sort((a,b)=>gap(a)-gap(b))[0];
}
// Dónde quedaría el barco arrastrado, sin salirse del plano
function dragTarget(){
  const {ship,dx,dy}=shipDrag,[a,b]=ship[0],[c,d]=ship[ship.length-1];
  const mx=Math.max(MIN-a,Math.min(MAX-c,dx)),my=Math.max(MIN-b,Math.min(MAX-d,dy));
  const cells=ship.map(([x,y])=>[x+mx,y+my]);
  return {cells,ok:!!makeShip(mine.filter(s=>s!==ship),cells[0][0],cells[0][1],ship.length,ship.length===1||b===d)};
}
$('mine').addEventListener('pointerdown',e=>{
  suppressBoardClick=false;
  if(phase!=='setup'||shipDrag||e.button!==0||e.pointerType==='mouse'&&e.ctrlKey)return;
  const cell=getCellFromEvent(e);
  if(!cell)return;
  const ship=shipUnder(cell,e.pointerType==='touch');
  if(!ship)return;
  e.preventDefault();
  clearTurnFail();
  shipDrag={ship,cell,id:e.pointerId,x:e.clientX,y:e.clientY,dx:0,dy:0,moved:false};
  suppressBoardClick=true;
  try{$('mine').setPointerCapture(e.pointerId);}catch(_){}
});
$('mine').addEventListener('pointermove',e=>{
  if(!shipDrag||e.pointerId!==shipDrag.id)return;
  const step=$('mine').getBoundingClientRect().width*400/460/(MAX-MIN);
  const dx=Math.round((e.clientX-shipDrag.x)/step),dy=Math.round((shipDrag.y-e.clientY)/step);
  // Un temblor del dedo no cuenta como arrastre
  if(!shipDrag.moved&&(!dx&&!dy||Math.hypot(e.clientX-shipDrag.x,e.clientY-shipDrag.y)<10))return;
  if(shipDrag.moved&&dx===shipDrag.dx&&dy===shipDrag.dy)return;
  Object.assign(shipDrag,{dx,dy,moved:true});
  hoverCell={board:'mine',x:shipDrag.cell.x,y:shipDrag.cell.y};
  render();
});
$('mine').addEventListener('pointerup',e=>{
  if(!shipDrag||e.pointerId!==shipDrag.id)return;
  e.preventDefault();
  const {ship,cell,moved,dx,dy}=shipDrag,target=moved?dragTarget():null;
  shipDrag=null;hoverCell=null;typingGuide=null;
  if(!moved){
    if(!e.shiftKey)return turnShip(ship,cell.x,cell.y);
    pushHistory();mine.splice(mine.indexOf(ship),1);return render();
  }
  if(target.ok&&(dx||dy)){
    pushHistory();mine[mine.indexOf(ship)]=target.cells;
  }
  render();
  if(!target.ok)say('Ahí no cabe: tocaría otro barco. Se queda donde estaba.');
});
$('mine').addEventListener('pointercancel',e=>{
  if(!shipDrag||e.pointerId!==shipDrag.id)return;
  shipDrag=null;hoverCell=null;render();
});

$('enemy').addEventListener('click',clickBoard);
$('mine').addEventListener('click',clickBoard);
$('enemy').addEventListener('pointermove',moveBoard);
$('mine').addEventListener('pointermove',moveBoard);
$('enemy').addEventListener('pointerleave',leaveBoard);
$('mine').addEventListener('pointerleave',leaveBoard);
$('mine').addEventListener('dragover',e=>{
  if(phase!=='setup')return;
  e.preventDefault();
  const cell=getCellFromEvent(e);
  if(cell){hoverCell={board:'mine',x:cell.x,y:cell.y};render();}
});
$('mine').addEventListener('drop',e=>{
  if(phase!=='setup')return;
  e.preventDefault();
  const len=Number(e.dataTransfer.getData('text/plain'))||dragLen;
  if(len)dragLen=len;
  const cell=getCellFromEvent(e);
  hoverCell=null;
  if(cell)place(cell.x,cell.y);
  else render();
});

$('coord').addEventListener('input',e=>{
  typingGuide=parseTypingGuide(e.target.value);
  render();
});
$('coord').addEventListener('blur',()=>{
  if(typingGuide){typingGuide=null;render();}
});
$('coord').addEventListener('keydown',e=>{
  if(e.key==='Escape'){
    $('coord').value='';
    typingGuide=null;
    render();
  }
});

function parseCoord(raw){
  const cleaned=raw.trim().replace(/−/g,'-');
  if(!cleaned)return {error:'Escribe dos coordenadas, por ejemplo (3, 4).'};
  if(/[.,]\s*\d|\d\s*[.,]\s*\d/.test(cleaned)&&!/^\s*\(?\s*-?\d+\s*,\s*-?\d+\s*\)?\s*$/.test(cleaned)){
    return {error:'No se admiten decimales: usa números enteros del plano.'};
  }
  const parts=cleaned.replace(/[()]/g,'').split(/\s*[,; ]\s*/).filter(Boolean);
  if(parts.length!==2)return {error:`Escribe (x, y) con números enteros del ${fmt(MIN)} al ${MAX}.`};
  const numRe=/^-?\d+(?:[.,]\d+)?$/;
  if(!numRe.test(parts[0])||!numRe.test(parts[1])){
    return {error:`Formato no válido: usa enteros del ${fmt(MIN)} al ${MAX} (ej. (3, -4)).`};
  }
  if(/[.,]/.test(parts[0])||/[.,]/.test(parts[1])){
    return {error:'El plano cartesiano aquí es de cuadrícula entera (sin decimales como 0,5).'};
  }
  const x=Number(parts[0]),y=Number(parts[1]);
  if(!inside(x,y)){
    return {error:`Fuera de rango: ${pt(x,y)} está fuera de [${fmt(MIN)}, ${MAX}].`};
  }
  return {x,y};
}

$('fire').onsubmit=e=>{
  e.preventDefault();
  if(busy)return say('Espera: está disparando la máquina.');
  const parsed=parseCoord($('coord').value);
  if(parsed.error)return say(parsed.error);
  $('coord').value='';
  typingGuide=null;
  act(parsed.x,parsed.y);
};

/* --- ATAJOS DE TECLADO EN BATALLA Y SETUP --- */
document.addEventListener('keydown',e=>{
  const inInput=e.target.tagName==='INPUT'||e.target.tagName==='TEXTAREA';
  if(e.key==='Escape'&&typingGuide){typingGuide=null;render();return;}
  if(e.key==='Enter'&&phase==='setup'&&!e.repeat&&!$('game').classList.contains('hide')&&mine.length===FLEET.length
     &&e.target.tagName!=='BUTTON'&&(!inInput||!e.target.value.trim())){
    e.preventDefault();$('start').click();return;
  }
  if(phase==='battle'&&!busy&&!inInput&&!(duel&&turn!==me)){
    let moved=false;
    if(e.key==='ArrowRight'&&cursorCell.x<MAX){cursorCell.x++;moved=true;}
    else if(e.key==='ArrowLeft'&&cursorCell.x>MIN){cursorCell.x--;moved=true;}
    else if(e.key==='ArrowUp'&&cursorCell.y<MAX){cursorCell.y++;moved=true;}
    else if(e.key==='ArrowDown'&&cursorCell.y>MIN){cursorCell.y--;moved=true;}
    if(moved){
      e.preventDefault();
      hoverCell=null;
      typingGuide=null;
      render();
      return;
    }
    if(e.key==='Enter'){
      e.preventDefault();
      shoot(cursorCell.x,cursorCell.y);
    }
  }
});

/* --- DUELO EN DOS PANTALLAS --- */
let duel=false,me=1,turn=1,duelCodeText='',duelLog=[];
let rivalName='Compañero',rivalAvatar='🧑';
function seeded(text){
  let h=2166136261;
  for(const c of text){h^=c.charCodeAt(0);h=Math.imul(h,16777619);}
  return ()=>{h=(h+0x6D2B79F5)|0;let t=Math.imul(h^(h>>>15),1|h);t^=t+Math.imul(t^(t>>>7),61|t);return((t^(t>>>14))>>>0)/4294967296;};
}
const controlNumber=()=>10+Math.floor(seeded(duelCodeText+duelLog.map(d=>d[1]).join(';'))()*90);
const answerClass=res=>res==='AGUA'?'water':'';
function renderDuelInfo(){
  const box=$('duelInfo');
  const machine=!duel&&(phase==='battle'||(phase==='end'&&!learnDone));
  box.classList.toggle('hide',!duel&&!machine);
  if(machine)return renderMachineInfo(box);
  if(!duel)return;
  let big='';
  const last=duelLog[duelLog.length-1];
  if(last){
    const [own,k]=last,[x,y]=k.split(',').map(Number);
    const res=result(own?enemy:mine,own?myShots:cpuShots,x,y).toUpperCase();
    big=`<div class="answer ${answerClass(res)}">${own?`${pt(x,y)}: ${res}`:`Contesta: ${res}`}</div>`;
  }
  box.innerHTML=`${big}<div class="turn">Turno ${duelLog.length+1} · Control <b>${controlNumber()}</b></div><small>Los dos debéis ver el mismo turno y control</small>`;
}
// Los dos huecos están siempre, para que el tablero no se mueva entre disparo y disparo
function renderMachineInfo(box){
  const slot=(who,shot,fleet,shots,empty)=>{
    if(!shot)return `<div class="shot"><small>${who}${MIN<0?'<span>&nbsp;</span>':''}</small><div class="answer none"><span>${empty}</span><span>&nbsp;</span></div></div>`;
    const res=result(fleet,shots,shot.x,shot.y).toUpperCase();
    const place=MIN<0?`<b class="sep"> · </b><span>${quadrantLabel(shot.x,shot.y)}</span>`:'';
    return `<div class="shot"><small>${who}${place}</small><div class="answer ${answerClass(res)}"><span>${pt(shot.x,shot.y)}: </span><span>${res}</span></div></div>`;
  };
  const turnText=phase==='end'?'Partida terminada':`Turno ${myShots.size+cpuShots.size+1} · ${busy?'Dispara la máquina':'Te toca a ti'}`;
  box.innerHTML=`<div class="shots">${slot(`${profile.avatar} Tu disparo`,lastMyShot,enemy,myShots,'—')}${
    slot('🤖 La máquina',cpuAnswered?lastCpuShot:null,mine,cpuShots,busy?'…':'—')}</div><div class="turn">${turnText}</div>`;
}
function sayTurn(before){
  say(before+(turn===me
    ?'Tu turno: di un punto en voz alta y márcalo en «Tus disparos».'
    :'Turno de tu compañero: marca en «Tu flota» el punto que te diga.'));
}
function duelShot(x,y){
  if(phase!=='battle')return;
  const own=turn===me,shots=own?myShots:cpuShots,fleet=own?enemy:mine;
  if(shots.has(key(x,y)))return say(`El punto ${pt(x,y)} ya estaba marcado.`);
  shots.add(key(x,y));duelLog.push([own,key(x,y),turn]);
  const res=result(fleet,shots,x,y);
  const text=`${own?'Tu disparo':'Su disparo'} ${pt(x,y)}: ${res}. `;
  pushSideFeed(own?'mine':'enemy',own?profile.avatar:rivalAvatar,x,y,res);
  if(res==='agua')turn=3-turn;
  if(allSunk(fleet,shots)){
    phase='end';typingGuide=null;forgetSaved();render();showDuelResult(own);
    return say(text+(own?'🏆 ¡Has ganado!':'Ha hundido toda tu flota.')+' Enseñaos las pantallas para comprobarlo.');
  }
  updateSaved();render();sayTurn(text);
  $('coord').focus({preventScroll:true});
  // Mantener la posición de pantalla estable durante el duelo.
}
function showDuelResult(won){
  quizPending=false;$('popDiploma').classList.add('hide');
  $('popEmoji').textContent=won?'🏆':'🌊';
  $('popTitle').textContent=won?'¡Enhorabuena, has ganado!':'Has perdido';
  $('popText').textContent=won?'Has hundido toda la flota de tu compañero.':'Tu compañero ha hundido toda tu flota. ¡A por la revancha!';
  $('popAgain').textContent='Revancha: colocar otra vez';
  $('duelPopup').classList.toggle('lost',!won);$('duelPopup').classList.remove('hide');
  $('popAgain').focus({preventScroll:true});
  if(won)sfxWin();else sfxLose();
}
function duelUndo(){
  const last=duelLog.pop();
  if(!last)return;
  (last[0]?myShots:cpuShots).delete(last[1]);
  if(last[0])sideFeeds.mine.shift();else sideFeeds.enemy.shift();
  turn=last[2];phase='battle';
  updateSaved();render();sayTurn('Disparo anulado. ');
}

function reset(){
  $('learnRules').classList.add('hide');
  shipDrag=null;clearTurnFail();dragLen=null;suppressBoardClick=false;duelSetup=false;if($('codeBox'))$('codeBox').classList.add('hide');
  closeQuiz();$('diploma').classList.add('hide');quizPending=false;
  if(adventure)applyStage();
  $('duelPopup').classList.add('hide');
  duel=false;$('duelInfo').classList.add('hide');$('duelUndo').classList.add('hide');
  clearTimeout(timer);mine=[];enemy=[];myShots=new Set();cpuShots=new Set();
  aiTargets=[];aiHits=[];hoverCell=null;typingGuide=null;lastMyShot=null;lastCpuShot=null;cpuAnswered=false;historyStack=[];
  learnHitCells=new Set();sideFeeds={mine:[],enemy:[]};
  cursorCell={x:MIN<0?0:5,y:MIN<0?0:5};
  phase='setup';busy=false;learnDone=false;saving=false;saveArmed=0;$('summaryCard').classList.add('hide');
  learnFails=0;$('learnQuiz').classList.add('hide');$('learnQuiz').innerHTML='';delete $('learnQuiz').dataset.step;
}
$('startLearn').onclick=startLearnMode;
$('quizEnd').onclick=()=>{if(quizClock)finishQuiz();else closeQuiz();};
$('quizOptions').onclick=e=>{const b=e.target.closest('button');if(!b||!quizQ)return;
  const {x,y,type}=quizQ;answerQuiz(b.textContent===(type==='quad'?quizPlace(x,y):pt(x,y)));};
$('quizPlane').onclick=e=>{
  if(!quizQ||quizQ.type!=='point'||quizLock)return;
  const b=$('quizPlane').getBoundingClientRect();
  const x=Math.round(((e.clientX-b.left)*460/b.width-30)*(MAX-MIN)/400+MIN);
  const y=Math.round((430-(e.clientY-b.top)*460/b.height)*(MAX-MIN)/400+MIN);
  answerQuiz(x===quizQ.x&&y===quizQ.y);
};
$('popDiploma').onclick=showDiploma;$('menuDiploma').onclick=showDiploma;
$('dipClose').onclick=()=>$('diploma').classList.add('hide');
$('dipSave').onclick=()=>{const a=document.createElement('a');a.download='diploma_barquitos.png';a.href=$('dipCanvas').toDataURL('image/png');a.click();};
$('advCard').onclick=()=>{adventure=true;reset();$('menu').classList.add('hide');$('game').classList.remove('hide');render();};
$('avatarRow').innerHTML=AVATARS.map((a,i)=>`<button type="button" class="avatar-choice" data-avatar="${a}"><span class="animal">${a}</span><span class="animal-name">${AVATAR_NAMES[i]}</span></button>`).join('');
const openModal=(id,focus)=>{$(id).classList.remove('hide');$(focus).focus({preventScroll:true});};
const closeModal=(id,focus)=>{$(id).classList.add('hide');$(focus)?.focus({preventScroll:true});};
const isOpen=id=>!$(id).classList.contains('hide');
// Editar nombre y mascota: nada cambia hasta pulsar «Guardar cambios»
let pickedAvatar=profile.avatar;
function pickAvatar(a){
  pickedAvatar=a;$('editPreview').textContent=a;
  document.querySelectorAll('[data-avatar]').forEach(b=>{const on=b.dataset.avatar===a;b.classList.toggle('selected',on);b.setAttribute('aria-pressed',on);});
}
const closeEdit=()=>closeModal('editModal','profileEditOpen');
$('profileEditOpen').onclick=()=>{$('nameInput').value=profile.name;pickAvatar(profile.avatar);openModal('editModal','nameInput');};
$('editCancel').onclick=closeEdit;
$('editSave').onclick=()=>{profile.name=$('nameInput').value.trim();profile.avatar=pickedAvatar;saveProfile();renderProfile();closeEdit();};
$('nameInput').onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();e.stopPropagation();$('editSave').click();}};
document.querySelectorAll('[data-avatar]').forEach(b=>b.onclick=()=>pickAvatar(b.dataset.avatar));
const closeReset=()=>closeModal('resetModal','resetProfile');
$('resetProfile').onclick=()=>openModal('resetModal','resetCancel');
$('resetCancel').onclick=closeReset;
$('resetConfirm').onclick=()=>{profile={name:'',avatar:'🦊',level:1,crown:false,best:{}};saveProfile();clearGame();renderProfile();closeReset();};
$('editProfile').onclick=()=>{renderProfile();$('profileModal').classList.remove('hide');$('profileClose').focus({preventScroll:true});};
$('pfPlay').onclick=()=>{$('profileModal').classList.add('hide');$('advCard').click();};
const closeProfile=()=>closeModal('profileModal',$('duelBox').classList.contains('hide')?'editProfile':'duelEditProfile');
$('profileClose').onclick=closeProfile;
// Tocar fuera cierra la ventana, como en Make 24 y EquilibraX
[['profileModal',closeProfile],['editModal',closeEdit],['resetModal',closeReset]].forEach(([id,close])=>$(id).addEventListener('click',e=>{if(e.target.id===id)close();}));
document.addEventListener('keydown',e=>{
  if(e.key!=='Escape'||isOpen('diploma'))return;
  if(isOpen('resetModal'))closeReset();else if(isOpen('editModal'))closeEdit();else if(isOpen('profileModal'))closeProfile();
});
renderProfile();
function showDuelScreen(open){
  $('menu').classList.toggle('duel-view',open);
  $('duelBox').classList.toggle('hide',!open);
  $('duelError').textContent='';
  window.scrollTo?.(0,0);
  if(open)$('placedStart').focus({preventScroll:true});
}
$('saveBtn').onclick=pressSave;
$('saveBtn').onkeydown=e=>{if(e.key==='Enter')e.stopPropagation();}; // que Enter no dispare
$('resumeGo').onclick=resumeGame;
let dropArmed=0;
$('resumeDrop').onclick=()=>{
  if(Date.now()-dropArmed>4000){dropArmed=Date.now();$('resumeDrop').textContent='¿Borrar?';
    setTimeout(()=>{$('resumeDrop').textContent='✕';},4000);return;}
  dropArmed=0;$('resumeDrop').textContent='✕';clearGame();
};
renderResume();
$('duelCard').onclick=()=>showDuelScreen(true);
$('duelEditProfile').onclick=()=>{$('editProfile').click();};
$('duelBack').onclick=()=>showDuelScreen(false);
$('duelUndo').onclick=duelUndo;
$('popAgain').onclick=()=>{
  if(duel)return startPlacedSetup([MIN,MAX]);
  const quiz=quizPending;reset();render();if(quiz)startQuiz();
};
$('popClose').onclick=()=>$('duelPopup').classList.add('hide');
$('popMenu').onclick=()=>{$('duelPopup').classList.add('hide');$('back').click();};
document.querySelectorAll('[data-min]').forEach(b=>b.onclick=()=>{
  adventure=false;MIN=+b.dataset.min;MAX=+(b.dataset.max||10);FLEET=MIN===-10?BIG_FLEET:CLASSIC_FLEET;reset();$('menu').classList.add('hide');$('game').classList.remove('hide');render();
});
let leaveAt=0;
$('back').onclick=()=>{
  if(!saving&&(phase==='battle'||phase==='learn')&&Date.now()-leaveAt>3000){
    leaveAt=Date.now();return say('Si sales sin guardar, pierdes la partida. Pulsa «Menú» otra vez para salir.');
  }
  leaveAt=0;reset();$('game').classList.add('hide');$('menu').classList.remove('hide');};
$('undo').onclick=()=>{clearTurnFail();if(historyStack.length){mine=historyStack.pop();render();}};
$('autofill').onclick=()=>{
  const filled=fillFleet(mine);
  if(filled){pushHistory();mine=filled;mine.sort((a,b)=>b.length-a.length);render();}
  else say('No se pudo completar desde esa posición; prueba a deshacer o vaciar.');
};
$('rand').onclick=()=>{pushHistory();mine=randomFleet();render();};
$('clear').onclick=()=>{if(mine.length){pushHistory();mine=[];render();}};
$('start').onclick=()=>{
  enemy=randomFleet();phase='battle';
  cursorCell={x:MIN<0?0:5,y:MIN<0?0:5};
  render();say('Tu turno: toca un punto');$('coord').focus();
};



function renderLearnQuiz(step){
  const q=$('learnQuiz');
  if(q.dataset.step===String(learnIdx))return;
  q.dataset.step=String(learnIdx);
  const ans=quadrantLabel(step.x,step.y);
  const opts=['Cuadrante I (+, +)','Cuadrante II (−, +)','Cuadrante III (−, −)','Cuadrante IV (+, −)','Eje X','Eje Y','Origen (0, 0)'];
  const shortOpts=step.min===0
    ?['Cuadrante I (+, +)','Eje X','Eje Y','Origen (0, 0)']
    :opts;
  q.classList.remove('hide');
  q.innerHTML=`<span>¿Dónde está? (opcional):</span>`+shortOpts.map(o=>`<button type="button" data-q="${o}">${o}</button>`).join('');
  q.querySelectorAll('button').forEach(btn=>btn.onclick=()=>{
    q.querySelectorAll('button').forEach(b=>b.classList.remove('ok','err'));
    btn.classList.add(btn.dataset.q===ans?'ok':'err');
  });
}

/* --- COMUNICACIÓN CON STREAMLIT --- */
let duelSetup=false,myCodeText='',waiting=null;
const toStreamlit=(type,data)=>window.parent.postMessage({isStreamlitMessage:true,type,...data},'*');
function ask(request,done){
  const n=`${Date.now()}-${Math.random()}`;
  waiting={n,done};
  toStreamlit('streamlit:setComponentValue',{value:{n,...request},dataType:'json'});
  setTimeout(()=>{if(waiting&&waiting.n===n){waiting=null;done({error:'No hay respuesta del servidor. Inténtalo otra vez.'});}},8000);
}
window.addEventListener('message',e=>{
  if(!e.data||e.data.type!=='streamlit:render')return;
  const reply=e.data.args.reply;
  if(reply&&waiting&&reply.n===waiting.n){const done=waiting.done;waiting=null;done(reply);}
});
toStreamlit('streamlit:componentReady',{apiVersion:1});

// Altura fija: no observar el DOM ni recalcular scrollHeight.
loadPrefs();
renderStatsMenu();
syncPrefButtons();
function fitFrame(){
  let h=1000;
  try{h=window.parent.innerHeight-16;}catch(_){h=screen.availHeight-120;}
  toStreamlit('streamlit:setFrameHeight',{height:Math.max(480,Math.min(1100,h))});
}
fitFrame();
try{window.parent.addEventListener('resize',fitFrame);}catch(_){}

/* --- DUELO COLOCANDO LOS BARCOS --- */
function startPlacedSetup(plane){
  adventure=false;
  [MIN,MAX]=plane;FLEET=MIN===-10?BIG_FLEET:CLASSIC_FLEET;
  reset();duelSetup=true;rivalName='Compañero';rivalAvatar='🧑';
  showDuelScreen(false);$('menu').classList.add('hide');$('game').classList.remove('hide');
  render();
}
function createMyCode(){
  if(mine.length<FLEET.length)return;
  say('Creando tu código…');
  ask({action:'save',min:MIN,max:MAX,fleet:mine,name:profile.name,avatar:profile.avatar},reply=>{
    if(!duelSetup)return;
    if(reply.error)return say(reply.error);
    myCodeText=reply.code;$('myCode').textContent=reply.code;$('rivalCode').value='';$('codeError').textContent='';
    $('codeBox').classList.remove('hide');$('rivalCode').focus({preventScroll:true});
  });
}
function joinRival(){
  const code=$('rivalCode').value.trim().toUpperCase();
  if(code.length!==4)return $('codeError').textContent='El código tiene 4 caracteres.';
  if(code===myCodeText)return $('codeError').textContent='Ese es tu código. Escribe el de tu compañero.';
  $('codeError').textContent='Buscando…';
  ask({action:'find',code},reply=>{
    if(!duelSetup)return;
    if(reply.error)return $('codeError').textContent=reply.error;
    if(reply.min!==MIN||reply.max!==MAX)return $('codeError').textContent='Tu compañero ha elegido otro plano. Volved a colocar en el mismo.';
    const own=mine.map(sh=>sh.map(c=>[...c]));
    reset();
    duel=true;mine=own;enemy=reply.fleet;
    me=myCodeText<code?1:2;turn=1;duelLog=[];duelCodeText=[myCodeText,code].sort().join('-');
    rivalName=reply.name||'Compañero';rivalAvatar=AVATARS.includes(reply.avatar)?reply.avatar:'🧑';
    phase='battle';$('duelUndo').classList.remove('hide');
    render();sayTurn(me===1?'Empiezas tú. ':'Empieza tu compañero. ');
  });
}
const startBattle=$('start').onclick;
$('start').onclick=e=>duelSetup?createMyCode():startBattle.call($('start'),e);
$('placedStart').onclick=()=>startPlacedSetup($('placedPlane').value.split(',').map(Number));
$('rivalGo').onclick=joinRival;
$('rivalCode').onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();e.stopPropagation();joinRival();}};
$('codeCancel').onclick=()=>$('codeBox').classList.add('hide');
</script></body></html>"""

# --- Componente de ida y vuelta: la misma página, escrita en una carpeta ---
@st.cache_resource
def component_folder(html):
    folder = Path(tempfile.mkdtemp())
    (folder / "index.html").write_text(html, encoding="utf-8")
    return str(folder)


# --- Memoria compartida por todos los jugadores: código -> flota ---
@st.cache_resource
def fleet_store():
    return {}, threading.Lock()


ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"  # sin O/0 ni I/1/L
CLASSIC = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]
BIG = [5, 4, 4, 3, 3, 3, 2, 2, 2, 2]


def clean_fleet(fleet, low, high):
    """Devuelve la flota ordenada si cumple las reglas; si no, lanza ValueError."""
    if (low, high) not in ((0, 10), (-5, 5), (-10, 10)):
        raise ValueError("plano")
    ships = sorted(
        (sorted((int(x), int(y)) for x, y in ship) for ship in fleet),
        key=len, reverse=True)
    if [len(ship) for ship in ships] != (BIG if low == -10 else CLASSIC):
        raise ValueError("flota")
    taken = []
    for ship in ships:
        x0, y0 = ship[0]
        flat = [(x0 + i, y0) for i in range(len(ship))]
        upright = [(x0, y0 + i) for i in range(len(ship))]
        if ship not in (flat, upright):
            raise ValueError("barco")
        for x, y in ship:
            if not (low <= x <= high and low <= y <= high):
                raise ValueError("fuera")
            if any(abs(x - a) < 2 and abs(y - b) < 2 for a, b in taken):
                raise ValueError("se tocan")
        taken += ship
    return ships


def answer(request):
    store, lock = fleet_store()
    with lock:
        limit = time.time() - 3 * 3600  # los códigos caducan a las 3 horas
        for old in [c for c, v in store.items() if v["time"] < limit]:
            del store[old]
        if request.get("action") == "save":
            try:
                low, high = int(request["min"]), int(request["max"])
                ships = clean_fleet(request["fleet"], low, high)
            except (KeyError, TypeError, ValueError):
                return {"error": "La flota no es válida."}
            code = "".join(secrets.choice(ALPHABET) for _ in range(4))
            while code in store:
                code = "".join(secrets.choice(ALPHABET) for _ in range(4))
            store[code] = {"fleet": ships, "min": low, "max": high, "time": time.time(),
                           "name": str(request.get("name", ""))[:16],
                           "avatar": str(request.get("avatar", ""))[:4]}
            return {"code": code}
        found = store.get(str(request.get("code", "")).upper())
        if not found:
            return {"error": "No existe ese código. Revisa las letras o pide uno nuevo."}
        return {k: found[k] for k in ("fleet", "min", "max", "name", "avatar")}


barquitos = components.declare_component("barquitos", path=component_folder(html_code))
request = barquitos(reply=st.session_state.get("reply"), key="barquitos", default=None)
if request and request.get("n") != st.session_state.get("done"):
    st.session_state["done"] = request["n"]
    st.session_state["reply"] = {"n": request["n"], **answer(request)}
    st.rerun()
