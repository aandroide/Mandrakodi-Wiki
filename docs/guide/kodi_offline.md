[:material-download: Torna all'Installazione](../installazione/install.md#addon){ .md-button .md-button--primary }  [:material-home: Torna alla Home](../index.md){.md-button .md-button--primary}  [:material-face-agent: Assistenza](../ask_help.md){ .md-button .md-button--primary }

------

!!! tip "Server di Kodi non raggiungibili"
    Se il sito o il **Repository Ufficiale** di Kodi non rispondono, qui si trovano i file per installare Kodi e una sorgente, aggiornata ogni settimana, per installare **a mano** YouTube e le altre dipendenze di Mandrakodi

!!! danger "Attenzione"
    I file sono per **Kodi 21 (Omega)**. La versione si legge in "Impostazioni", "Informazioni di sistema"<br> Se il sito e il Repository Ufficiale funzionano, **non serve** seguire questa guida

------

!!! success "Fase 1 - Installare Kodi"
    Se Kodi 21 è **già installato**, passare alla Fase 2

??? info "File di installazione Kodi 21.3"
    Copie dei file ufficiali di Kodi, da usare se il sito di Kodi non si apre

    | Dispositivo | File | Codice Downloader |
    | --- | --- | --- |
    | Firestick, Chiavette, Tv, Box (ARMV7A 32bit) | [Android 32bit](https://github.com/campipaolo/Mandrakodi-Wiki/releases/download/Files/kodi-21_3-Omega-armv7a.apk) | 1845018 |
    | Smartphone, Tablet (ARMV8A 64bit) | [Android 64bit](https://github.com/campipaolo/Mandrakodi-Wiki/releases/download/Files/kodi-21_3-Omega-armv8a.apk) | 7541028 |
    | Windows 64bit | [Windows](https://github.com/campipaolo/Mandrakodi-Wiki/releases/download/Files/kodi-21_3-Omega-winx64.exe) | |
    | Mac con processore Apple | [macOS ARM64](https://github.com/campipaolo/Mandrakodi-Wiki/releases/download/Files/kodi-21_3-Omega-macarm64.dmg) | |
    | Mac con processore Intel | [macOS Intel](https://github.com/campipaolo/Mandrakodi-Wiki/releases/download/Files/kodi-21_3-Omega-macx64.dmg) | |

------

!!! success "Fase 2 - Aggiungere la sorgente"
    I passaggi sono gli stessi della [Guida Installazione](../installazione/install.md#addon), cambia solo l'indirizzo

??? info "Inserimento Sorgente"
    **Avviare Kodi**

    * Impostazioni, "**File**", "**Aggiungi sorgente**"
    * Cliccare su "Nessuno" e inserire l'indirizzo completo:

    ```text
    https://campipaolo.github.io/kodi/
    ```

    * Dare un nome alla sorgente, ad esempio "Kodi Offline", e premere "OK"

    N.B.: **non usare link brevi** (short link), la cartella si apre ma Kodi va in crash quando si sceglie uno zip

------

!!! success "Fase 3 - Installare gli zip"
    Gli zip sono **numerati**: vanno installati tutti, **in ordine**, partendo da 01

??? info "Quale cartella scegliere"
    | Dispositivo | Cartella |
    | --- | --- |
    | Firestick, Chiavette, Tv, Box con Kodi 32bit (ARMV7A) | `Android_32bit_Firestick_TV_Box` |
    | Smartphone, Tablet con Kodi 64bit (ARMV8A) | `Android_64bit` |
    | Windows 64bit | `Windows_64bit` |
    | Mac con processore Apple | `macOS_ARM` |
    | Mac con processore Intel | `macOS_Intel` |

    Conta la versione di **Kodi installata**, non quella del dispositivo

??? info "Installazione"
    **Avviare Kodi**

    * Impostazioni, "**Add-on**", "**Installa da file zip**"
    * Se richiesto, attivare le "**Sorgenti sconosciute**"
    * Selezionare "Kodi Offline" e poi la cartella del proprio dispositivo
    * Selezionare lo zip che inizia con **01** e attendere il messaggio "*Add-on installato*"
    * Ripetere con **02**, **03** e così via fino all'ultimo

    N.B.: `script.module.pytz` contiene molti file e può richiedere **un minuto o più**, non chiudere Kodi

!!! warning "Solo per Windows"
    Dopo ogni installazione **attendere 35 secondi** prima di riaprire "Installa da file zip"<br> Kodi 21 per Windows ha un difetto che può bloccarlo se si riapre subito la sorgente

------

!!! success "Fase 4 - Installare Mandrakodi"
    Terminati gli zip, proseguire con la [Guida Installazione](../installazione/install.md#addon)
