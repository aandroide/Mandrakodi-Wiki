[:material-book-open-page-variant: Torna alle Guide](../guide/tutorials.md){ .md-button .md-button--primary }  [:material-home: Torna alla Home](../index.md){.md-button .md-button--primary}  [:material-face-agent: Assistenza](../ask_help.md){ .md-button .md-button--primary }

------

!!! tip "Impostazioni Kodi"
    **Settaggi consigliati** per migliori prestazioni dei vari flussi video 

!!! warning "Attenzione"
    Si ricorda che, in ogni caso, **si tratta di flussi reperiti nel web e non fonti ufficiali** e che impostazioni consigliate non garantiscono stabilità e visione perfetta

------

!!! important "Flussi MPD"
     <span id="mpd"></span>I link MDP sfruttano la libreria di kodi "**inputstream-adaptive**" che *regola automaticamente* la risoluzione video del flusso a seconda della propria connessione e del dispositivo <br> E' possibile sia impostare dei valori min/max sia **selezionare** una **risoluzione video** a piacimento tra quelle disponibili per ogni flusso video<br> N.B.: questi link **sono fruibili solo con il player interno di kodi**, i players esterni non li gestiscono

??? info "Impostazioni Flussi MPD"
    **Avviare Kodi**

    * Impostazioni, "Addon", "I miei addon", "**Lettore Video Inputstream**", Inputstream Adaptive" 
    * "Lettore Video Inputstream", "Inputstream Adaptive", "**Configura**"
    * Tipo selezione del flusso: "**OSD manuale**"
    * Risoluzione massima:  "1080p"
    * Risoluzione massima per video DRM:  "1080p"
    * Premere "OK" per confermare [(Foto)](../images/kodi_inputstream_adaptive.png){ target="_blank" }

!!! warning "Come cambiare risoluzione video"
    Mentre si è in *play*, tasto centrale del telecomando o toccare touch smartphone <br> In basso a destra icona a forma di ingranaggio, "impostazioni video", "traccia video' <br> Si apre finestra con **elenco** delle varie **risoluzioni video disponibili** da poter selezionare

------

!!! important "Flussi DaddyLive"
    I canali **DaddyLive**, utilizzano il plugin **inputstream.ffmpegdirect**.
    Questo plugin, di default, utilizza la funzione **TimeShift** per permettere il **riavvolgimento** della live<br>  Per farlo, salva dei file nella cartella di Kodi che vengono cancellati quando si ferma il video. <br>  Su device con poca memoria (esempio la FireStick), può creare problemi 

??? info "Impostazioni Flussi DaddyLive"
    **Avviare Kodi**

    * Tenere premuto/tasto destro su icona dell'addon Mandrakodi 
    * "Impostazioni"
    * Sezione "**Personal List**" poi "**app02**"
    * All'interno scrivere "no_time_shift"
    * Premere "OK" per confermare [(Foto)](../images/daddylive_no_time_shift.jpg){ target="_blank" }
    * Uscire da Kodi e rientrare

------

!!! important "Buffer/Cache"
    Kodi ha un suo sistema interno per gestire **cache con modalità buffer** per impostare una dimensione memoria per varie tipologie di flussi online/locali

??? info "Impostazioni Buffer/Cache"
    **Avviare Kodi**

    * Impostazioni, "**Servizi**"
    * In basso a sinistra cliccare sul pulsante "Base" fino a selezionare "Esperto"
    * Sulla sinistra compare il menu "**Cache**"
    * Modalità Buffer: selezionare "Buffer di tutti i file system di rete"
    * Dimensione Memoria: provare valori tra "48 MB" e "128 MB" per non saturare ram libera
    * Fattore di lettura: provare valori tra 4 e 5 
    * Premere "OK" per confermare [(Foto)](../images/Kodi_cache.png){ target="_blank" }
    * Uscire da Kodi e rientrare

!!! warning "Attenzione"
    Si ricorda che, in ogni caso, **quando il server della fonte è sovraccarico il buffering persiste comunque**

------

!!! important "Accelerazione Video"
    Se Kodi si chiude e va in crash alla riproduzione di video, stabilizzazione di flussi video pesanti e/o le liste IPTV instabili sui vecchi hardware

??? info "Accelerazione Hardware"
    **Avviare Kodi**

    * Impostazioni, "**Lettore**"
    * In basso a sinistra cliccare sul pulsante "Base" fino a selezionare "Esperto"
    * Menù "Video", disattivare "Consenti accelerazione hardware - MediaCodec (Surface)"
    * Tenere attiva voce "MediaCodec standard"
    * Uscire da Kodi e rientrare





