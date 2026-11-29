Lagg till en liten `/health`-liknande "pre-chrome"-stub: `scripts/chrome_preflight.py --tyst` som returnerar exit 0/1 utan utskrift kan vara anvandbart som bevakare-steg innan e2e_prod.py. Nytta: entydig gate i deploy via kon. Risk: en till flagga att dokumentera.
Infora en engangsresa `_force_dns_prewarm` i `scripts/pw_prod.py` (hamta IP for example.com via `socket.gethostbyname` innan Chrome startar). Nytta: isolerar om timeout-biten sitter i Chromes DNS-stack vs TCP. Risk: om en resolver har stangt natet gor stegets fel otydligt.
Logga chrome-pid och exit-signal i preflight (p.start, p.terminate om timeout) i stallet for att enbart falla pa Page.goto. Nytta: visar om Chrome-processen hinner starta innan nat-trafiken dor. Risk: lite mer kod — langs just den linje som 60-radersgransen klipper.
HEAD lokalt: `cc04568`
origin/main: `cc04568`
VPS: ej kontrollerad
