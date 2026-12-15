# English interface screenshots

Click any preview to open the original PNG at full resolution. GitHub may scale the
preview to fit the page; the linked image retains its native resolution.

| Interface view | Full-resolution preview |
|---|---|
| Targets & Discovery | [![Targets and discovery screen](gui-targets.png)](gui-targets.png?raw=1) |
| CVE-2026-59310 validation | [![CVE-2026-59310 validation screen](gui-59310.png)](gui-59310.png?raw=1) |
| CVE-2026-59309 validation | [![CVE-2026-59309 validation screen](gui-59309.png)](gui-59309.png?raw=1) |
| Sessions and terminal | [![Sessions and terminal screen](gui-c2.png)](gui-c2.png?raw=1) |
| Post-assessment evidence | [![Post-assessment evidence screen](gui-postex.png)](gui-postex.png?raw=1) |
| Cleanup | [![Cleanup screen](gui-cleanup.png)](gui-cleanup.png?raw=1) |
| Detection & Hardening | [![Detection and hardening screen](gui-detect.png)](gui-detect.png?raw=1) |
| Guided Assessment | [![Guided assessment screen](gui-chain.png)](gui-chain.png?raw=1) |
| vSphere Inventory | [![vSphere inventory screen](gui-vops.png)](gui-vops.png?raw=1) |

## Regenerating the images

On Windows, run:

```powershell
python tools_ui_shots.py screenshots
```

The generator uses synthetic example data, captures the English interface at native
window resolution, and overwrites the nine files above. Generate screenshots only in
an owned or explicitly authorized laboratory. Before committing, verify that no real
hostnames, addresses, usernames, credentials, customer names, or other identifying
information appear in the images.
