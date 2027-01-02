# The Flyover: the home page's opening film

Britt chose this film on 2027-01-01, along with the two-line phone header.
Four jets cross the sky, their trails turn the screen white, the seal appears, flies to the header and becomes the header's seal. It is silent and lasts 6.6 seconds.

The seal artwork is never redrawn or recolored. `assets/vub-seal-badge-film.webp` is a smaller-file copy of `assets/vub-seal-badge.png` (265 KB instead of 814 KB, same 1200 px picture).

## When it plays

- Home page only, once per browser tab.
- Never for visitors whose device asks for reduced motion, or for links to a section such as `/#courses`.
- Skip, Esc, scrolling or any other key ends it. Once the seal starts flying home, the page can be used.

## Where it lives

| File | Part |
| --- | --- |
| `index.html` | The cover, its styles, and the small script in `<head>` that decides whether to play |
| `shared/opening.js` | The film, the landing and every early exit |
| `shared/shell.css`, last rule | The two-line header name below 360 px |
| `tests/functional/opening.spec.js` | Skips, failures and header fit |

If you rename `.vub-appbar img.seal` or change the header markup, update `shared/opening.js`. The film lands on that element.

## Turn it off

Delete the line `h.setAttribute('data-opening', 'wait');` in `index.html`. The page then opens as it did before. To see the film again while testing, open the page in a new tab.
