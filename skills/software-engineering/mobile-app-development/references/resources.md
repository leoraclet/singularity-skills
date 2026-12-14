# Mobile App Development: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) — iOS layout, controls, accessibility.
- [App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) — the rules reviewers apply.
- [Apple upcoming requirements](https://developer.apple.com/news/upcoming-requirements/) — SDK and policy deadlines.
- [Privacy manifest files](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files) — required-reason APIs and data declarations.
- [Google Play target API level requirements](https://developer.android.com/google/play/requirements/target-sdk) — yearly target SDK deadlines.
- [Android vitals](https://developer.android.com/topic/performance/vitals) — crash/ANR bad-behavior thresholds.
- [Android app architecture guide](https://developer.android.com/topic/architecture) — UI/domain/data layers, UDF.
- [Android developer verification](https://developer.android.com/developer-verification) — off-Play distribution requirements.
- [Apple newsroom: changes for apps in the EU (Aug 2026)](https://www.apple.com/newsroom/2026/08/apple-announces-changes-for-apps-in-the-european-union/) — single EU business terms, commission rates, 5% Core Technology Commission.
- [Material Design 3](https://m3.material.io/) — Android design system.
- [Flutter docs](https://docs.flutter.dev/), [React Native](https://reactnative.dev/docs/getting-started), [Expo](https://docs.expo.dev/), [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform.html), [.NET MAUI](https://learn.microsoft.com/dotnet/maui/).
- [Updates for apps in the EU (Apple)](https://developer.apple.com/support/dma-and-apps-in-the-eu/) — alternative distribution and business terms.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Build and release automation | [fastlane](https://github.com/fastlane/fastlane) | MIT; signing, TestFlight, Play uploads |
| Cloud builds for RN/Expo | [EAS](https://docs.expo.dev/eas/) | Free tier, paid plans |
| Crash reporting | [Sentry](https://github.com/getsentry/sentry), [Firebase Crashlytics](https://firebase.google.com/docs/crashlytics) | FSL (self-host) / free |
| Local DB | [SQLDelight](https://github.com/sqldelight/sqldelight), [GRDB](https://github.com/groue/GRDB.swift), [Drift](https://github.com/simolus3/drift) | Apache-2.0 / MIT / MIT |
| Sync engine | [PowerSync](https://www.powersync.com/), [ElectricSQL](https://github.com/electric-sql/electric) | Open-core / Apache-2.0 |
| CRDTs for collaborative data | [Automerge](https://github.com/automerge/automerge), [Yjs](https://github.com/yjs/yjs) | MIT |
| Android startup and jank | [Macrobenchmark / Baseline Profiles](https://developer.android.com/topic/performance/baselineprofiles/overview) | Apache-2.0 |
| E2E UI tests | [Maestro](https://github.com/mobile-dev-inc/maestro) | Apache-2.0; YAML flows for iOS and Android |
| Accessibility checks | [Accessibility Scanner](https://play.google.com/store/apps/details?id=com.google.android.apps.accessibility.auditor), Xcode Accessibility Inspector | Free |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Drive simulators and devices (tap, screenshot, read UI tree) | [mobile-mcp](https://github.com/mobile-next/mobile-mcp) | Mobile Next, Apache-2.0; iOS simulator and Android emulator/devices |
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; still check the version it returns |

## Learning (books, courses, guides)
- [Android Basics with Compose](https://developer.android.com/courses/android-basics-compose/course) — free official course.
- [Develop in Swift tutorials](https://developer.apple.com/tutorials/develop-in-swift) — official SwiftUI path.
- [Now in Android](https://github.com/android/nowinandroid) — reference app for architecture, offline-first, modularization.

## Quick references and cheat sheets
- [OWASP MASVS](https://mas.owasp.org/MASVS/) — mobile security requirements (see `mobile-app-security`).
- [Android API levels](https://apilevels.com/) — version, API level, and market share at a glance.

## Communities
- [r/androiddev](https://www.reddit.com/r/androiddev/), [r/iOSProgramming](https://www.reddit.com/r/iOSProgramming/), [Apple Developer Forums](https://developer.apple.com/forums/).
