# MUD Legends (`mudlegends.com`)

A provenance-first historical ledger and interactive tracker of the **TMI-2, MudOS, LPMud (1989), and FluffOS / LPC** contributors who built persistent online worlds — and where their work led them in current-day life.

## Provenance Rules (Zero Guesswork, Zero Doxxing)

Every entry in [`data/contributors.json`](data/contributors.json) carries an explicit verification tier:

1. **Verified Public Record (`verified_public`)** — Real name and current-day work verified against a live public source (Wikipedia, GitHub, official credits, or direct self-disclosure).
2. **Name in Primary Credits · Today Open (`credits_open`)** — Handle and real name appear in an original 1989–1999 primary credit file (`Credits.LPmud`, `Credits.MudOS`, `Credits.docs`, or `ChangeLog.alpha`); current-day biography awaits a verified public link or self-claim.
3. **Handle in Primary Archive · Open to Claim (`handle_open`)** — Handle appears in primary archives (`ChangeLog.alpha`, TMI-2 mudlib, `Credits.docs`); real identity and current-day work remain open for voluntary self-submission.

No private personal data is ever published without voluntary self-disclosure or a verified public record.

## Primary Historical Sources

- [`fluffos/fluffos` — `docs/archive/Credits.LPmud`](https://github.com/fluffos/fluffos/blob/master/docs/archive/Credits.LPmud)
- [`fluffos/fluffos` — `docs/archive/Credits.MudOS`](https://github.com/fluffos/fluffos/blob/master/docs/archive/Credits.MudOS)
- [`fluffos/fluffos` — `docs/archive/Credits.docs`](https://github.com/fluffos/fluffos/blob/master/docs/archive/Credits.docs)
- [`fluffos/fluffos` — `Credits`](https://github.com/fluffos/fluffos/blob/master/Credits)
- [Discworld — MudOS `ChangeLog.alpha`](https://discworld.starturtle.net/lpc/playing/documentation.c?path=/driver/Changes/ChangeLog.alpha)
- [`kimdwch/tmi2` — TMI-2 LPC Mudlib](https://github.com/kimdwch/tmi2)

## Claiming Your Handle or Submitting a Correction

1. Open the live tracker and click **+ Submit / Claim Handle** to generate a structured JSON block (or edit [`data/contributors.json`](data/contributors.json) directly).
2. Run `python3 build_app.py` to rebuild `index.html`.
3. Open a Pull Request citing a primary historical source and (for current-day updates) a public link or self-verification.

## Local Build & Deployment

```bash
python3 build_app.py
```

Zero build dependencies, zero tracking pixels, zero cookies. Designed for GitHub Pages (`.github/workflows/pages.yml`) and custom domain cutover to `mudlegends.com` (add a `CNAME` file containing `mudlegends.com` and point apex `A` records to GitHub Pages).

## License

MIT — see [`LICENSE`](LICENSE).
