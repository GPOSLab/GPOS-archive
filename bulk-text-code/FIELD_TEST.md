# Gecko v0.1 — Owner Windows Field-Test Instructions

**THIS IS A RESTRICTED FIELD-TEST CANDIDATE, NOT A FACTORY RELEASE.**

## What to expect
- Material Workshop is one lightweight **offline browser workbench**. Gecko is functional; Chameleon is clearly inactive.
- No login, paid service, external image generator, Node installation or server is needed for the normal graphical interface.
- Existing GPOS apps, UI Forge, Blue Dragon and CHA have not been modified.

## Real-host acceptance (not yet verified in the build environment)
1. Extract the ZIP into a fresh folder. Do not merge into a previously installed GPOS product.
2. Double-click `index.html` to open it with a modern desktop browser. If your chosen browser refuses local files, **STOP and report the error**. Do not change security policy or install new software as a workaround.
3. Confirm the page says **READY**, displays a wood texture, and shows **Chameleon / future phase** as disabled.
4. Select **Brass · Brushed**, select **Stylized**, and click **3 × 3 seam test**. Check the preview updates, tiles smoothly, and does not show blank areas.
5. Export a **256×256 PNG** and **Save recipe**. Confirm both files exist and the PNG opens correctly. Change Seed, then **Load recipe** and verify the seed returns. Reopen the Workshop and check whether a locally saved custom preset persists; local-file storage may differ by browser.
6. If possible, compare the wood and metal at normal viewing size. Record any flat, artificial, overly repetitive or low-quality materials; a source-level test PASS is not a visual-quality approval.

## Send a concise result
- Browser and Windows version (e.g., Brave / Windows 10)
- Did double-click `index.html` start correctly? YES/NO
- Did preview and controls work? YES/NO
- Did PNG export and JSON load work? YES/NO
- Did a custom preset persist after reopening? YES/NO/NOT TESTED
- Any visual issue, screenshot or error message

**No CMD, PowerShell, Node or browser security-policy adjustments should be necessary.**

Do not use this ZIP to modify Retro Grand Console, Watchtower, Download Manager or any protected original. Once actual target-device acceptance is complete, the factory can make a fresh release decision based on that evidence.
