# One-Slot Product Shot

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/miuoas47-gif/product-photo-formula-v3-20261214/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/miuoas47-gif/product-photo-formula-v3-20261214/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A tiny generator for a product-photo prompt with a single moving part. The backdrop, surface, lighting direction, camera position, framing and finish are all decided up front, so a seller only names the item and gets a shot that matches the rest of the catalogue.

## Run it

```bash
python3 main.py
```

That writes `entry.txt` into `./out`, or into `$MAKEFUN_OUTPUT_DIR` when that variable is set. Output is identical on every run.

## Use the formula

Open `entry.txt`, replace the bracketed product slot with whatever is being sold, and paste the sentence into an image model. The file also lists what to keep out of frame, shows the swap with a concrete bottle, and gives one-line additions for shiny, see-through and cloth goods.

---
Built for a [make.fun](https://make.fun/?ref=6gvkzysc) bounty.
