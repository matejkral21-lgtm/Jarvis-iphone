"""Czech UI and activity-log strings for Mark-LV.

Only fixed application copy and known log labels are translated. User-provided
text, filenames, model responses, URLs and technical identifiers are preserved.
"""
from __future__ import annotations

from datetime import datetime


_TRANSLATIONS = {
    "◈ SETUP": "◈ NASTAVENÍ",
    "◈ CONTROLS": "◈ OVLÁDÁNÍ",
    "◈ SYS MONITOR": "◈ SLEDOVÁNÍ SYSTÉMU",
    "◈  VISUAL INPUT": "◈  OBRAZOVÝ VSTUP",
    "◈  CAMERA FEED": "◈  OBRAZ KAMERY",
    "◈  CLIPBOARD DETECTED": "◈  ZACHYCENA SCHRÁNKA",
    "◈  INITIALISATION REQUIRED": "◈  JE NUTNÁ INICIALIZACE",
    "◈  REMOTE ACCESS": "◈  VZDÁLENÝ PŘÍSTUP",
    "◉  REMOTE CONTROL": "◉  VZDÁLENÉ OVLÁDÁNÍ",
    "⊞  CREATE DESKTOP SHORTCUT": "⊞  VYTVOŘIT ZÁSTUPCE",
    "◉  AUTO-START: OFF": "◉  SPOUŠTĚT PO STARTU: NE",
    "◉  AUTO-START: ON": "◉  SPOUŠTĚT PO STARTU: ANO",
    "🎵  STARTUP MUSIC: ON": "🎵  HUDBA PO STARTU: ZAPNUTA",
    "🎵  STARTUP MUSIC: OFF": "🎵  HUDBA PO STARTU: VYPNUTA",
    "⚙  CUSTOMISE ASSISTANT": "⚙  UPRAVIT ASISTENTA",
    "🎧  AUDIO DEVICES": "🎧  ZVUKOVÁ ZAŘÍZENÍ",
    "🧠  MEMORY": "🧠  PAMĚŤ",
    "🧠  WHAT JARVIS REMEMBERS": "🧠  CO SI JARVIS PAMATUJE",
    "🧩  PLUGINS": "🧩  DOPLŇKY",
    "🧩  PLUGIN MANAGER": "🧩  SPRÁVCE DOPLŇKŮ",
    "⚙  PLUGIN SETTINGS": "⚙  NASTAVENÍ DOPLŇKŮ",
    "⛶  FULLSCREEN  [F11]": "⛶  CELOU OBRAZOVKU  [F11]",
    "✋  INTERRUPT  [ESC]": "✋  PŘERUŠIT  [ESC]",
    "☀  MORNING BRIEF: OFF": "☀  RANNÍ PŘEHLED: VYPNUT",
    "☀  MORNING BRIEF: ON": "☀  RANNÍ PŘEHLED: ZAPNUT",
    "🎙  WAKE WORD": "🎙  BUDICÍ SLOVO",
    "🎙  WAKE WORD: OFF": "🎙  BUDICÍ SLOVO: VYPNUTO",
    "🎙  WAKE WORD: ON": "🎙  BUDICÍ SLOVO: ZAPNUTO",
    "⬇  WAKE WORD: DOWNLOAD": "⬇  STÁHNOUT BUDICÍ SLOVO",
    "⬇  DOWNLOADING… (one-time)": "⬇  STAHUJI… (POUZE JEDNOU)",
    "🎚  PUSH-TO-TALK: OFF": "🎚  STISKNI A MLUV: VYPNUTO",
    "🧑  HUD: ANIMATED FACE": "🧑  HUD: ANIMOVANÁ TVÁŘ",
    "◉  HUD: REACTOR CORE": "◉  HUD: JÁDRO REAKTORU",
    "🎙  MICROPHONE ACTIVE": "🎙  MIKROFON AKTIVNÍ",
    "🔇  MICROPHONE MUTED": "🔇  MIKROFON ZTLUMEN",
    "🔇  SOUND OFF": "🔇  ZVUK VYPNUT",
    "🔊  SOUND ON": "🔊  ZVUK ZAPNUT",
    "😴  SLEEP NOW": "😴  USPAT",
    "👂  WAKE NOW": "👂  PROBUDIT",
    "⚠  CONFIRM": "⚠  POTVRDIT",
    "▸  CONFIRM": "▸  POTVRDIT",
    "▸  INITIALISE SYSTEMS": "▸  SPUSTIT SYSTÉMY",
    "▸  APPLY CHANGES": "▸  POUŽÍT ZMĚNY",
    "▸  APPLY": "▸  POUŽÍT",
    "▸  SAVE": "▸  ULOŽIT",
    "▶  VIDEO": "▶  VIDEO",
    "CANCEL": "ZRUŠIT",
    "CLOSE": "ZAVŘÍT",
    "✕  CLOSE": "✕  ZAVŘÍT",
    "DISMISS": "ZAVŘÍT",
    "DISMISS  ✕": "ZAVŘÍT  ✕",
    "Forget this": "Zapomenout",
    "DEFAULT": "VÝCHOZÍ",
    "ON": "ZAPNUTO",
    "OFF": "VYPNUTO",
    "BROKEN": "CHYBA",
    "CONNECTED": "PŘIPOJENO",
    "BRIEFING": "PŘEHLED",
    "QUIZ": "KVÍZ",
    "Saved ✓": "Uloženo ✓",
    "Testing…": "Testuji…",
    "NEW KEY": "NOVÝ KLÍČ",
    "Settings & Controls": "Nastavení a ovládání",
    "Setup — things you set once": "Nastavení — upravíte jednou",
    "Controls — the everyday switches": "Ovládání — běžné přepínače",
    "Personal AI Assistant": "Osobní asistent s umělou inteligencí",
    "Just A Rather Very Intelligent System": "Jen opravdu velmi inteligentní systém",
    "Applying reconnects the session. Your conversation is kept.": "Použití znovu připojí relaci. Konverzace zůstane zachována.",
    "Microphone stays closed until you hold the key — nothing is sent while you are not holding it.": "Mikrofon zůstane vypnutý, dokud klávesu nedržíte; mimo tuto dobu se nic neposílá.",
    "Hold a key to talk instead of streaming the mic continuously.": "Podržením klávesy můžete mluvit; mikrofon nebude vysílat nepřetržitě.",
    "An animated head that speaks your words and shows what JARVIS is doing. Tap to switch to the reactor core.": "Animovaná tvář mluví vašimi slovy a ukazuje, co JARVIS právě dělá. Klepnutím přepnete na jádro reaktoru.",
    "A reactor core that turns with the state and moves with your voice. Tap to switch to the animated head.": "Jádro reaktoru reaguje na stav a pohybuje se podle hlasu. Klepnutím přepnete na animovanou tvář.",
    "Restart this computer": "Restartovat počítač",
    "Anything unsaved will be lost. The computer restarts in 10 seconds.": "Neuložené změny budou ztraceny. Počítač se restartuje za 10 sekund.",
    "Shut this computer down": "Vypnout počítač",
    "Anything unsaved will be lost. The computer powers off in 10 seconds.": "Neuložené změny budou ztraceny. Počítač se vypne za 10 sekund.",
    "Switch WiFi off or on": "Zapnout nebo vypnout Wi-Fi",
    "If this switches WiFi off, JARVIS loses its connection and cannot switch it back on by voice.": "Pokud tím vypnete Wi-Fi, JARVIS ztratí připojení a nebude ji možné znovu zapnout hlasovým příkazem.",
    "No plugins found in /plugins.": "Ve složce /plugins nebyly nalezeny žádné doplňky.",
    "No configurable plugins are installed.\nDrop a plugin that needs settings (like the 3D-printer suite) into the plugins folder and it will show up here.": "Nejsou nainstalovány žádné doplňky s nastavením. Vložte do složky plugins doplněk, který nastavení nabízí, a zobrazí se zde.",
    "Phone connected — JARVIS ready": "Telefon je připojen — JARVIS je připraven.",
    "Video playback is not available in this Qt install.": "Přehrávání videa není v této instalaci Qt dostupné.",
    "Type a command or question…": "Napište příkaz nebo otázku…",
    "your answer": "vaše odpověď",
    "e.g.  Tony   (leave blank for auto)": "např. Pavel (ponechte prázdné pro automatické nastavení)",
    "#00d4ff   (custom hex colour)": "#00d4ff (vlastní barva v hex formátu)",
    "YOUR NAME  (leave blank for default sir / efendim)": "VAŠE JMÉNO (prázdné = výchozí oslovení)",
    "No file loaded — drop or click above to upload": "Není načten žádný soubor — přetáhněte jej sem nebo klikněte výše.",
    "Select a file for JARVIS": "Vyberte soubor pro JARVISe",
    "Drop file here  or  Click to Browse": "Přetáhněte soubor sem nebo klikněte pro výběr",
    "Images · Video · Audio · PDF · Docs · Code · Data": "Obrázky · video · audio · PDF · dokumenty · kód · data",
    "ASSISTANT NAME": "JMÉNO ASISTENTA",
    "ASSISTANT VOICE": "HLAS ASISTENTA",
    "YOUR NAME": "VAŠE JMÉNO",
    "OPERATING SYSTEM": "OPERAČNÍ SYSTÉM",
    "GEMINI API KEY": "KLÍČ API GEMINI",
    "Configure J.A.R.V.I.S. before first boot.": "Před prvním spuštěním nakonfigurujte J.A.R.V.I.S.",
    "ACTIVITY LOG": "PROTOKOL AKTIVITY",
    "FILE UPLOAD": "NAHRÁT SOUBOR",
    "COMMAND INPUT": "ZADÁNÍ PŘÍKAZU",
    "[F4] Mute  ·  [F11] Fullscreen": "[F4] Ztlumit  ·  [F11] Celá obrazovka",
    "MICROPHONE — what JARVIS hears you with": "MIKROFON — zařízení, kterým vás JARVIS slyší",
    "SPEAKERS — what JARVIS talks through": "REPRODUKTORY — zařízení, přes které JARVIS mluví",
    "UI COLOUR  —  drag the handle": "BARVA ROZHRANÍ — posuňte jezdec",
    "Or enter manually:": "Nebo zadejte ručně:",
    "Scan with phone camera to connect instantly": "Naskenujte telefonem pro okamžité připojení",
    "Nothing stored yet.": "Zatím tu nic není.",
    "Key expires in  ": "Platnost klíče vyprší za  ",
    "— the HUD will not show video.": "— HUD nebude zobrazovat video.",
    " (not connected)": " (nepřipojeno)",
}


