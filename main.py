#!/usr/bin/env python3
"""Entry for make.fun bounty "One Packet, One Genius Upgrade" (https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040), by @piratedyan-02. Deterministic."""
import os
from pathlib import Path
TEXT = 'Stir in a spoon of miso, a knob of butter and a soft egg, then finish with chilli oil and spring onions — the broth turns silky, savoury and restaurant-deep in ninety seconds.'
def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
if __name__ == "__main__":
    main()
