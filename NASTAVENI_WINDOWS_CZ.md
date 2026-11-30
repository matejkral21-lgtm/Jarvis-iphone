# Mark-LV česky na Windows

## Co je upraveno

- Hlavní asistent má češtinu jako výchozí jazyk; pokud na něj promluvíte jiným jazykem, má se přizpůsobit.
- Rozhraní desktopové aplikace a stránky vzdáleného ovládání jsou lokalizovány do češtiny.
- Datum v hlavním okně se zobrazuje česky bez ohledu na jazyk systému Windows.
- Výchozí hlas je Charon. Způsob mluvy je nastavený na klidný, zralejší a věcný projev; nejde o napodobení konkrétní osoby.
- Monitorování každých 10 sekund kontroluje dostupné metriky a přibližně každých 30 minut při nečinnosti stručně nahlásí stav CPU/RAM/GPU. Při CPU nebo GPU teplotě od 85 °C může nabídnout otevření MSI Center; rychlost ventilátorů nikdy nemění bez výslovného souhlasu.
- Teplota a otáčky GPU se zobrazí jen tehdy, pokud je umí ovladač NVIDIA poskytnout. Otáčky CPU/skříňových ventilátorů a zápis do MSI Center nejsou podporované; při teplotním upozornění lze nastavení zkontrolovat ručně v MSI Center.
- Plugin `pc_support` umí na Windows přečíst model procesoru, desky, RAM, grafiky, disků a rozpoznaných monitorů a připravit doporučení podle cíle (vyváženost, výkon, kvalita obrazu nebo ticho). Jde o doporučení, ne o automatické „nejlepší“ nastavení; přesný výsledek závisí také na konkrétní hře/programu a schopnostech monitoru.
- Jarvis může otevřít **NVIDIA App**, **NVIDIA Control Panel** nebo **Nastavení obrazovky**. Před významnou změnou musí sdělit konkrétní hodnotu a její dopady a počkat na výslovné potvrzení. Nastavení se upravuje v oficiálním rozhraní; skryté zápisy do registru, přetaktování, napětí a neověřené křivky ventilátorů se nemění.
- Při nečinnosti se asistent může ozvat po 5 minutách a potom nejvýše jednou za 20 minut, pokud je vzhůru.
- Odeslání zprávy vyžaduje potvrzení na obrazovce. E-mail se otevře jako opravitelný koncept ve výchozí poštovní aplikaci; sám se neodešle.
- Potvrzování nevratných akcí a ostatní ochranná omezení zůstávají zapnutá.

## Oprávnění ve Windows

Mark-LV běží pod vaším uživatelským účtem. Samotné kliknutí na tlačítko ani tento zdrojový kód nemohou bezpečně udělit aplikaci oprávnění správce nebo obejít ochranu Windows. Povolte pouze přístupy, které skutečně potřebujete:

1. Otevřete **Nastavení → Soukromí a zabezpečení → Mikrofon** a zapněte přístup k mikrofonu i přístup aplikací pro počítač.
2. Pokud používáte kameru, otevřete **Nastavení → Soukromí a zabezpečení → Kamera** a povolte přístup kameře i aplikacím pro počítač.
3. Spusťte Mark-LV běžně, pod svým účtem. **Nespouštějte jej jako správce** jen proto, aby měl „plný přístup“.
4. Ovládání myši/klávesnice a pořizování snímků obrazovky podléhá oprávněním vašeho účtu a konkrétnímu nastavení Windows. Windows pro běžnou desktopovou automatizaci nemá jedno univerzální tlačítko „povolit vše“.
5. Pokud zapnete vzdálený panel, aplikace může jednorázově požádat dialogem Řízení uživatelských účtů o povolení konkrétního síťového portu ve firewallu. Potvrďte to jen tehdy, pokud vzdálené připojení opravdu chcete; při odmítnutí může připojení telefonu selhat. Nepovoluje to aplikaci obecný přístup správce.

## Rozsah práce se soubory a vzdáleným ovládáním

Obecné nástroje pro správu souborů jsou omezené na složku vašeho uživatelského profilu (`%USERPROFILE%`), která běžně zahrnuje Plochu, Dokumenty a Stažené soubory. Soubor, který sami vyberete v dialogu nebo přetáhnete do aplikace, může být zpracován také mimo tuto složku. Ochrany proti nechtěným změnám proto ponechte zapnuté. Aplikace nedostává automaticky oprávnění správce ani přístup k účtům jiných uživatelů.

Vzdálené ovládání je samostatná funkce: připojujte jen vlastní telefon přes dočasný párovací klíč nebo QR kód a nesdílejte jej. Panel naslouchá jen při běhu aplikace a tato úprava nezřizuje účet ani vzdálené přihlášení. Pokud jste schválili pravidlo firewallu, může zůstat uloženo ve Windows i po ukončení aplikace; lze jej odstranit v nastavení brány firewall.

## Automatické spuštění a místní hudba

V panelu **Nastavení** zapněte **Spouštět po startu**. Tím se Mark-LV přidá do automatického spuštění pouze pro váš účet Windows, bez práv správce. Přepínač **Hudba po startu** povolí nebo zakáže přehrání místního zvukového souboru — žádný prohlížeč ani video se neotevírá.

Skladbu přidejte do složky `assets/startup/` s přesným názvem **`Back in Black.mp3`**. Celá cesta v projektu tedy bude `assets/startup/Back in Black.mp3`. Soubor není součástí archivu; vložte tam vlastní kopii, ke které máte práva. Přehrávání začne přibližně 25 sekund po automatickém spuštění Windows. Bez přítomného souboru se nic nepřehraje a aplikace zapíše do protokolu, kam jej vložit. Místní soubor nevyžaduje připojení k internetu. Při běžném ručním spuštění se skladba nepřehraje.

## Spuštění upravené kopie

Spusťte Mark-LV ze složky projektu podle instalačních pokynů v `readme.md`. Při prvním spuštění doplňte vlastní klíč API Gemini do nastavení aplikace. Tento pracovní prostor je kopie projektu; změny se projeví na vašem počítači až po stažení/uplatnění upravených souborů a spuštění této kopie ve Windows.
