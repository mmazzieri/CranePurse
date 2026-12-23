# AGENTS.md

Notes for people and coding agents working on CranePurse, the phone app of CashCraft. The shared rules for Craft apps apply: https://github.com/storytold/craft-contrib/blob/main/standards/app-agents.md.

- Layout: `crates/ffi` (CashCraft's operations behind one JSON call, for the phones), `mobile/android` (Kotlin, Jetpack Compose), `mobile/ios` (SwiftUI). How they fit: [docs/mobile.md](docs/mobile.md).
- **The engine is CashCraft's.** `cashcraft-engine` comes from https://github.com/mmazzieri/CashCraft at one commit of its `main`, set in `Cargo.toml`. A change to the engine (the data file, imports, operations) is made in CashCraft first, with its own pull request; then a pull request here moves the commit. Nothing here copies or patches engine code.
- **Two levels.** What is useful to anyone who uses the app or hosts a synchronisation server goes here. What belongs to one operator of a service (purchases inside the app, its name, icon, server address, legal texts) stays out of this repository, except generic configuration points such as the brand file.
- The phone works on a private copy of the shared data file and never replaces a shared file that is not the one it read ([docs/mobile.md](docs/mobile.md)).
- Requests to the bridge are hostile input: capped sizes and errors, never a panic.
- Checks: `cargo fmt --all --check`, `cargo clippy --workspace --all-targets -- -D warnings`, `cargo test --workspace`, `cargo deny check licenses bans sources`; the `Mobile` workflow builds both apps. `unsafe` is forbidden, except in `crates/ffi/src/android.rs` and `crates/ffi/src/c.rs`, each block with its `// SAFETY:` comment; `unwrap`, `expect`, `panic`, `todo`, `unreachable` and `unimplemented` are denied outside tests. No `allow` attributes.
- Icons: `python3 tools/icons.py` after a change to `assets/cranepurse-source.jpeg`.
- Licenses: dependencies and assets only under the license allowlist of the Craft apps, checked by `cargo deny check`. Record every addition in `ATTRIBUTION.md`.
- Clean room: no code, text, icons or assets from proprietary products. Do not name other products in the interface.
- Departures from the shared rules: rule 9 and 10 (an app should not depend on another app's crates; git dependencies only from storytold), because the engine is CashCraft's and one copy of it is kept; rule 11, because the screens are Kotlin and Swift, as the phones' own interfaces need.
