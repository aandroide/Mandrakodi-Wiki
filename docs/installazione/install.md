[:material-home: Torna alla Home](../index.md){.md-button .md-button--primary}  [:material-face-agent: Assistenza](..//ask_help.md){ .md-button .md-button--primary } 

------

!!! warning "Importante"
    Qualora Kodi fosse **pre installato** (es. da Store app del dispositivo) senza essere certi se installato con installer preso da proprio sito web, disinstallare e procedere seguendo istruzioni di seguito a seconda del Sistema Operativo 

!!! danger "Attenzione"
    Per un pieno funzionamento di Kodi con tutte le sue dipendenze corrette, **scaricare Kodi dal proprio sito** per i vari Sistemi Operativi seguendo i passaggi sotto riportati

------

!!! success "Fase 1 - Installazione Kodi"
    **Installare** Kodi su Windows/maOS/Linux/Android/iOS/Chiavette/Tv/Box/Firestick

??? info "Kodi per Windows"
    **Installer per Windows**

    * <a href="https://kodi.tv/download/windows/" target="_blank">Windows</a> 
    * Selezionare sezione "**Recommended**"
    * Scaricare Installer 64bit (**NON** Windows Store)

??? info "Kodi per Android Smarthpone/Tablet/Chiavette/Tv/Box/Firestick"
    **Installer per Android Smarthpone/Tablet/Chiavette/Tv/Box/Firestick**

    * <a href="https://kodi.tv/download/android/" target="_blank">Android/AndroidTv</a>
    * Selezionare sezione "**Recommended**"
    * Scaricare Installer ARMV7A 32bit - Chiavette/Tv/Box/Firestick Android 9 - 12 (Downloader: 4697031)<br>
      Scaricare installer ARMV8A 64bit - Smartphone/Tablet Android 12 - 16 (Downloader: 6753869)

??? info "Kodi per macOS"
    **Installer per macOS**

    * <a href="https://kodi.tv/download/macos/" target="_blank">macOS</a>
    * Selezionare sezione "**Recommended**"
    * Scaricare Installer Intel (x86_64) o ARM64

??? info "Kodi per iOS"
    **Guida con Esign**

    Come installare Kodi su iOS
    
    1. Che cos’è ESign?<br>
    	**ESign** è uno strumento per firmare file IPA e installare applicazioni su iPhone e iPad.
    
    2. Installare il profilo DNS
    	1. Apri **Safari** sull’iPhone.
    	2. Vai al sito [https://www.applejr.xyz/?m=1](https://www.applejr.xyz/?m=1)
    	3. Clicca su **AppleJrDNS**.
    	4. Scarica il profilo.
    	5. Quando iOS segnala che è stato scaricato un profilo, apri **Impostazioni**
    	6. Tocca **Profilo scaricato**
    	7. Controlla attentamente il nome dell’organizzazione e ciò che il profilo vuole configurare
    	8. Se sei sicuro della provenienza, procedi con l’installazione
    	9. In alternativa, puoi trovare il profilo da:
       **`Impostazioni` → `Generali` → `VPN e gestione dispositivo**
    
    3. Installare ESign
    	Dopo aver configurato il DNS
    	1. Vai alla pagina [https://api.khoindvn.eu.org/fSfJEA](https://api.khoindvn.eu.org/fSfJEA)
    	2. Apri la sezione **Esign**
    	3. Scegli una delle installazioni ESign disponibili
    	4. Tocca **Install**
    	5. Attendi che iOS completi l’installazione
    
    	**Nota:** Dopo l’installazione, potrebbe essere necessario autorizzare il certificato aziendale andando su:
    	***`Impostazioni` → `Generali` → `VPN e gestione dispositivo`***
    
    4. Autorizzare l’app
    	Se iOS non permette di aprire ESign
    	1. Vai in **Impostazioni**
    	2. Apri **Generali**
    	3. Vai in **VPN e gestione dispositivo**
    	4. Seleziona il profilo/certificato relativo all’app[cite
    	5. Verifica attentamente l’organizzazione indicata
    	6. Se riconosci e ti fidi del certificato, puoi procedere con l’autorizzazione
    
    	⚠️ **Attenzione:** Se compare un messaggio come *“Impossibile verificare l’integrità dell’app”*, non cercare semplicemente di aggirarlo installando certificati casuali: il certificato potrebbe essere stato revocato o non essere più valido
    
    5. Installare un file IPA
    	Una volta configurato ESign
    	1. Scarica il file `.ipa` di Kodi da qui: [https://kodiipa.com](https://kodiipa.com)
    	2. Apri **ESign**
    	3. Tocca i **tre puntini**
    	4. Seleziona **Import**
    	5. Cerca il file IPA nell’app **File**
    	6. Tocca il file
    	7. Conferma l’importazione
    
    	Il file dovrebbe comparire nella lista di ESign[cite
    
    6. Firmare l’IPA
    	1. Tocca il file IPA importato
    	2. Seleziona **Signature**
    	3. Apri **More Settings**
    	4. Se disponibile, abilita **Remove mobileprovision after signing**
    	5. Tocca **Signature**
    	6. Al termine della firma, tocca **Install**
    	7. Attendi il completamento dell’installazione
    
    7. Dopo l’installazione
    	Una volta terminata l’installazione
    	* L’app dovrebbe comparire sulla schermata **Home**
    	* Puoi provare ad aprirla
    	* Se iOS non la avvia, controlla: `Impostazioni` → `Generali` → `VPN e gestione dispositivo`
    	* Se il certificato è stato revocato, l’app potrebbe smettere di funzionare
    
    8. Problemi comuni
    
    	❌ “Integrity could not be verified”<br>
    	Di solito significa che iOS non riesce a verificare correttamente la firma dell’app<br>
    
    	**Possibili cause:**<br>
    	* Certificato revocato<br>
    	* Firma non valida;<br>
    	* Profilo/certificato non configurato correttamente;<br>
    	* IPA modificato o danneggiato<br>
    
    	❌ ESign non si installa<br>
    	Controlla che:<br>
    	1. Il profilo DNS sia stato installato correttamente;<br>
    	2. Il certificato utilizzato sia ancora valido;<br>
    	3. L’installazione non sia stata bloccata da iOS<br>
    
    	❌ L’app si installa ma non si apre<br>
    	Il certificato potrebbe essere stato revocato oppure l’IPA potrebbe essere incompatibile con il dispositivo/iOS<br>
    
    	❌ ESign smette improvvisamente di funzionare<br>
    	È possibile che il certificato utilizzato sia stato revocato<br>
    	Il sito stesso segnala che gli utenti ESign possono incontrare problemi di verifica e revoca<br>
    
    9. La cosa più importante: sicurezza 🛡️<br>
    	ESign può essere utile, ma il rischio principale non è necessariamente ESign in sé: **sono soprattutto i file IPA, i profili di configurazione e i certificati scaricati da fonti non ufficiali**<br>
    
    	Prima di installare qualcosa:<br>
    	* **Evita IPA** provenienti da fonti sconosciute;<br>
    	* **Controlla sempre** cosa stai installando;<br>
    	* **Non inserire mai** il tuo Apple ID o la password in siti che promettono certificati;<br>
    	* **Non installare** profili DNS che non riconosci;<br>
    	* **Non autorizzare** certificati Enterprise di organizzazioni sconosciute;<br>
    	* Per app importanti, **preferisci App Store** o metodi ufficiali Apple

??? info "Kodi per Linux"
    **Installer per Linux**

    Installer ufficiale tramite Flatpak (Distro NON basate su Snap)
     
    * <a href="https://flathub.org/en/apps/tv.kodi.Kodi" target="_blank">Linux</a>
    * Premere pulsante "Install" o installare dal proprio Store
    * Oppure da terminale digitare:
    <br>
    ```bash
    sudo flatpak install flathub tv.kodi.Kodi
    ```
    <br>
    
    Installer tramite Snap (Ubuntu e derivate con Snap)<br>
    * Da terminale digitare:
    <br>
    ```bash
    sudo snap install kodi-omega
    ```
    <br>
    
    Installer tramite ppa (Deb per Ubuntu e derivate)<br>
    N.B.: il ppa **non è ufficiale** ma mantenuto dallo sviluppatore, **non si garantisce continuità**<br>
    * Da terminale digitare:
    <br>
    ```bash
    sudo add-apt-repository ppa:ubuntuhandbook1/kodi
    ```
    <br>
    ```bash
    sudo apt update && sudo apt install kodi
    ```
    <br>
    ```bash
    sudo apt install kodi-inputstream-adaptive kodi-inputstream-ffmpegdirect kodi-pvr-iptvsimple
    ```
    <br>
    * Avviare Kodi, confermare attivazione delle dipendenze (senza modificare niente)

!!! warning "Server di Kodi non raggiungibili"
    Il sito di Kodi non si apre o il **Repository Ufficiale** non risponde? Prima di passare alla Fase 2, installare Kodi, YouTube e le altre dipendenze con questa guida:<br><br>
    [:material-book-open-page-variant: Server Kodi down](../guide/kodi_offline.md){ .md-button .md-button--primary }

------

!!! success "<span id="addon">Fase 2 - Installazione addon Mandrakodi</span>"
    Installare l'addon **Mandrakodi**

??? info "Mandrakodi"
    **Guida Installazione**

    * **Fase 1: Inserimento Sorgente**
      1. Cliccare sulla rotellina delle impostazioni:
    
         ![kodi_settings](../images/kodi_settings.jpg)
    
      2. Cliccare su **File**:
    
         ![kodi_settings](../images/kodi_file.jpg)
    
      3. Nella maschera che compare (Gestore File), cliccare su **Aggiungi sorgente**:
    
         ![kodi_source_add](../images/kodi_source_add.jpg)
    
      4. Nella maschera, cliccare su **Nessuno**:
    
         ![kodi_source_boxurl](../images/kodi_source_boxurl.jpg)
    
      5. Nella nuova maschera, inserire l'URL `https://mandrakodi.github.io` e poi premere **OK**:
    
         ![kodi_source_url](../images/kodi_source_url.jpg)
    
      6. Nella maschera cliccare nello spazio vuoto sotto *"Inserisci un nome per questa sorgente elementi"*:
    
         ![kodi_source_boxname](../images/kodi_source_boxname.png)
    
      7. Inserire un nome qualunque e premere **OK**:
    
         ![kodi_source_boxname](../images/kodi_source_boxname.jpg)
    
      8. Nella maschera, a questo punto, si è attivato il pulsante **OK** per aggiungere la sorgente. Cliccatelo:
    
         ![kodi_source_confirm1](../images/kodi_source_confirm1.jpg)
    
      9. Adesso, nella maschera Gestore File, vi comparirà il nome che avete scelto:
    
         ![kodi_source_select](../images/kodi_source_select.jpg)
    
    * **Fase 2: Installazione Add-on**
      *Pre-requisito: Installare dal Repository Ufficiale l'add-on YouTube (questo passaggio scaricherà dei componenti aggiuntivi necessari per MandraKodi)*<br>
      Se il Repository Ufficiale non risponde, seguire la guida [Server Kodi down](../guide/kodi_offline.md)
    
      1. Cliccare sulla rotellina delle impostazioni:
    
         ![kodi_settings](../images/kodi_settings.jpg)
    
      2. Nella maschera che compare, cliccare su **Add-on**:
    
         ![kodi_addon](../images/kodi_addon.jpg)
    
      3. Nella nuova maschera, selezionare **Installa da file zip**:
    
         ![kodi_install_fromzip](../images/kodi_install_fromzip.jpg)
    
         * **A.** Se è la prima volta che installate un add-on non ufficiale, vi comparirà questa maschera:
    
           ![kodi_addon_allert](../images/kodi_addon_allert.jpg)
    
         * **B.** Cliccare su **Impostazioni** e, nella nuova maschera, attivare **Sorgenti sconosciute**:
    
           ![kodi_source_unknow](../images/kodi_source_unknow.jpg)
    
         * **C.** Comparirà un altro avviso dove bisogna rispondere **SÌ**:
    
           ![kodi_source_external](../images/kodi_source_external.jpg)
    
      4. Se avete già attivato le "Sorgenti sconosciute", comparirà questo avviso. Cliccare su **SÌ**:
    
         ![kodi_source_confirm2](../images/kodi_source_confirm2.jpg)
    
      5. Nella maschera selezionare il nome della sorgente di MandraKodi:
    
         ![kodi_install_selectsource](../images/kodi_install_selectsource.jpg)
    
      6. Nell'elenco che compare, selezionare il file `plugin.video.mandrakodi-2.2.1a.zip` (o la versione attualmente disponibile):
    
         ![kodi_install_selectzip](../images/kodi_install_selectzip.jpg)
    
      7. Attendere fino a quando non compare il messaggio *"Add-on installato"*:
    
         ![kodi_mandra_installed](../images/kodi_mandra_installed.jpg)
    
    * **Fase 3: Installazione script aggiuntivi**
    
    **A) Script.module.resolveurl**
    * Ripetere i passaggi 1 – 5 fatti per l'installazione dell'add-on MandraKodi.
    * Nell'elenco che compare, selezionare il file `script.module.resolveurl-5.1.92.zip` (o la versione attualmente disponibile):
    
    ![kodi_resolverurl_select](../images/kodi_resolverurl_select.jpg)
    
    * Attendere fino a quando non compare il messaggio *"Add-on installato"*:
    
    ![kodi_resolverurl_installed](../images/kodi_resolverurl_installed.jpg)
    
    **B) Script.module.resolveurl.xxx**
    * Ripetere i passaggi 1 – 5 fatti per l'installazione dell'add-on MandraKodi.
    * Nell'elenco che compare, selezionare il file `script.module.resolveurl.xxx-2.1.35.zip` (o la versione attualmente disponibile):
    
    ![kodi_resolverxxx_select](../images/kodi_resolverxxx_select.jpg)
    
    * Attendere fino a quando non compare il messaggio *"Add-on installato"*:
    
    ![kodi_resolverurl_installed](../images/kodi_resolverurl_installed.jpg)
    
    * **Fase 4: Configurazione addon**
      1. Cliccare sulla rotellina delle impostazioni:
    
         ![kodi_settings](../images/kodi_settings.jpg)
    
      2. Nella maschera che compare, cliccare su **Add-on**:
    
         ![kodi_addon](../images/kodi_addon.jpg)
    
      3. Nella nuova maschera, selezionare **I miei Add-on**:
    
         ![kodi_myaddons](../images/kodi_myaddons.jpg)
    
      4. Nella nuova maschera, selezionare **Addon video**:
    
         ![kodi_addonvideo](../images/kodi_addonvideo.jpg)
    
      5. Selezionare l'add-on **MandraKodi**:
    
         ![kodi_mandra_select](../images/kodi_mandra_select.jpg)
    
      6. Nella maschera dell'add-on, selezionare **Configura**:
    
         ![kodi_mandra_settings1](../images/kodi_mandra_settings1.jpg)
    
      7. Nella maschera inserire l'URL preso dal bot `@mandrakodibot` tramite il pulsante dedicato e premere **OK**:
    
         ![kodi_mandra_settings2](../images/kodi_mandra_settings2.jpg)
         
      8. Nella maschera inserire la password presa dal bot `@mandrakodibot`  tramite il pulsante dedicato e premere **OK** <br>ATTENZIONE: la password è utilizzabile su più dispositivi anche contemporaneamente e su reti diverse, è **PERSONALE**  e qualunque uso inappropriato verrà sanzionato con l'espulsione dal gruppo<br>

     ![mandrakodi_bot_psw](../images/mandrakodi_bot_psw.png)<br> Per eventuali errori consultare la sezione "[FAQ](../faq/faq.md)"
     
     N.B.: **non aggiungere MAI** link/sezioni nei "**Preferiti**" di Kodi 
     
