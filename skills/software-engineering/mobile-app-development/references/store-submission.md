# Store submission and distribution

All dates and fees here change at least yearly: verify on the official page before relying on them.

## Contents
- Apple App Store checklist
- Google Play checklist
- Review traps by guideline
- EU distribution under the DMA
- Android outside Play (developer verification)

## Apple App Store checklist

1. Apple Developer Program membership (organization needs a D-U-N-S number). EU: declare trader
   status (Digital Services Act) or the app is removed from EU storefronts.
2. Build with the required Xcode/SDK (Xcode 26 and 26-series SDKs since 28 Apr 2026); minimum
   deployment target iOS 13 for uploads since 9 Sep 2026.
3. `PrivacyInfo.xcprivacy` present in the app and in every listed third-party SDK; required-reason
   API codes match real use. Xcode "Generate Privacy Report" from the archive to check.
4. Purpose strings for every permission; ATT prompt if tracking.
5. App Privacy section in App Store Connect matches the SDK inventory.
6. Age rating questionnaire answered (updated tiers; verify current questions).
7. Sign-in: if you offer third-party or social login, also offer a privacy-focused login option
   (Sign in with Apple satisfies it). In-app account deletion if accounts can be created.
8. Review notes: demo credentials, how to reach gated features, hardware needed. Backend live.
9. Screenshots per required device size; no prices or "free" claims that may go stale.
10. TestFlight external test first; builds expire after 90 days.

## Google Play checklist

1. Play Console account: personal accounts created after 13 Nov 2023 need a closed test with 12+
   testers opted in for the previous 14 days, then apply for production access. Organization
   accounts skip this but need D-U-N-S. Identity verification is mandatory for all.
2. Target API level per the current requirement (Android 16 / API 36 for new apps and updates from
   31 Aug 2026; existing apps below API 35 stop being offered to new users on newer devices).
3. Upload an AAB; Play App Signing enabled; upload key backed up.
4. Data safety form, content rating (IARC), target audience (Families policy if children), ads
   declaration, privacy policy URL, app access instructions for reviewers.
5. Sensitive permissions need a declaration form: SMS/Call log, all-files access,
   `QUERY_ALL_PACKAGES`, background location, exact alarms, full-screen intent, foreground
   service types (each type must match a permitted use).
6. Native libraries 16 KB page aligned (check app bundle explorer).
7. Pre-launch report (Firebase Test Lab robots) reviewed before rollout.

## Review traps by guideline (Apple numbering)

| Guideline | Typical rejection | Prevention |
|---|---|---|
| 2.1 App completeness | Crash on review device, dead links, placeholder content | Test release build on oldest supported iOS; demo account |
| 2.3 Metadata | Screenshots not showing the app in use, keyword stuffing | Real screens, honest description |
| 3.1.1 In-app purchase | Unlocking digital content via own payments | StoreKit, or region-specific external-purchase entitlements (US link-outs, EU terms) |
| 4.2 Minimum functionality | Web wrapper, single-feature app | Native features, offline value |
| 4.3 Spam | Many near-identical apps | One app with options |
| 5.1.1 Data collection | Requiring login for non-account features, vague purpose strings | Optional login, specific strings |
| 5.1.2 Data use | Tracking without ATT | ATT or remove tracking SDKs |

Google Play equivalents: deceptive behavior, broken functionality, policy declarations missing,
and metadata policy (no ranking claims, no emoji spam in titles).

## EU distribution under the DMA (iOS)

- iOS in the EU allows alternative app marketplaces and direct web distribution. Apps still go
  through Apple notarization (automated checks plus limited human review) even off-store.
- Apple's single EU business terms (announced Aug 2026, effective 1 Oct 2026; verify current):
  per-install Core Technology Fee replaced by a 5% Core Technology Commission on digital sales
  for off-store distribution; App Store apps in the EU pay 26% on IAP, 20% with alternative payment
  processing, 15% on link-outs (15% / 10% / 10% for Small Business and partner programs, and IAP
  subscriptions after year one); payment choice locked 12 months.
- Marketplace operators and web distributors must meet Apple's eligibility criteria (financial
  standing, membership in good standing).
- Decide only after modelling revenue under each option; the European Commission's assessment of
  these terms may change them again.

## Android outside Play (developer verification)

- Certified Android devices require apps to come from a verified developer: enforced from
  30 Sep 2026 in Brazil, Indonesia, Singapore, Thailand, expanding worldwide from 2027.
- Register via Play Console (already-verified Play developers) or the Android Developer Console
  for off-Play distribution; register package names and signing keys.
- Limited distribution accounts (students, hobbyists; no ID or fee) can share an app with up to
  20 devices; ADB and an
  advanced user flow still allow installing unregistered apps.
- Alternative stores (F-Droid, Samsung Galaxy Store, Amazon Appstore, Huawei AppGallery) have their
  own signing and review rules; F-Droid builds from source and rejects proprietary tracking SDKs.
