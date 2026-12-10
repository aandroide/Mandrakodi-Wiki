layout: page
title: Segnalazioni
[:material-face-agent: Torna ad Assistenza](../ask_help.md){ .md-button .md-button--primary }  [:material-home: Torna alla Home](../index.md){ .md-button .md-button--primary } [:material-comment-question: FAQ](../ask_help.md){ .md-button .md-button--primary }


!!! tip "Segnalazioni"
    Da questa pagina è possibile inviare segnalazioni oltre che monitorarne lo stato.<br>Ad ogni apertura viene caricato la tabella "Segnalazioni Attive" con le segnalazioni eventualmente aperte, mentre quando risolte vengono automaticamente eliminate dall'elenco.<br>Non esiste una tempistica certa in merito alla risoluzione della segnalazione stessa, dipende dalla complessità in base a cambiamenti/contromisure della fonte da cui l'addon attinge facendo l'estrapolazione.

!!! warning "ATTENZIONE"
    Le segnalazioni vanno fatte solamente quando è **TUTTA LA SEZIONE** non funzionante/accessibile con riportato errore addon e NON per alcuni link non funzionanti (un singolo link, tra tutti quelli presenti, può avere il flusso offline)<br> N.B.: **prima di inviare** la segnalazione, **testare bene** la sezione che presenta errore:<br>- svuotare cache Kodi<br>- dalla sezione "Help Me", cliccare "Update Code" per verificare eventuale aggiornamento addon<br>- verificare di avere correttamente [modificato i DNS sul router](../guide/dns.md#dnsrouter) se possibile o [modificato DNS sul singolo device](../guide/dns.md#dnsdispositivo) su cui è installato Kodi<br> - effettuare <a href="https://dnsleaktest.com" target="_blank">test dns</a> (selezionare "Extended test" e attendere, deve segnare ISP con nome dei dns impostati)<br>- testare sezione da differenti connessioni (fissa/mobile).

!!! important "Inviare una nuova segnalazione"
    - Per inviare una segnalazione serve un account GitHub (gratuito): il pulsante "Invia Nuova Segnalazione" apre il modulo su GitHub, dove si accede con il proprio account.
    - Nel modulo compilare tutti i campi obbligatori: controlli preliminari, sezione, dispositivo e conferma finale. La nazione va scelta solo per Sport > Liste Canali > MPD (Nazioni).
    - Prima di aprire il modulo il pulsante verifica in automatico i DNS: la segnalazione si puo inviare solo con i DNS suggeriti dalla wiki (Cloudflare o OpenDNS), altrimenti viene spiegato il motivo.
- La segnalazione resta associata al proprio nome utente GitHub, che compare nella colonna "Segnalato da".
    - Eventuali segnalazioni gia presenti non vengono registrate di nuovo: la segnalazione doppia viene chiusa in automatico.
    - Dopo l'invio, ricaricare questa pagina per vedere la segnalazione nella tabella "Segnalazioni Attive".
    - Stati: **In attesa** appena aperta, **In lavorazione** quando viene presa in carico, **Offline** se la fonte risulta chiusa o non gestibile dall'addon. Le segnalazioni risolte spariscono dall'elenco.

<style>
  .ticket-container { max-width: 800px; margin: 0 auto; font-family: Arial, sans-serif; color: #fff; }
  .ticket-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; flex-wrap: wrap; gap: 10px; }


  /* Contenitore responsivo per lo scroll orizzontale su Mobile */
  .table-responsive {
    width: 100%;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    margin-bottom: 30px;
    border-radius: 8px;
  }

  .ticket-table { width: 100%; border-collapse: collapse; text-align: left; background: #1e1e1e; color: #fff; border-radius: 8px; overflow: hidden; }
  .ticket-table th, .ticket-table td { padding: 10px; border-bottom: 1px solid #333; }
  .ticket-table th { background: #333; font-size: 14px; white-space: nowrap; }
  .ticket-table td { font-size: 14px; }

  .ticket-form { background: #252526; padding: 20px; border-radius: 8px; }
  .btn-submit { display: block; box-sizing: border-box; width: 100%; padding: 12px; background: #107c41; color: white !important; border: none; border-radius: 4px; font-weight: bold; cursor: pointer; font-size: 16px; text-align: center; text-decoration: none; }
  .btn-submit:hover { background: #0d6a37; }
  .btn-refresh { padding: 6px 12px; background: #252526; color: #fff; border: 1px solid #555; border-radius: 4px; cursor: pointer; font-size: 14px; display: none; align-items: center; gap: 5px; }
  .btn-refresh:hover { background: #333; }

  /* OTTIMIZZAZIONI MOBILE */
  @media screen and (max-width: 600px) {
    .ticket-table th, .ticket-table td {
      padding: 8px 6px;
      font-size: 12px;
    }
    .badge-tag {
      font-size: 11px;
      padding: 2px 5px !important;
      display: inline-block;
    }
  }
</style>

<div class="ticket-container">
  <div class="ticket-header">
    <h3>📋 Segnalazioni Attive</h3>
    <button id="btn-refresh-list" class="btn-refresh">🔄 Aggiorna Elenco</button>
  </div>


  <div class="table-responsive">
    <table class="ticket-table">
      <thead>
        <tr>
          <th>Data</th>
          <th>Sezione</th>
          <th>Contenuto</th>
          <th>Problema</th>
          <th>Segnalato da</th>
          <th>Stato</th>
        </tr>
      </thead>
      <tbody id="tabella-segnalazioni">
        <tr><td colspan="6" style="text-align: center; padding: 15px;">Caricamento in corso...</td></tr>
      </tbody>
    </table>
  </div>


  <div class="ticket-form">
    <h3>📌 Invia Nuova Segnalazione</h3>
    <p>Il modulo si apre su GitHub: accedi con il tuo account, compila i campi e premi Create per inviare.</p>
    <a id="btn-invia" class="btn-submit" href="../verifica-dns.html">Invia Nuova Segnalazione</a>

  </div>
</div>

<script>
(function() {
  var REPO = "campipaolo/Mandrakodi-Wiki";

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function haEtichetta(i, nome) {
    return (i.labels || []).some(function(l) { return l.name === nome; });
  }

  // Offline: chiusa a mano con "Close as not planned". Le doppie e quelle con DNS non conformi
  // sono chiuse allo stesso modo dal bot, quindi si escludono.
  function isOffline(i) {
    return i.state === "closed" && i.state_reason === "not_planned" &&
      !haEtichetta(i, "duplicata") && !haEtichetta(i, "dns non conformi");
  }

  function init() {
    document.getElementById("btn-refresh-list").addEventListener("click", loadReports);
    loadReports();
  }

  function loadReports() {
    var btnRefresh = document.getElementById("btn-refresh-list");
    var label = btnRefresh ? btnRefresh.textContent : "";
    if (btnRefresh) {
      btnRefresh.disabled = true;
      btnRefresh.textContent = "Aggiornamento...";
    }

    var api = "https://api.github.com/repos/" + REPO + "/issues?state=all&per_page=100&labels=" +
      encodeURIComponent("sezione non funzionante");

    // GitHub restituisce al massimo 100 segnalazioni per pagina: si leggono tutte, comprese le chiuse.
    function leggiPagina(n, finora) {
      return fetch(api + "&page=" + n, { cache: "no-cache", headers: { "Accept": "application/vnd.github+json" } })
        .then(function(res) { return res.json(); })
        .then(function(list) {
          if (!Array.isArray(list)) return list;
          var tutte = finora.concat(list);
          return list.length === 100 && n < 10 ? leggiPagina(n + 1, tutte) : tutte;
        });
    }

    leggiPagina(1, [])
      .then(function(list) {
        if (!Array.isArray(list)) {
          renderReportsError();
          return;
        }
        var items = list
          .filter(function(i) { return !i.pull_request && (i.state === "open" || isOffline(i)); })
          .map(function(i) {
            var t = (i.title || "").replace(/^\[Segnalazione\]\s*/, "");
            var parts = t.split(" > ");
            return {
              data: new Date(i.created_at).toLocaleDateString("it-IT"),
              sezione: parts.slice(0, 2).join(" > "),
              contenuto: parts.slice(2).join(" > ") || parts[1] || "",
              problema: "INTERA sezione non funzionante",
              utente: (i.user && i.user.login) || "",
              link: i.html_url || "",
              stato: isOffline(i) ? "Offline" : haEtichetta(i, "in lavorazione") ? "In lavorazione" : "In attesa"
            };
          });
        renderReports(items);
      })
      .catch(function(err) {
        console.error("Errore caricamento segnalazioni:", err);
        renderReportsError();
      })
      .finally(function() {
        if (btnRefresh) {
          btnRefresh.disabled = false;
          btnRefresh.textContent = label;
        }
      });
  }

  function renderReports(data) {
    var tbody = document.getElementById('tabella-segnalazioni');
    var btnRefresh = document.getElementById("btn-refresh-list");
    if (!tbody) return;

    tbody.innerHTML = '';
    
    if (btnRefresh) {
      btnRefresh.style.display = "none";
      btnRefresh.disabled = false;
      btnRefresh.textContent = "🔄 Aggiorna Elenco";
    }
    
    if (!data || data.length === 0) {
      tbody.innerHTML = '<tr><td colspan="6" style="text-align: center; color: #4caf50; font-weight: bold; background: #1b3e20; padding: 15px;">✅ Nessuna segnalazione aperta al momento.</td></tr>';
      return;
    }
    
    data.forEach(function(item) {
      var st = (item.stato || '').toUpperCase();
      var bgStyle = "background: #ff9800; color: #000;";
    
      if (st === "OFFLINE") {
        bgStyle = "background: #d32f2f; color: #fff;";
      } else if (st === "IN LAVORAZIONE") {
        bgStyle = "background: #0288d1; color: #fff;";
      }
    
      tbody.innerHTML += '<tr>' +
        '<td>' + esc(item.data) + '</td>' +
        '<td><span class="badge-tag" style="background: #444; padding: 3px 8px; border-radius: 4px;">' + esc(item.sezione) + '</span></td>' +
        '<td><strong>' + esc(item.contenuto) + '</strong></td>' +
        '<td>' + esc(item.problema) + '</td>' +
        '<td><a href="' + esc(item.link) + '" target="_blank" rel="noopener" title="Apri la segnalazione su GitHub">' + esc(item.utente) + '</a></td>' +
        '<td><span class="badge-tag" style="' + bgStyle + ' padding: 3px 8px; border-radius: 4px; font-weight: bold;">' + esc(item.stato || 'In attesa') + '</span></td>' +
      '</tr>';
    });

  }

  function renderReportsError() {
    var tbody = document.getElementById('tabella-segnalazioni');
    var btnRefresh = document.getElementById("btn-refresh-list");
    if (btnRefresh) {
      btnRefresh.style.display = "inline-flex";
      btnRefresh.disabled = false;
      btnRefresh.textContent = "🔄 Aggiorna Elenco";
    }
    if (tbody) {
      tbody.innerHTML = '<tr><td colspan="6" style="text-align: center; color: #ff5252; padding: 15px;">⚠️ Impossibile caricare l\'elenco. Riprova con il tasto in alto.</td></tr>';
    }
  }

  if (document.readyState === "complete" || document.readyState === "interactive") {
    setTimeout(init, 1);
  } else {
    document.addEventListener("DOMContentLoaded", init);
  }
})();
</script>
