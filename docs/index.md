# **Benvenuti nella Wiki ufficiale di <span class="natale-wordmark">MandraKodi<span class="natale-cappello" aria-hidden="true"><span class="natale-pompon"></span></span></span>**

<!-- Natale: esclusivamente nella Home, fino al 6 gennaio 2027 incluso. -->
<div id="natale-neve" class="natale-neve" aria-hidden="true">
  <span class="natale-fiocco" style="left:4%;top:8%;font-size:12px;animation-duration:17s;animation-delay:-4s"><i></i></span>
  <span class="natale-fiocco" style="left:13%;top:56%;font-size:17px;animation-duration:21s;animation-delay:-12s"><i></i></span>
  <span class="natale-fiocco" style="left:22%;top:18%;font-size:13px;animation-duration:16s;animation-delay:-7s"><i></i></span>
  <span class="natale-fiocco" style="left:30%;top:70%;font-size:19px;animation-duration:23s;animation-delay:-19s"><i></i></span>
  <span class="natale-fiocco" style="left:39%;top:40%;font-size:12px;animation-duration:20s;animation-delay:-9s"><i></i></span>
  <span class="natale-fiocco" style="left:47%;top:5%;font-size:16px;animation-duration:19s;animation-delay:-3s"><i></i></span>
  <span class="natale-fiocco" style="left:55%;top:78%;font-size:13px;animation-duration:24s;animation-delay:-15s"><i></i></span>
  <span class="natale-fiocco" style="left:65%;top:28%;font-size:18px;animation-duration:18s;animation-delay:-7s"><i></i></span>
  <span class="natale-fiocco" style="left:73%;top:58%;font-size:14px;animation-duration:22s;animation-delay:-14s"><i></i></span>
  <span class="natale-fiocco" style="left:81%;top:12%;font-size:12px;animation-duration:17s;animation-delay:-2s"><i></i></span>
  <span class="natale-fiocco" style="left:90%;top:69%;font-size:19px;animation-duration:23s;animation-delay:-18s"><i></i></span>
  <span class="natale-fiocco" style="left:96%;top:35%;font-size:13px;animation-duration:21s;animation-delay:-8s"><i></i></span>
</div>

<script>
(function () {
  var livello = document.getElementById("natale-neve");
  if (!livello) return;
  var cappello = document.querySelector(".natale-cappello");
  // 7 gennaio 2027, ore 00:00 in Italia (CET, UTC+1).
  var scadenza = Date.UTC(2027, 0, 6, 23);
  var timer;

  function aggiornaNatale() {
    clearTimeout(timer);
    var restante = scadenza - new Date().getTime();
    if (restante > 0) {
      livello.classList.add("natale-attiva");
      if (cappello) cappello.classList.add("natale-attiva");
      timer = setTimeout(aggiornaNatale, Math.min(restante, 2147483647));
    } else {
      livello.classList.remove("natale-attiva");
      if (cappello) cappello.classList.remove("natale-attiva");
    }
    if (document.hidden) livello.classList.add("natale-pausa");
    else livello.classList.remove("natale-pausa");
  }

  aggiornaNatale();
  document.addEventListener("visibilitychange", aggiornaNatale);
  window.addEventListener("pageshow", aggiornaNatale);
})();
</script>

![icon](images/icon.gif)



<style>
/* Natale: cappello statico e neve automatica nella sola Home, fino al 6 gennaio incluso. */
.natale-wordmark { display: inline-block; white-space: nowrap; }
.natale-cappello {
  position: relative; display: none; width: 43px; height: 36px;
  margin-left: 4px; vertical-align: middle; transform: rotate(12deg);
  pointer-events: none;
}
.natale-cappello.natale-attiva { display: inline-block; }
.natale-cappello::before {
  content: ""; position: absolute; left: 7px; top: 0; width: 0; height: 0;
  border-left: 16px solid transparent; border-right: 14px solid transparent;
  border-bottom: 28px solid #c71d35; transform: rotate(-17deg);
  transform-origin: 50% 100%;
}
.natale-cappello::after {
  content: ""; position: absolute; left: 2px; top: 24px; width: 40px;
  height: 10px; box-sizing: border-box; border: 1px solid #aeb8c2;
  border-radius: 6px; background: #fff;
}
.natale-pompon {
  position: absolute; left: 10px; top: -1px; width: 12px; height: 12px;
  box-sizing: border-box; border: 1px solid #aeb8c2; border-radius: 50%;
  background: #fff; z-index: 1;
}
/* Neve su tutta la Home: nessuna libreria esterna o canvas.
   Sui browser senza supporto per pointer-events non si mostra l'overlay. */
