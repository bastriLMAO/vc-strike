# Changelog

Significant changes to VC-Strike are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and releases follow [Semantic Versioning](https://semver.org/).

## [1.8.0] - 2026-10-02

### Fixed

- Fixed a guided-assessment `NameError` caused by a missing `rand_name` import.
- Treat the HTTP 404 returned by some vCenter 6.x systems for VMs without snapshots as an empty snapshot list.

### Added

- Human-readable datastore capacity units from bytes through TB.
- A separate confirmation before automatically shutting down a running VM for export. The CLI requires the explicit `--auto-power` option.
- Context menus for target, account, session, credential, and cleanup tables.

## [1.7.0] - 2026-10-02

### Added

- Persistence for non-secret UI state such as targets, ports, protocol, proxy, and export directory in `vc-strike-ui.json`.
- A persistent assessment-account store in `vc-strike-accounts.json`.
- vCenter-style default assessment usernames.
- Sortable VM inventory columns.
- A VM context menu for identifiers, details, disks, snapshots, power actions, and export.

## [1.6.4] - 2026-10-02

### Fixed

- Removed an accidental `auto_power=True` argument from unrelated guided-assessment calls.
- Added a dedicated confirmation before an export-triggered VM shutdown.

## [1.6.2] - 2026-10-02

### Fixed

- Fixed Windows OVF Tool streaming when `subprocess` wrapped stdout in a `TextIOWrapper` without `read1`. Output is now processed as bytes and decoded explicitly.

## [1.6.1] - 2026-10-02

### Fixed

- Added graceful fallback inventory for older vCenter releases whose `/rest/vcenter/vm` endpoint returns HTTP 500.
- Preserve structured vAPI error details.
- Refresh the inventory automatically after the guided assessment pre-fills tab 9 credentials.

## [1.6.0] - 2026-10-02

### Fixed

- Repaired regressions in management summaries and vSphere disk/snapshot actions.
- Improved state transfer between the guided assessment, directory validation, credential collection, and vSphere inventory.
- Added consistent cancellation feedback, task re-entry protection, a collected-credentials panel, automatic session selection, listener feedback, LHost detection, port synchronization, account deletion, cancellable discovery progress, and horizontal log scrolling.
- Removed dead or duplicated helpers and consolidated LDAP user-attribute generation.

## [1.5.1] - 2026-10-02

### Added

- Single-VM OVF/OVA export through VMware OVF Tool.
- Automatic OVF Tool discovery, safe credential encoding, multi-datacenter attempts, progress streaming, cancellation, confirmation, and audit logging.

## [1.5.0] - 2026-10-02

### Added

- Tab 9, **vSphere Inventory**, and the `vops` CLI command.
- Read-only VM details, disk, snapshot, and datastore inspection.
- Guarded single-VM power actions with explicit identifier confirmation, a second dialog, audit logging, and cleanup registration.

### Safety boundary

- No bulk power operations, VM deletion, or snapshot deletion.

## [1.4.0] - 2026-10-01

### Added

- Read-only vSphere asset inventory through the official REST API.
- Markdown assessment-report export from the guided workflow.
- Password masking for `--pass` and `--password` arguments in runtime logs.

### Security

- Removed real target-machine account samples from test fixtures and cleaned the related history.

## [1.3.1] - 2026-10-01

### Fixed

- Reworked the root layout as a vertical paned window so the log remains visible in smaller windows.
- Added automatic wrapping for long explanatory labels.
- Reduced tab 1 toolbar width and improved tab 4 resizing.
- Fixed machine-account parsing when `lwregshell` output includes a prefix.
- Avoided repeated transport attempts when RCE succeeds but credentials are absent.
- Added explicit logging for SRP fallback failures.

## [1.3.0] - 2026-10-01

### Added

- The end-to-end guided assessment in GUI tab 8 and the `chain` CLI command.
- Automated discovery, controlled 59310 validation, machine-account and SSO-domain collection, directory-access validation, assessment-account creation, bind verification, result card, and cleanup registration.
- Multiple fallback paths with persistent session logging.

## [1.2.2] - 2026-10-01

### Added

- Automatic replacement of older live sessions from the same source IP.
- A cleanup action that removes registered VC-Strike artifacts through an already authorized root-validation channel.

### Fixed

- Removed duplicate new-session log entries.

## [1.2.1] - 2026-10-01

### Fixed

- Adapted the CVE-2026-59309 parser to a vmdird response variant with an outer four-byte big-endian length prefix.
- Removed duplicate level prefixes from persisted log messages.
- Added a regression fixture based on the observed challenge header.

## [1.2.0] - 2026-10-01

### Added

- Per-run logs named `vc-strike-<gui|cli>-<timestamp>.log`.
- Environment details, operations, results, full exceptions, normalized session streams, and an end marker.
- An **Open log folder** GUI control and CLI output teeing.

## [1.1.2] - 2026-10-01

### Fixed

- Converted planted cron jobs to one-time, self-removing entries to avoid callback storms.
- Made listener creation idempotent on Windows.
- Improved SRP mechanism detection when rootDSE returns a single space-separated value.
- Added flexible SRP challenge-offset detection and diagnostic hexdumps.
- Corrected quoted SSO-domain parsing.

## [1.1.1] - 2026-10-01

### Fixed

- Rebuilt session interaction around a continuous reader.
- Normalized terminal output and removed common ANSI sequences.
- Avoided duplicated local command echo.
- Paused the real-time reader during upload and download operations.

## [1.1.0] - 2026-10-01

### Added

- Windows packaged executables for the combined CLI/GUI and GUI-only launcher.
- Keyboard shortcuts for discovery, validation, listeners, cleanup, cancellation, and log handling.
- Quick evidence-collection and guided SRP-assessment controls.

### Changed

- Reworked the interface with a high-contrast professional theme.
- Added DPI-aware sizing and display scaling.
- Standardized Tk fonts while retaining a monospaced session terminal.
- Added semantically named service columns, horizontal scrolling, cleanup registration, and empty-state guidance.

## [1.0.0] - 2026-10-01

### Initial public release

- CVE-2026-59310 discovery and controlled validation, including file-write checks, APP-NAME/HOSTNAME vectors, packet preview, VAMI output retrieval, callback support, and a JSP assessment endpoint.
- CVE-2026-59309 SRP discovery and validation, SSO directory enumeration, controlled assessment-account operations, and LDAP queries.
- Multi-listener, multi-session terminal with transfer support.
- Batch discovery and CSV export.
- Post-assessment evidence collection.
- Cleanup and defender-guidance tabs.
- Standard-library AES-128, BER/LDAP, and SRP implementations with offline tests.
- Functionally aligned Tkinter GUI and CLI.
