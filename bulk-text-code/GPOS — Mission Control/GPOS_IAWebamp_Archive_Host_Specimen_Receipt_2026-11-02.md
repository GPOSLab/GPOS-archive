# GPOS — IAWebamp Archive Host Script Specimen Receipt

**2026-11-02** | **Source:** Owner-supplied `WINAM ARCHIVE SITE CODE.txt` | **Scope:** read-only capture and static inspection

## Exact preserved bytes
- Original uploaded basename: `WINAM ARCHIVE SITE CODE.txt`
- Size: 7492 bytes
- SHA-256: `b9d5724d342959bf6026372175f7eeba950aefedfd5f79f562a9d92644dccb8d`
- Physical line breaks: 218; editor line numbering ends at approximately 218–219
- Syntax: `node --check --input-type=module` PASS (parser only; **no script execution**, website/browser/audio QA or dependency resolution).
- The source is a single integration module; it is NOT the Webamp engine bundle, music files, skin files or all imported Archive.org dependencies.
- **Authenticity boundary:** exact byte-for-byte match to a live Internet Archive URL has **not** been independently verified; the file is preserved as Owner-supplied source evidence.

## Verified features in supplied code (static)
- Versioned remote import `https://esm.archive.org/webamp@2.2.0/butterchurn`.
- Nine `availableSkins` entries referencing `.wsz` resources via `https://archive.org/cors/`.
- Starter `initialTracks` demonstration track, overridden by site playlist JSON when tracks exist.
- Site playlist conversion: creator/title/duration/source URL → Webamp track descriptors.
- `?webamp=...` query argument + `webamp` cookie + Archive item ID → selected skin; Archive metadata endpoint enumerates `.wsz` files.
- `Webamp.browserIsSupported()` browser gate and comment that mobile touch targets may be too small.
- `new Webamp(options).renderWhenReady(...)` host rendering under fixed 500px-height theatre.
- Safari-specific `?tunnel=1` workaround for its historically observed CORS/redirect behaviour.
- `js-cookie`, site `playset.js`, local jquery/log/cgiarg/onclick/AJS/userlists/flags modules and delayed bootstrap are external dependencies.

## Candidate reusable GPOS mechanisms
1. Web host → player adapter for metadata, playlist and configuration (study / clean reimplementation).
2. Versioned engine dependency separation from website adapter (study / architecture).
3. Skin discovery by remote metadata and explicit `.wsz` filtering (study; asset rights per-skin still unknown).
4. User-choice persistence and explicit exit/reset for selected skin (study; privacy/persistence review needed).
5. Browser capability and cross-origin compatibility guards (study; avoid inheriting site-specific workaround blindly).

## Restrictions and next action
- **Rights HOLD:** No redistribution or direct import into GPOS production pending rights review. Public accessibility is not reuse permission. Third-party skins and audio remain separately controlled.
- No protected GPOS Player, APK, remote device, source repository, Fairy worker or Gear Shop entry changed by this capture.
- **Next:** Source Fairy (if execution available) may preserve this exact specimen, pin a genuine retrieval URL/version/hash, and inventory imported dependencies separately; Zoidberg compare our `PlaybackController` and `RetroActivityView` before Hibbert surgery.
- **Progress:** Internet Archive host-script preservation now verified locally. GPOS Player compatibility / Android functionality still **not proven**.
- **Bone Watch:** candidate reusable host-player adapter pattern; no Bone/XP awarded.