_LOG_EXACT = {
    "SYS: Interrupted — listening...": "SYSTÉM: Přerušeno — poslouchám…",
    "SYS: Phone connected via Remote Dashboard.": "SYSTÉM: Telefon je připojen přes vzdálený panel.",
    "SYS: Dashboard unavailable. Run: pip install fastapi \"uvicorn[standard]\" cryptography": "SYSTÉM: Vzdálený panel není dostupný. Doinstalujte potřebné balíčky podle návodu.",
    "SYS: Reconnected — conversation restored.": "SYSTÉM: Připojení obnoveno — konverzace byla zachována.",
    "SYS: JARVIS online — sleeping. Say 'Hey Jarvis' to wake me.": "SYSTÉM: JARVIS je online a spí. Probuďte ho slovy „Hej JARVIS“.",
    "SYS: JARVIS online.": "SYSTÉM: JARVIS je online.",
    "SYS: Could not restore the conversation — starting fresh.": "SYSTÉM: Konverzaci se nepodařilo obnovit — začínám novou.",
    "SYS: Every live model is rate-limited — retrying.": "SYSTÉM: Všechny modely jsou právě omezené kvůli vytížení — zkouším to znovu.",
    "SYS: Proactive audio unavailable — reconnecting without it.": "SYSTÉM: Proaktivní zvuk není dostupný — znovu se připojuji bez něj.",
    "SYS: I'm asleep — say 'Hey Jarvis' or tap WAKE NOW first.": "SYSTÉM: Asistent spí — řekněte „Hej JARVIS“ nebo nejprve klepněte na PROBUDIT.",
    "ERR: API key invalid — please re-enter your key.": "CHYBA: Klíč API není platný — zadejte jej znovu.",
    "SYS: Could not fetch the news for the briefing.": "SYSTÉM: Zprávy pro ranní přehled se nepodařilo načíst.",
    "SYS: Shutdown requested.": "SYSTÉM: Je požadováno vypnutí asistenta.",
    "SYS: Video playback is not available in this Qt install.": "SYSTÉM: Přehrávání videa není v této instalaci Qt dostupné.",
    "SYS: Desktop shortcut created.": "SYSTÉM: Zástupce na ploše byl vytvořen.",
    "SYS: Dashboard not running — remote unavailable.": "SYSTÉM: Vzdálený panel neběží — vzdálené ovládání není dostupné.",
    "SYS: Could not generate remote key.": "SYSTÉM: Nepodařilo se vytvořit přístupový klíč.",
    "SYS: Audio devices updated.": "SYSTÉM: Zvuková zařízení byla aktualizována.",
    "SYS: Microphone muted.": "SYSTÉM: Mikrofon je ztlumen.",
    "SYS: Microphone active.": "SYSTÉM: Mikrofon je aktivní.",
    "SYS: Initialised. OS=": "SYSTÉM: Inicializace dokončena. Systém: ",
    "SYS: The video could not be played.": "SYSTÉM: Video se nepodařilo přehrát.",
    "SYS: Auto-start enabled.": "SYSTÉM: Automatické spuštění je zapnuto.",
    "SYS: Auto-start disabled.": "SYSTÉM: Automatické spuštění je vypnuto.",
    "SYS: Startup music enabled.": "SYSTÉM: Hudba po startu je zapnuta.",
    "SYS: Startup music disabled.": "SYSTÉM: Hudba po startu je vypnuta.",
    "SYS: Identity updated": "SYSTÉM: Identita aktualizována",
    "SYS: Voice set": "SYSTÉM: Hlas nastaven",
    "SYS: UI colour applied": "SYSTÉM: Barva rozhraní nastavena",
    "SYS: Remote key generated": "SYSTÉM: Vzdálený přístupový klíč vytvořen",
    "SYS: HUD switched to the animated face.": "SYSTÉM: HUD přepnut na animovanou tvář.",
    "SYS: HUD switched to the reactor core.": "SYSTÉM: HUD přepnut na jádro reaktoru.",
    "SYS: Push-to-talk on": "SYSTÉM: Režim stiskni-a-mluv je zapnut",
    "ERR: Confirmation failed": "CHYBA: Potvrzení se nezdařilo",
}