.natale-neve {
  display: none; position: fixed; top: 0; right: 0; bottom: 0; left: 0;
  overflow: hidden; pointer-events: none; z-index: 20;
}
@supports (pointer-events: none) {
  .natale-neve.natale-attiva { display: block; }
}
.natale-fiocco {
  position: absolute; display: block; width: 1em; height: 1em; opacity: .85;
  pointer-events: none;
}
.natale-fiocco::before, .natale-fiocco::after, .natale-fiocco i {
  content: ""; position: absolute; top: 0; left: 44%; width: 12%; height: 100%;
  background: #fff; border-radius: 1px; box-shadow: 0 0 1px 1px #8ea8c3;
  transform-origin: 50% 50%;
}
.natale-fiocco::after { transform: rotate(60deg); }
.natale-fiocco i { transform: rotate(-60deg); }
[data-md-color-scheme="slate"] .natale-fiocco::before,
[data-md-color-scheme="slate"] .natale-fiocco::after,
[data-md-color-scheme="slate"] .natale-fiocco i { box-shadow: 0 0 1px #455b79; }
@media (prefers-reduced-motion: no-preference) {
  .natale-neve.natale-attiva .natale-fiocco {
    top: -1.5em !important; animation-name: natale-neve-leggera;
    animation-timing-function: linear; animation-iteration-count: infinite;
  }
  @keyframes natale-neve-leggera {
    0% { transform: translate(0, 0) rotate(0deg); }
    100% { transform: translate(24px, calc(100vh + 36px)) rotate(90deg); }
  }
}
@media (prefers-reduced-motion: reduce) { .natale-fiocco { animation: none !important; } }
.natale-pausa .natale-fiocco { animation-play-state: paused !important; }
@media (max-width: 680px) {
  .natale-fiocco:nth-child(n+7) { display: none; }
  .natale-fiocco:nth-child(1) { left: 5% !important; }
  .natale-fiocco:nth-child(2) { left: 21% !important; }
  .natale-fiocco:nth-child(3) { left: 37% !important; }
  .natale-fiocco:nth-child(4) { left: 53% !important; }
  .natale-fiocco:nth-child(5) { left: 69% !important; }
  .natale-fiocco:nth-child(6) { left: 85% !important; }
}
/* Fine decorazione natalizia. */

.cal-bar {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  margin: 15px 0;
  background: linear-gradient(180deg, rgba(150,150,150,0.10), rgba(150,150,150,0.04));
  border: 1px solid rgba(150, 150, 150, 0.25);
  border-radius: 10px;
  padding: 12px 16px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.cal-bar-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  flex-wrap: wrap;
  font-size: 14px;
}

.cal-badge {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 6px 13px;
  border-radius: 20px;
  font-weight: 700;
  font-size: 13.5px;
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid rgba(150, 150, 150, 0.3);
  color: inherit;
  white-space: nowrap;
}

.cal-badge .dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: currentColor;
  display: inline-block;
}

