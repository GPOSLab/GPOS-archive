# Jerry Final Tiny-Leak Pass — Governed Apply v0.3

**Final: 13/13 clean; 0/13 leaks**

| Jerry | Test | Result |
|---|---|---|
| J1 | Managed-root symlink alias | **PASS** |
| J2 | Symlinked root guard | **PASS** |
| J3 | Backup control-dir symlink | **PASS** |
| J4 | Transaction control-dir symlink | **PASS** |
| J5 | Blank project ID | **PASS** |
| J6 | Preparation failure journaled + sealed | **PASS** |
| J7 | Failed candidate temp cleaned | **PASS** |
| J8 | APPLIED transaction journal sealed | **PASS** |
| J9 | Bad committed Registry rejected | **PASS** |
| J10 | Interrupted prior transaction blocks | **PASS** |
| J11 | Registry TOCTOU detected | **PASS** |
| J12 | Root-guard TOCTOU detected | **PASS** |
| J13 | Known-good backup retained exactly | **PASS** |