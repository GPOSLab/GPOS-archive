# GPOS Source Ferry — reusable source handoff subsystem v0.1 RC1

**Classification:** GPOS subsystem candidate / Tool Room artifact, **not TOOL008**, not factory-certified. 
**Job:** Safely prepare an explicit, read-only source snapshot for handoff from an owner-controlled machine to an isolated build factory, no Remote Desktop Control.

## Applies to
- Native Windows apps (`.cs`, `.csproj`, `.sln`, C++/Go/Rust sources) when the adapter names the exact relevant files.
- Python and other desktop applications.
- Android app sources (`.kt`, `.java`, Gradle scripts) and web app sources.
- **Not** builds, deploys, installers, syncing, full repository backup, real-time access, or transfer to ChatGPT without an authorized transport / Owner upload.

## Core
`source_ferry.py` is standard-library Python 3 and needs no third-party packages. It reads an **explicit file allowlist** from one JSON adapter. It refuses symlinks, traversals, secrets/keys by name/extension, broad/glob source collection, missing files, source/destination overlap and oversize inputs. It fails closed on source changes mid-export. It hashes each copied file and packs a self-describing ZIP with a manifest; archive verification rehashes all members. Original project source is read only. Destination folder must already exist. No generic command execution or network access.

## Download Manager adapter (first test project)
`adapters/download_manager_v2.json` includes the six original C# files **and the historical build script**, but does not claim that source currency has been proven. It points to the original source in `C:\GPOS\Projects\STANDALONE\GPOS Download Manager` and the **new** `C:\GPOS\Projects\STANDALONE\Download Manager\_SOURCE_HANDOFF` for ZIP output.

The `.cmd` wrapper assumes Python 3 is installed. **Do not install Python or change Windows security settings** just to run this candidate. The earlier standalone Windows-only CMD exporter remains an alternative until this reusable version has a real Windows qualification.

## Commands
- `python source_ferry.py check-config adapters/download_manager_v2.json` — schema and explicit-list check; doesn't require live files.
- `python source_ferry.py validate adapters/download_manager_v2.json` — confirms live file presence, no mutations.
- `python source_ferry.py export adapters/download_manager_v2.json` — writes one SHA-verified ZIP into the existing destination folder.
- `python source_ferry.py verify C:\...\GPOS_Source_Ferry_....zip` — independent ZIP integrity check.

On Windows, double-click `EXPORT_DOWNLOAD_MANAGER_WINDOWS.cmd` **only when asked**. This is not yet Windows-runtime verified. If it fails, preserve the error; don't bypass policy.

## Qualification boundary
1. Lab tests using disposable fake source pass or fail per independent evidence.
2. Natural Windows test on Grandpa is still required, including first-run, Windows path, Python availability, owner permission, ZIP output, manifest, and correct source content.
3. A matching source ZIP does **not** prove code is the latest canonical version, compilation, application correctness, Homer `TASTE THE BATCH`, or release authority.
4. Original Download Manager v2.0 Option C design freeze and v1.7 LKG are unchanged.

## Future upgrade candidates
- A PowerShell-native generic engine that does not need Python (without execution-policy bypass).
- Authorized F1 courier pickup to eliminate manual handoff; only after F1 authentication and named intent qualify.
- Source repository revision proof, audit receipts, UI Forge validation, richer well-defined adapter schema.

## Security
The ZIP contains **actual project source code**. Keep it private. Inspect adapters before use and never include credentials/signing keys/secrets. If a project needs files the default denylist blocks, use a deliberate authorized process; do not weaken controls automatically. Maximum 250 files, 16 MiB per file, 128 MiB total for RC1.
