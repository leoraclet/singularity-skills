---
name: mobile-app-development
description: Building and shipping iOS and Android apps — choosing native (SwiftUI, Jetpack Compose) vs cross-platform (Flutter, React Native with Expo, Kotlin Multiplatform), app architecture and state, offline-first storage and sync, push notifications (APNs, FCM), runtime permissions and privacy manifests, App Store and Google Play submission rules and review traps, TestFlight and staged rollout, crash reporting, accessibility, and startup and battery performance. Use when starting a mobile app, picking a mobile framework, preparing a store submission or fixing a rejection, adding push or offline sync, handling permissions, or diagnosing crashes, ANRs, or slow startup. Also when Apple or Google rejected the app in review. Mots-clés FR — application mobile, développement mobile, iOS, Android, multiplateforme, publication sur l'App Store, Google Play, notifications push, mode hors ligne, permissions, plantage, démarrage lent, rejet par Apple, refus en revue
license: MIT
---

# Mobile App Development

Language idioms live in `swift-engineering`, `kotlin-engineering`, `typescript-engineering`,
`csharp-dotnet`; security testing in `mobile-app-security`; UX in `ux-ui-design`. Store and OS
rules change every year: anything dated below is "verify current" against the linked official page.

## 1. Choose the stack (decide once, write down why)

| Situation | Default |
|---|---|
| One platform, or deep OS features (widgets, Watch, CarPlay, HealthKit, background audio, AR) | Native: **SwiftUI** (UIKit where SwiftUI lacks it) / **Jetpack Compose** |
| Both platforms, small team, standard app UI, web/JS skills | **React Native with Expo** (managed workflow, EAS Build/Update) |
| Both platforms, custom branded UI, pixel-identical rendering, also desktop | **Flutter** (Dart; own renderer Impeller) |
| Both platforms, want native UI but shared logic, Kotlin team | **Kotlin Multiplatform**: shared domain/data, native or Compose Multiplatform UI |
| .NET shop, line-of-business app, Windows too | **.NET MAUI** (no Linux; check component vendor support) |
| Content app, rarely needs device APIs | A good PWA first; wrap later only if store presence is required |

Rules: shared business logic pays off more than shared UI. React Native 0.82+ runs only the New
Architecture (Fabric/TurboModules); any library without New Architecture support is a blocker.
Budget for native code in every cross-platform app (a push, payments, or Bluetooth edge case
will need it). Check the plugin/package for each must-have device feature before committing.

## 2. Architecture

- Unidirectional data flow: UI renders immutable state from a ViewModel/store; events go up.
  (SwiftUI `@Observable`, Compose + `ViewModel` + `StateFlow`, Flutter Riverpod/Bloc, RN with
  TanStack Query for server data plus a small store.)
- Layers: UI, domain (pure, testable), data (repositories hiding network + local DB).
- Treat the process as killable at any time: restore state from disk/saved state, never assume a
  screen survives backgrounding. Test with "Don't keep activities" (Android) and memory warnings.
- Navigation via deep links from day one (universal links / App Links with verified domains);
  every screen reachable from a URL makes push, marketing, and tests easier.
- Feature flags and remote config for anything risky: a store release can't be rolled back.

## 3. Offline-first and sync

1. The local DB is the source of truth for the UI (SQLite via Room / SwiftData or GRDB / Drift /
   SQLDelight / WatermelonDB or op-sqlite); network refreshes it.
2. Queue writes locally (outbox table) with an idempotency key per operation; retry with
   exponential backoff + jitter; run in WorkManager (Android) / BGTaskScheduler (iOS), which
   may defer or skip runs: never rely on exact timing.
3. Conflict policy decided per entity: last-writer-wins with server timestamps (simple),
   field-level merge, or CRDTs (Automerge, Yjs) for collaborative text. Write it down.
4. Sync engines worth evaluating before hand-rolling: PowerSync, ElectricSQL, Realm alternatives
   (Atlas Device Sync is deprecated; verify status), Firebase/Firestore offline cache.
5. Schema migrations are forward-only and tested on a DB copied from the previous release.

## 4. Push notifications

- iOS: APNs with token-based auth (.p8 key, never expires) over HTTP/2; Android: FCM HTTP v1 API
  (legacy API is shut down) with OAuth service account. Cross-platform: FCM for both, or Expo push.
- Android 13+ requires runtime `POST_NOTIFICATIONS`; iOS asks via `requestAuthorization`. Ask
  in context after the user sees value, not on first launch (one denial is usually permanent).
- Tokens rotate: upload on every launch and on refresh callback; delete on logout; prune tokens
  the provider reports invalid.
- Data-only/silent pushes are throttled and not guaranteed (iOS background, Android Doze). Never
  use push as the sync transport; use it as a "something changed" hint.
- Android: define notification channels (users control them); iOS: categories and
  interruption levels; time-sensitive/critical need entitlements.

## 5. Permissions and privacy (review blockers)

- Request the minimum, at the moment of use, with a pre-prompt explaining why; handle denial
  and "limited" grants (iOS limited photos, Android approximate location, partial media access).
- iOS: every protected API needs a purpose string (`NS...UsageDescription`) that names the
  concrete reason; vague strings get rejected. Ship `PrivacyInfo.xcprivacy` declaring
  required-reason APIs (UserDefaults, file timestamps, disk space, boot time...) and collected
  data; third-party SDKs on Apple's list must include their own signed manifest.
- App Store privacy "nutrition labels" and Play Data safety form must match what the app and all
  SDKs actually collect (ads, analytics, crash SDKs count). Audit SDKs before filling them.
