# Attribution

## Provenance

CranePurse is the phone app of CashCraft (https://github.com/mmazzieri/CashCraft). Its files were moved here from CashCraft with their history; CashCraft's engine, which reads and writes the data file and does the operations, is a dependency, and its own third-party material is listed in CashCraft's `ATTRIBUTION.md`.

| File | Source | License |
|---|---|---|
| `assets/cranepurse-source.jpeg` (an engraved crane with a coin purse on a plum tile) | Made for CranePurse by Mauro Mazzieri with Google Gemini (image generation, December 2026) | MIT OR Apache-2.0 |
| `mobile/brand/cranepurse/res/` (the app's icons) | Scaled from it by `tools/icons.py` | MIT OR Apache-2.0 |
| `mobile/brand/example/res/` (a white ring on a blue tile: the example brand's icon) | Drawn by a script for this project | MIT OR Apache-2.0 |

## Dependencies

| Component | Version | License |
|---|---|---|
| cashcraft-engine (git, mmazzieri/CashCraft) | 0.4 | MIT OR Apache-2.0 |
| anyhow | 1 | MIT OR Apache-2.0 |
| rusqlite (with SQLite, bundled) | 0.37 | MIT (SQLite: public domain) |
| serde, serde_json | 1 | MIT OR Apache-2.0 |
| jni (Android only) | 0.21 | MIT OR Apache-2.0 |
| AndroidX: Core, Activity, Lifecycle, Compose with Material 3 and its core icons (Gradle, not in this repository) | | Apache-2.0 |
| Android Gradle plugin, Kotlin and Compose Gradle plugins (build only, not in this repository) | 8.10, 2.1 | Apache-2.0 |
| `mobile/android/gradlew`, `gradlew.bat`, `gradle/wrapper/` (Gradle wrapper) | 8.14 | Apache-2.0 |
