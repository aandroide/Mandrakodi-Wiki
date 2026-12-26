<button onclick="estraiMandraKodi()" style="background-color: #3f51b5; color: white; padding: 12px 24px; border: none; border-radius: 4px; font-size: 16px; font-weight: bold; cursor: pointer;">
  📦 Apri ed Estrai MandraKodi.zip
</button>

<div id="risultato-zip" style="margin-top: 20px;"></div>

<script>
async function estraiMandraKodi() {
  const box = document.getElementById('risultato-zip');
  box.innerHTML = '⏳ Caricamento libreria e file...';

  // Carica JSZip evitando il taglio del link
  if (!window.JSZip) {
    await new Promise((resolve, reject) => {
      const s = document.createElement('script');
      s.src = 'https://' + 'https://cloudflare.com';
      s.onload = resolve;
      s.onerror = () => reject(new Error('Impossibile caricare JSZip'));
      document.head.appendChild(s);
    });
  }

  // Ricompone l'URL completo della tua Release senza che venga troncato
  const base = 'https://' + 'https://github.com';
  const path = '/releases/download/files/MandraKodi.zip';
  const urlRelease = base + path;

  // Proxy CORS alternativo (allorigins) che supporta i reindirizzamenti di GitHub
  const proxyUrl = 'https://' + 'api.allorigins.win/raw?url=' + encodeURIComponent(urlRelease);

  try {
    const response = await fetch(proxyUrl);
    if (!response.ok) throw new Error('HTTP ' + response.status);
    
    const blob = await response.blob();
    const zip = await JSZip.loadAsync(blob);

    let html = '<h4>Contenuto estratto (clicca per scaricare il singolo file):</h4><ul>';
    
    for (const [nomeFile, fileObj] of Object.entries(zip.files)) {
      if (!fileObj.dir) {
        const contenuto = await fileObj.async('blob');
        const linkDownload = URL.createObjectURL(contenuto);
        html += `<li><a href="${linkDownload}" download="${nomeFile.split('/').pop()}">${nomeFile}</a></li>`;
      }
    }
    html += '</ul>';
    box.innerHTML = html;

  } catch (errore) {
    box.innerHTML = '❌ Errore: ' + errore.message;
  }
}
</script>