_LOG_PREFIXES = (
    ("You: ", "Vy: "), ("SYS: ", "SYSTÉM: "), ("ERR: ", "CHYBA: "),
    ("NET: ", "SÍŤ: "), ("FILE: ", "SOUBOR: "), ("QUIZ: ", "KVÍZ: "),
    ("[open_app]", "[spuštění aplikace]"), ("[msg]", "[zpráva]"),
    ("[Code]", "[Kód]"), ("[GameUpdater]", "[Aktualizace her]"),
    ("[FlightFinder]", "[Vyhledávání letů]"), ("[YouTube]", "[YouTube]"),
    ("[email]", "[e-mail]"), ("[file]", "[soubor]"),
    ("[DevAgent]", "[Vývojový agent]"), ("[desktop]", "[plocha]"),
    ("[Desktop]", "[Plocha]"), ("[Settings]", "[Nastavení]"),
    ("[browser]", "[prohlížeč]"), ("[Computer]", "[Počítač]"),
    ("[Reminder]", "[Připomínka]"), ("[Search:", "[Hledání:"),
)


def translate_log(value: object) -> object:
    """Localise fixed status/log text while preserving user and assistant text."""
    if not isinstance(value, str):
        return value
    if value in _LOG_EXACT:
        return _LOG_EXACT[value]
    if value.startswith("JARVIS: ") or value.startswith("Vy: "):
        return value
    for old, new in _LOG_PREFIXES:
        if value.startswith(old):
            tail = value[len(old):]
            if old == "SYS: ":
                exact = _LOG_EXACT.get(value)
                if exact is not None:
                    return exact
                if tail.startswith("Awake — "):
                    reason = tail[len("Awake — "):].rstrip(".")
                    reason = {"wake word": "budicím slovem", "push-to-talk": "režimem stiskni-a-mluv",
                              "manual": "ručně"}.get(reason, reason)
                    tail = f"Asistent probuzen — {reason}."
                elif tail.startswith("Initialised. OS="):
                    details = tail[len("Initialised. OS="):]
                    system, sep, assistant = details.partition(". ")
                    if sep and assistant.endswith(" online."):
                        assistant = assistant[:-len(" online.")] + " je online."
                    tail = f"Inicializace dokončena. Systém: {system.upper()}. {assistant}" if sep else "Inicializace dokončena. Systém: " + details
                elif tail.startswith("The video could not be played"):
                    tail = "Video se nepodařilo přehrát" + tail[len("The video could not be played"):]
                elif tail.startswith("Sleeping — "):
                    rest = tail[len("Sleeping — "):]
                    if ". Say 'Hey Jarvis' to wake me." in rest:
                        why = rest.split(". Say 'Hey Jarvis'", 1)[0]
                        why = {"timeout": "po uplynutí časového limitu", "user request": "na žádost uživatele",
                               "manual": "ručně"}.get(why, why)
                        tail = f"Asistent uspán — {why}. Probuďte ho slovy „Hej JARVIS“."
                    else:
                        tail = "Asistent uspán — " + rest
                elif tail.startswith("Applying "):
                    rest = tail[len("Applying "):]
                    for en, cs in (("audio device", "zvukového zařízení"),
                                   ("microphone", "mikrofonu"), ("settings", "nastavení"),
                                   ("voice", "hlasu"), ("identity", "identity")):
                        rest = rest.replace(en, cs)
                    rest = rest.replace(" — reconnecting", " — znovu se připojuji")
                    rest = rest.replace(" (starting a fresh conversation)...", " (začínám novou konverzaci)…")
                    tail = "Používám změnu " + rest
                elif tail.startswith("Push-to-talk on — hold "):
                    tail = "Režim stiskni-a-mluv je zapnut — podržte " + tail[len("Push-to-talk on — hold "):]
                elif tail.startswith("Speaker '"):
                    tail = "Reproduktor " + tail[len("Speaker "):]
                    tail = tail.replace(" unavailable — using system default.", " není dostupný — používám výchozí zařízení.")
                elif tail.startswith("Microphone '"):
                    tail = "Mikrofon " + tail[len("Microphone "):]
                    tail = tail.replace(" unavailable — using system default.", " není dostupný — používám výchozí zařízení.")
                elif tail.startswith("Memory full — forgot "):
                    details = tail[len("Memory full — forgot "):]
                    count, sep, entries = details.partition(" oldest entries ")
                    tail = f"Paměť je plná — odstraněno {count} nejstarších položek {entries}" if sep else "Paměť je plná — " + details
                elif tail.startswith("News unavailable —"):
                    tail = "Zprávy nejsou dostupné — " + tail[len("News unavailable —"):]
                elif tail.startswith("News fetch timed out/failed:"):
                    tail = "Načítání zpráv vypršelo nebo selhalo: " + tail.split(":", 1)[1]
                elif tail.startswith("Switching to "):
                    tail = "Přepínám na " + tail[len("Switching to "):].replace(" — the previous model is out of quota.", " — předchozí model vyčerpal limit.")
                elif tail.startswith("Connection failed — retrying in "):
                    tail = "Připojení selhalo — další pokus za " + tail[len("Connection failed — retrying in "):].replace("(a VPN may be required)", "(může být potřeba VPN)")
                elif tail.startswith("Awaiting confirmation — "):
                    tail = "Čeká na potvrzení — " + tail[len("Awaiting confirmation — "):]
                elif tail.startswith("Confirmation expired — "):
                    tail = "Platnost potvrzení vypršela — " + tail[len("Confirmation expired — "):]
                elif tail.startswith("Cancelled — "):
                    tail = "Zrušeno — " + tail[len("Cancelled — "):]
                elif tail.startswith("Confirmed — "):
                    tail = "Potvrzeno — " + tail[len("Confirmed — "):]
                elif tail == "Auto-start enabled.":
                    tail = "Automatické spuštění je zapnuto."
                elif tail == "Auto-start disabled.":
                    tail = "Automatické spuštění je vypnuto."
                elif tail == "Startup music enabled.":
                    tail = "Hudba po startu je zapnuta."
                elif tail == "Startup music disabled.":
                    tail = "Hudba po startu je vypnuta."
                elif tail.startswith("Voice set — "):
                    tail = "Hlas nastaven — " + tail[len("Voice set — "):]
                elif tail.startswith("UI colour applied — "):
                    tail = "Barva rozhraní nastavena — " + tail[len("UI colour applied — "):]
                elif tail == "HUD switched to the animated face.":
                    tail = "HUD přepnut na animovanou tvář."
                elif tail == "HUD switched to the reactor core.":
                    tail = "HUD přepnut na jádro reaktoru."
                elif tail.startswith("Identity updated — "):
                    tail = "Identita aktualizována — " + tail[len("Identity updated — "):]
                elif tail.startswith("Remote key generated — manual: "):
                    tail = "Vzdálený přístupový klíč vytvořen — adresa: " + tail[len("Remote key generated — manual: "):]
                return new + tail
            if old == "ERR: ":
                for en, cs in (("Auto-start failed", "Automatické spuštění se nezdařilo"),
                               ("Shortcut failed", "Vytvoření zástupce se nezdařilo"),
                               ("Config save failed", "Uložení nastavení se nezdařilo"),
                               ("Push-to-talk failed", "Režim stiskni-a-mluv se nepodařilo zapnout")):
                    if tail.startswith(en):
                        tail = cs + tail[len(en):]
                        break
            if old == "NET: " and tail.startswith("Connection failed — retrying in "):
                tail = "Připojení selhalo — další pokus za " + tail[len("Connection failed — retrying in "):].replace("(a VPN may be required)", "(může být potřeba VPN)")
            if old == "FILE: " and tail.endswith(" loaded"):
                tail = tail[:-len(" loaded")] + " načten"
            if old == "[Code]":
                for en, cs in ((" Build started...", " Zahajuji sestavení…"),
                               (" Writing code...", " Píšu kód…"),
                               (" Editing file...", " Upravuji soubor…"),
                               (" Analyzing code...", " Analyzuji kód…"),
                               (" Optimizing code...", " Optimalizuji kód…"),
                               (" Taking screenshot for analysis...", " Pořizuji snímek obrazovky k analýze…")):
                    if tail == en:
                        tail = cs
                        break
                if tail.startswith(" Attempt "):
                    tail = tail.replace(" Attempt ", " Pokus ", 1)
                elif tail.startswith(" Fixing (attempt "):
                    tail = tail.replace(" Fixing (attempt ", " Opravuji (pokus ", 1)
                elif tail.startswith(" Running "):
                    tail = tail.replace(" Running ", " Spouštím ", 1)
            if old == "[FlightFinder]":
                tail = tail.replace(" on ", " dne ", 1)
            if old == "[email]" and tail.endswith("; not sent."):
                tail = tail.replace(" Draft opened for ", " Návrh e-mailu otevřen pro ", 1).replace("; not sent.", "; neodeslán.")
            if old == "QUIZ: ":
                tail = tail.replace(" correct", " správně")
            if old == "[YouTube]":
                tail = tail.replace(" Searching:", " Hledám:").replace(" Summarizing:", " Shrnuji:").replace(" Getting info:", " Zjišťuji informace:").replace(" Trending:", " Trenduje:").replace(" Action:", " Akce:")
            return new + tail
    return value