.cal-badge-live { color: #ff6659; border-color: rgba(224, 0, 0, 0.35); }
.cal-badge-attesa { color: #ffb74d; border-color: rgba(255, 160, 0, 0.35); }
.cal-badge strong { color: inherit; }

.cal-bar-row {
  display: flex;
  gap: 8px;
}

.cal-select {
  flex: 1;
  min-width: 0;
  background: rgba(150, 150, 150, 0.08);
  border: 1px solid rgba(150, 150, 150, 0.3);
  color: inherit;
  border-radius: 8px;
  padding: 9px 10px;
  font-size: 14px;
  font-weight: 600;
}

.cal-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 8px 16px;
  border-radius: 20px;
  font-size: 14px;
  font-weight: 700;
  text-decoration: none;
  background: #1976d2;
  color: #ffffff !important;
  white-space: nowrap;
}

.cal-btn:hover { background: #1565c0; }

.cal-loading { font-size: 13px; opacity: 0.6; }
</style>

<div id="cal-bar" class="cal-bar">
  <span class="cal-loading">⏳ Caricamento eventi...</span>
</div>

<script>
(function () {
  // Un solo file con tutti gli sport, gia' diviso in cartelle (Oggi, Motori, Calcio, ...)
  const CALENDARIO_URL = "https://raw.githubusercontent.com/campipaolo/Livesoccer/refs/heads/master/output/calendario_sport.json";
  const PAGINA = "calendario/sport/";
  const DURATA = { prove: 75, qualifiche: 75, sprint_quali: 60, sprint: 60, gara: 150, evento: 150 };
  const ICONE = { "Oggi": "📅", "Motori": "🏎️", "Calcio": "⚽", "Tennis": "🎾", "Basket": "🏀", "Volley": "🏐", "Altri sport": "🏅" };
  const slug = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");

  function badge(cls, label, count) {
    return `<span class="cal-badge ${cls}"><span class="dot"></span>${label} <strong>${count}</strong></span>`;
  }

  async function aggiornaBarra() {
    const bar = document.getElementById("cal-bar");
    try {
      const res = await fetch(CALENDARIO_URL, { cache: "no-store" });
      if (!res.ok) throw new Error("HTTP " + res.status);
      const json = await res.json();
      const adesso = new Date();
      let live = 0;
      // eventi non ancora finiti, calcolati adesso: il totale scende da solo durante il giorno
      const attivi = cart => (cart.eventi || (cart.sottocartelle || []).flatMap(sub => sub.eventi)).filter(ev => {
        const fine = new Date(new Date(ev.inizio).getTime() + (DURATA[ev.sessione] || 135) * 60000);
        return adesso <= fine;
      }).length;
      const totaleAttivi = (json.cartelle || []).filter(c => c.nome !== "Oggi").reduce((n, c) => n + attivi(c), 0);
      for (const cart of json.cartelle || []) {
        if (cart.nome === "Oggi") continue;
        for (const sub of cart.sottocartelle || []) for (const ev of sub.eventi) {
          const inizio = new Date(ev.inizio);
          const fine = new Date(inizio.getTime() + (DURATA[ev.sessione] || 135) * 60000);
          if (adesso >= inizio && adesso <= fine) live++;
        }
      }
      const opzioni = (json.cartelle || []).map(c =>
        `<option value="${PAGINA}#${slug(c.nome)}">${ICONE[c.nome] || ""} ${c.nome} (${attivi(c)})</option>`).join("");

      bar.innerHTML = `
        <div class="cal-bar-top">
          <span>🏆 <strong>${totaleAttivi}</strong> eventi nel calendario</span>
          ${badge("cal-badge-live", "Live", live)}
        </div>
        <div class="cal-bar-row">
          <select class="cal-select" onchange="if(this.value) window.location.href=this.value;">
            <option value="">Scegli una categoria…</option>
            <option value="${PAGINA}#live">🔴 Live (${live})</option>
            ${opzioni}
          </select>
          <a href="${PAGINA}" class="cal-btn">Apri calendario ›</a>
        </div>
      `;
    } catch (e) {
      bar.innerHTML = `<a href="${PAGINA}" class="cal-btn">🏆 Apri il calendario</a>`;
      console.error("Errore calendario", e);
    }
  }

  aggiornaBarra();
  setInterval(aggiornaBarra, 60000);
})();
</script>

------

!!! tip "MandraKodi"
    MandraKodi è un addon che sfrutta dei BOT automatizzati per recuperare, in rete, link di flussi streaming da visualizzare con il player di Kodi e/o con un player esterno. <br>I BOT, per il recupero dei dati, utilizzano la tecnica del Web Scraping (estrazione di dati da un sito webper mezzo di programmi software che simulano la navigazione umana)

!!! danger "Qualità e stabilità"
    La qualità è la stabilità di questi link dipendono esclusivamente dal server che li trasmette.  <br>Molti server (soprattutto quelli che trasmettono eventi live sul web), quando le richieste aumentano, *abbassano la qualità* per *guadagnare sulla stabilità*. <br>Altri, invece, **raggiunta una soglia di banda**, cominciano a dare **problemi di blocchi continui** (il server non riesce a trasmettere la quantità necessaria di “informazioni” per permettere una visione fluida)

------

<div class="segnalazioni-widget">
  <a href="segnalazioni/ticket_issue/" class="cal-btn">Segnalazioni ›</a>
</div>

<style>
/* Stesso riquadro delle barre del calendario qui sopra, con il solo pulsante alla pagina Segnalazioni. */
.segnalazioni-widget {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  background: linear-gradient(180deg, rgba(150,150,150,0.10), rgba(150,150,150,0.04));
  border: 1px solid rgba(150, 150, 150, 0.25);
  border-radius: 10px;
  padding: 12px 16px;
  margin: 15px 0;
}
</style>

------

[:material-cog-box: Installazione ](installazione/install.md){.md-button .md-button--primary} [:material-book-open-page-variant: Guide ](guide/tutorials.md){.md-button .md-button--primary} [:material-comment-question: FAQ ](faq/faq.md){.md-button .md-button--primary} [:material-face-agent: Assistenza](ask_help.md){ .md-button .md-button--primary } 
