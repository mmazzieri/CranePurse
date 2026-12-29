# The phone apps

`mobile/android` (Kotlin, Jetpack Compose) and `mobile/ios` (SwiftUI) are thin apps on the operations of `cashcraft_engine::ops`. Their first version shows accounts and net worth, lists and searches transactions, adds, edits and deletes them, records transfers, makes accounts, and shows and sets the budget of the month: the monthly limits, or, when the file uses them, the envelopes, with what is to be assigned and the amount assigned to each ([envelopes.md](https://github.com/mmazzieri/CashCraft/blob/main/docs/envelopes.md)). On the iPhone it also imports bank statements (below). Not yet: importing statements on Android, merging two changed files, a lock with the device's biometrics, editing transfers and split transactions, a signed APK in the releases.

## The data file

The file is the desktop's, with the same `SCHEMA_VERSION`; a newer one is refused. The person chooses its folder, and the phone works on a private copy, checked before it takes the place of the one it had.

- The copy is carried whole: the engine closes it after every operation, so no log lies beside it.
- The shared file is replaced only when it is still the one that was read. If a computer changed it too, the phone's file goes beside it as `name (phone date).db` and the shared one is taken. Neither is lost; they are not merged.
- When a log (`-wal`, `-journal`) lies beside the shared file, a computer has it open: the phone only reads.
- **Android** writes in place, without an atomic rename: what is being written is kept, and a write that stopped is done again. **iOS** replaces the file atomically.

New rows get ids that no other phone or computer gives (`Db::open_copy`, see [data-file.md](https://github.com/mmazzieri/CashCraft/blob/main/docs/data-file.md)), so several phones and computers can add to the same file.

**Limit:** a computer must use the file in the shared way, which is chosen by itself in the synced folders it recognizes ([data-file.md](https://github.com/mmazzieri/CashCraft/blob/main/docs/data-file.md)). A computer that uses it directly leaves a log beside it, and then the phone only reads.

## The bridge

`crates/ffi` builds a shared library for Android (`Core.call` through JNI) and a static one for iOS (`cranepurse_call`, `cranepurse_free`). One request in JSON, one answer: `{"ok": …}` or `{"error": "…"}`. An `update_transaction` or `delete_transaction` that would change a reconciled transaction ([reconcile.md](https://github.com/mmazzieri/CashCraft/blob/main/docs/reconcile.md)) answers `{"error": "…", "reconciled": [ids]}`, the error in words for the user: the app asks, and on a yes calls again with `"unreconcile": true` in `args`.

| `op` | Fields | What it does |
|---|---|---|
| `lang` | `lang` | language of messages and of amounts typed |
| `new` | `path` | makes a data file |
| `check` | `from` | checks a fetched file and brings it up to date |
| `adopt` | `from`, `path` | checks a fetched file and puts it in the place of the copy |
| `settle` | `path` | ends what a call that stopped left open |
| `call` | `path`, `tool`, `args` | one of the operations in `ALLOWED`; amounts come out in whole cents |
| `statement` | `path`, `file`, `tool`, `args` | `preview_csv` or `import_csv` on the statement at `file`, a copy the app made; a `path` in `args` is not used |

## Importing statements (iPhone)

The app is offered in the share sheet and in Files for PDF, CSV, Excel and OFX files, and Import statements on the Accounts screen picks several at once. Each file is copied into the app and read by the engine, as on the desktop: its rows, dates and total, and the account. A list of movements goes into the account with its IBAN, or into a new one made with its IBAN and opening balance; a card statement into the only credit card, if there is one. A trial (`import_csv` with `dry_run`) says how many rows go in and which may be in the books already: the person decides those, then all the files are imported one after the other and the copy is carried as after every change. A statement shared on its own whose account is known, whose trial would import it and that has no row which may be in the books already is imported at once, with no screen to confirm: the app says what it imported. Anything else (an account to choose or to make, rows to decide, a file that cannot be read) opens the list. Nothing is imported while a computer has the file open.

iOS does not let an app start another process, so a PDF is read inside the app, on a thread with its own stack: a PDF that makes the reader fail can stop the app, never the data file, which is a checked copy.

## Building

Android, with the SDK and NDK: `rustup target add aarch64-linux-android x86_64-linux-android`, `cargo install cargo-ndk`, then `cd mobile/android && ./gradlew assembleDebug`.

iOS, on a Mac with Xcode: `rustup target add aarch64-apple-ios aarch64-apple-ios-sim x86_64-apple-ios`, `brew install xcodegen`, then `cd mobile/ios && ./generate.sh && open CranePurse.xcodeproj`.

On an iPhone the app is tried through TestFlight: the `TestFlight` workflow, run by hand for a branch, builds it for the App Store, signs it with an App Store Connect API key and uploads it; the build number is the run's. Once: the app is made in App Store Connect with the bundle id `it.mauromazzieri.cranepurse`, an API key with the Admin role is made, and its secrets are loaded (`APP_STORE_CONNECT_KEY`, the .p8 file as text, `APP_STORE_CONNECT_KEY_ID`, `APP_STORE_CONNECT_ISSUER_ID`; `APPLE_TEAM_ID` is the one of the macOS packages).

The `Mobile` workflow builds both; the Android build is kept as an artifact.

## Another brand

The licence lets anyone publish the phone apps under a name of their own. The same code builds under another brand from a file kept outside the repository; nothing in it needs editing, and a build without such a file is CranePurse's. One file serves both phones, a properties file in UTF-8:

```properties
appName=Example Ledger
applicationId=org.example.ledger
bundleId=org.example.ledger-ios
serviceUrl=https://sync.example.org
icons=res
```

| Key | What it is |
|---|---|
| `appName` | The name under the icon and at the top of the app; one line of at most 50 characters. |
| `applicationId` | The app's identifier on Android and in its store, like `org.example.ledger`. |
| `bundleId` | The app's identifier on iOS. Optional: without it, `applicationId`, which then must not contain `_`. |
| `serviceUrl` | The address of the synchronisation service the app uses by default, `https://` only; empty for none. The builds put it in `BuildConfig.SERVICE_URL` (Android) and in `ServiceURL` of `Info.plist` (iOS). The app has no such service yet: the field is reserved for it, nothing reads it today, and setting it does not make the app synchronise. |
| `icons` | A folder, relative to the file. Android takes `mipmap-mdpi`, `mipmap-hdpi`, `mipmap-xhdpi`, `mipmap-xxhdpi` and `mipmap-xxxhdpi`, each holding an `ic_launcher.png` (48, 72, 96, 144 and 192 pixels); iOS takes `ios-1024.png` (1024 pixels, square, with no transparency). Nothing else is taken from it. |

`appName`, `icons` and `applicationId` (on iOS, `bundleId` can stand for it) are required, and an unknown key stops the build, so a misspelt one is not silently ignored. The file is chosen on the command line, or by its path in `CRANEPURSE_BRAND`:

- **Android**: `./gradlew assembleRelease -Pbrand=/path/to/brand.properties`; a relative path starts from `mobile/android`.
- **iOS**: `./generate.sh /path/to/brand.properties`, which makes the Xcode project under that brand; a relative path starts from `mobile/ios`.

CranePurse's own brand is `mobile/brand/cranepurse`, and `mobile/brand/example` is the example above, which the `Mobile` workflow builds on both to check that every value reaches the app.

The texts that name CashCraft stay as they are: they speak of the program on the computer and of its data file, which keep that name whatever the phone app is called. The version, the signing key and the store listing are the publisher's own and are not part of the brand file.
