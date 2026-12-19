# Claude Token Saver — 60s Tech

[English](README.md) | **Italiano**

Plugin gratuito per Claude Code con cruscotto nella status bar: **modello · contesto % · piano 5 ore % · piano 7 giorni % · orari di reset · consiglio di routing**, sempre visibile mentre lavori.

```text
Opus · contesto 62% · 5h 24% (reset 20/12 21:00) · 7d 41% (reset 24/12 09:00) · meccanico->Haiku, codice->Sonnet, Opus solo decisioni difficili
```

Tre numeri, tre rischi: contesto quasi pieno (compatta), finestra 5 ore alta (rallenta), tetto settimanale alto (proteggi Opus per le decisioni difficili).

## Installazione con un comando

Richiede Claude Code **v2.1.292 o successivo** per la forma a comando unico:

```bash
claude plugin install claude-token-saver --marketplace 60stech/claude-token-saver
```

Versioni precedenti di Claude Code: aggiungi il marketplace una volta, poi installa per id plugin:

```bash
claude plugin marketplace add 60stech/claude-token-saver
claude plugin install claude-token-saver@60stech
```

Aggiornamento: `claude plugin update claude-token-saver@60stech`. Rimozione: `claude plugin uninstall claude-token-saver@60stech` e cancella il blocco `statusLine` qui sotto.

## Attiva la status bar

Un plugin non può sostituire in silenzio la tua status bar: la attivi tu. Unisci questo in `~/.claude/settings.json` (tutti i progetti) o in `.claude/settings.json` di un progetto, sostituendo il percorso con quello del repo/plugin sulla tua macchina (vedi `settings.example.json`):

```json
{
  "statusLine": {
    "type": "command",
    "command": "python3 /percorso/claude-token-saver/scripts/statusline.py --lang it"
  }
}
```

Richiede Python 3 (solo libreria standard, niente `jq`, niente pacchetti). La status bar gira in locale e non consuma token. Le percentuali compaiono dopo la prima risposta della sessione; prima puoi vedere `--`.

Provala senza Claude Code:

```bash
python3 scripts/statusline.py --lang it < examples/sample-input.json
```

## Come funziona il consiglio

- Contesto ≥ 85% → `/compact` o nuova sessione.
- 5 ore o 7 giorni ≥ 80% → Haiku/Sonnet, salva Opus.
- In Opus sotto quelle soglie → lavoro meccanico a Haiku, codice a Sonnet, Opus solo per architettura, sicurezza e debugging difficile.
- Altrimenti → routing ok.

Abbinalo a [Claude Model Router](https://github.com/60stech/claude-model-router) per delegare davvero i subagent Haiku/Sonnet/Opus; Token Saver ti mostra *quando* conta.

## Caveat onesti per piano

- **Pro / Max / Ultra:** `rate_limits.five_hour` e `rate_limits.seven_day` (percentuale usata + `resets_at`) sono esposti alla status bar, dopo la prima risposta API della sessione. Una finestra può sparire subito dopo il reset, fino alla risposta successiva.
- **Chiave API:** non esistono finestre piano 5 ore/7 giorni; paghi a token. La riga mostra modello + contesto % e lo dichiara. Per il costo sessione usa `/cost`.
- **Team / Enterprise:** i posti possono non esporre `rate_limits` alla status bar; modello + contesto % funzionano comunque.
- **Quota condivisa:** claude.ai e Claude Desktop attingono alla stessa allowance dell'abbonamento; l'uso lì compare alla risposta successiva di Claude Code.
- **Contesto %** conta i token di input dell'ultima chiamata rispetto alla finestra: è un indicatore, non una bolletta. Può essere `null` a inizio sessione e subito dopo `/compact`.

## Cosa contiene

```text
.claude-plugin/plugin.json        manifesto plugin (nome, versione 0.1.0)
.claude-plugin/marketplace.json   catalogo marketplace con questo plugin
skills/token-saver/SKILL.md       spiegazione uso + regole consiglio routing
scripts/statusline.py             la status bar (Python 3 stdlib, solo stdin)
settings.example.json             snippet statusLine da unire (commenti EN/IT)
examples/sample-input.json        JSON di esempio per il test
LICENSE                           MIT
```

## Verifica prima di installare (questo plugin incluso)

A differenza di una skill solo Markdown, questo plugin include **uno script eseguibile**. Prendilo sul serio:

1. **Leggi prima `scripts/statusline.py`.** Legge il JSON che Claude Code manda su stdin e stampa una riga. Nessuna chiamata di rete, nessuna scrittura su file, nessun accesso a ambiente/segreti, nessun sottoprocesso. Se una versione futura aggiunge qualcosa del genere, ricontrolla prima di aggiornare.
2. **Controlla manifesti e skill** per richieste di strumenti, istruzioni scarica-ed-esegui, richieste di chiavi API/password/token, o invio di codice/dati all'esterno. In v0.1.0 non ce ne sono.
3. **Controlla la fonte:** repo pubblico, storia commit, release, licenza MIT. Fissa una release/tag per una versione stabile.
4. **Installa prima in un progetto di prova**, fai backup delle impostazioni `.claude` esistenti, non unire mai impostazioni alla cieca; una `statusLine` di progetto sovrascrive quella utente in quella cartella.
5. **Esegui il test di esempio sopra** e conferma che l'output corrisponda prima di collegarlo alle impostazioni.
6. **Mantieni il controllo umano:** un cruscotto consiglia; da solo non cambia modello né permessi.

Se qualcosa in un plugin non si spiega in parole semplici — cosa fa, quali strumenti gli servono, dove vanno i dati — non installarlo.

## Fonti

- Documentazione status line Claude Code (campi JSON: `model`, `context_window.used_percentage`, `rate_limits.five_hour` / `seven_day` con `used_percentage` e `resets_at`).
- Documentazione plugin/marketplace Claude Code (installazione a comando unico, catalogo marketplace).
- Altre guide e video gratuiti: https://60stech.it