def tr(value: object) -> object:
    """Translate known UI copy without altering arbitrary user/model content."""
    if not isinstance(value, str):
        return value
    translated = _TRANSLATIONS.get(value)
    if translated is not None:
        return translated
    # A few compact, predictable status templates contain live measurements.
    if value.startswith("UP  "):
        return "BĚŽÍ  " + value[4:]
    if value.startswith("PROC  "):
        return "PROCESY  " + value[6:]
    if value.startswith("🎚  PUSH-TO-TALK: "):
        state = value.split(": ", 1)[1]
        state = {"ON": "ZAPNUTO", "OFF": "VYPNUTO"}.get(state, state)
        return "🎚  STISKNI A MLUV: " + state
    if value.startswith("Key expires in  "):
        return "Platnost klíče vyprší za  " + value[len("Key expires in  "):]
    if value.endswith("  (not connected)"):
        return value[:-len("  (not connected)")] + "  (nepřipojeno)"
    return value


def czech_date(now: datetime | None = None) -> str:
    """Return a Czech long date, independent of the Windows locale."""
    now = now or datetime.now()
    weekdays = ("pondělí", "úterý", "středa", "čtvrtek", "pátek", "sobota", "neděle")
    months = ("ledna", "února", "března", "dubna", "května", "června",
              "července", "srpna", "září", "října", "listopadu", "prosince")
    return f"{weekdays[now.weekday()]} {now.day}. {months[now.month - 1]} {now.year}"
