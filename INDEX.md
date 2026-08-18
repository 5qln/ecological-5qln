# INDEX — the pins

The four corners, pinned. A pin never moves until it is attested.

| Position | Corner | Repository | Pinned commit | Status |
|---|---|---|---|---|
| NW — growth | language | *(unborn — github.com/5qln/5qln-core does not exist)* | — | **OPEN, reserved** |
| NE — quality | circle | github.com/5qln/tdm-5f | `091c955b91106596ab8ae1be2c958574f4d998ae` | draft pin — pending attestation |
| SE — power | machine | github.com/5qln/fractal-resolved | `4411779191a5c37c503d5fcd3af07291f047aa07` | draft pin — pending attestation |
| SW — value | brand | github.com/5qln/hermes-5qln-plugin | `17c9b7fa917151b85cd139c30360a4945788d8a7` | draft pin — pending attestation |
| Center | the one | github.com/5qln/ecological-5qln | — | attested, never claimed |

The grid: nine positions, five filled — **four remain open**. The language corner is one of the four open, held deliberately (see QUESTIONS.md #1).

Related, not a corner: `github.com/5qln/fractal-operator` — the seed machinery; its place inside the machine corner's own cell is the machine's to decide.

Each corner verifies its own cell shape. The center verifies only the relationship: **pin equals attested pin** — run `scripts/fetch_and_check.py` (also runs in CI on every center commit).