- Tracking across apps on iOS requires the ATT prompt; no fingerprinting either way.
- Account creation in-app implies in-app account deletion (both stores).
- GDPR/ePrivacy for EU users: consent before non-essential analytics; see `gdpr-compliance`.

## 6. Store submission

Open [references/store-submission.md](references/store-submission.md) when preparing a first
release, fixing a rejection, or planning distribution in the EU. Non-negotiables:

- **Google Play target API**: from 31 Aug 2026 new apps and updates must target Android 16
  (API 36) (Wear OS/Automotive 35, TV/XR 34); extension possible to 1 Nov 2026. Bumps yearly.
- **Apple SDK**: since 28 Apr 2026 uploads must be built with Xcode 26 / 26-series SDKs. Bumps
  every spring.
- **New personal Play accounts**: closed test with at least 12 opted-in testers for 14
  consecutive days before production access. Organization accounts are exempt (need D-U-N-S).
- Android App Bundle (AAB) required on Play; Play App Signing holds the app key: back up the
  upload key and enroll in key reset procedures.

## 7. Release channels and rollout

| Stage | iOS | Android |
|---|---|---|
| Internal | TestFlight internal (no review) | Play internal testing track |
| Beta | TestFlight external (beta review) | Closed / open testing tracks |
| Production | Phased release over 7 days (pausable) | Staged rollout by % (haltable) |

- Start production at 1-5%, watch crash-free users and ANRs for 24-48 h, then widen.
- You cannot roll back a binary: halt, then ship a fixed higher version. Keep a server-side kill
  switch / minimum-supported-version check with a forced-update screen.
- OTA JS/asset updates (EAS Update, Shorebird for Flutter) are allowed only for bug fixes that
  don't change the app's purpose; never ship new native code that way.
- Version: marketing version (SemVer) + monotonically increasing build number set by CI.
- CI: fastlane or EAS/Xcode Cloud/Codemagic; signing via App Store Connect API key and an
  upload keystore in a secrets store, never in the repo. See `ci-cd-pipelines`.

## 8. Crash reporting and quality gates

- One crash SDK (Firebase Crashlytics, Sentry, or Bugsnag), with dSYMs / R8 mapping files
  uploaded by CI on every release build, or stack traces are unreadable.
- Track crash-free users (target 99.5%+ ; 99.9% for mature apps) and on Android the Play core
  vitals: user-perceived crash rate under 1.09% overall and 8% per phone model, ANR rate under
  0.47% overall and 8% per model, excessive partial wake locks under 5% (28-day window; above
  these Play reduces visibility). Memory and bitmap memory are core vitals too, with visibility
  impact from Feb 2027 (thresholds per RAM tier on the Android vitals page).
- Log non-fatal errors with breadcrumbs; scrub PII before it leaves the device.

## 9. Accessibility (also a legal requirement in the EU)

European Accessibility Act applies to consumer apps in scope (e-commerce, banking, transport,
e-books, communications) since 28 Jun 2025; target WCAG 2.2 AA / EN 301 549. See `web-accessibility`.
- Every control has an accessible label/role (SwiftUI `.accessibilityLabel`, Compose
  `contentDescription`/semantics, Flutter `Semantics`, RN `accessibilityLabel`/`role`).
- Touch targets at least 44x44 pt (iOS) / 48x48 dp (Android); contrast 4.5:1 text, 3:1 UI.
- Support Dynamic Type / font scale to 200% without truncating actions; respect Reduce Motion.
- Test each release with VoiceOver and TalkBack on the critical flows, plus Accessibility
  Inspector / Accessibility Scanner.

## 10. Performance

- Cold start: aim under ~1 s to first frame on a mid-range device; defer SDK init, avoid
  main-thread disk/network. Android: Baseline Profiles + R8 full mode; measure with Macrobenchmark.
  iOS: Instruments (App Launch, Time Profiler, Hangs), MetricKit in the field.
- Frames: 16.7 ms budget at 60 Hz (8.3 ms at 120 Hz). Lists lazy and keyed; images downsampled
  to display size (Coil/Glide, Kingfisher/Nuke, `cached_network_image`, expo-image).
- Battery: batch network, no polling, no long wake locks (Play flags excessive partial wake
  locks), exact alarms only when user-visible.
- Native code on Android must support 16 KB memory pages (rebuild with current NDK/AGP; check the
  Play enforcement date). App size: App Bundle splits, asset compression, check per-ABI size.
- Profile on a low-end Android device, not the emulator or a flagship.

## Traps

| Trap | Fix |
|---|---|
| Rejected for "guideline 2.1 incomplete" | Provide a demo account and notes for review; backend must be live |
| Rejected for guideline 5.1.1 data collection | Purpose strings specific, optional login for features not needing it |
| Rejected for 4.2 minimum functionality | A thin website wrapper is rejected; add native value |
| Digital goods sold via own payment outside allowed regions | Use StoreKit / Play Billing, or the region's allowed external-link entitlement |
| Pushes stop after reinstall | Tokens change; re-register every launch |
| Background task never runs | OS decides; design for deferral, test with debug triggers |
| Release keystore lost | Play App Signing upload-key reset; iOS certs are re-creatable, keystores are not |
| Works in debug, crashes in release | R8/ProGuard rules for reflection/serialization; test the release build |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Stack choice and its reasons are written down, with each must-have device feature verified.
- Release build targets the current Play API level and Apple SDK; privacy manifest, purpose
  strings, privacy labels, and Data safety form match the real SDK inventory.
- Crash reporting symbolicates release builds; crash-free and ANR rates are under the thresholds above.
- VoiceOver and TalkBack pass on critical flows; text scales to 200%.
- Production went out through a staged rollout with a kill switch and forced-update path in place.
