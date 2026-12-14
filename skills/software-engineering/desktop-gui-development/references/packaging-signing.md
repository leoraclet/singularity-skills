# Packaging, signing, and notarization

Requirements change (certificate validity, eligibility, CA rules): verify on the vendor pages.

## Contents
- Windows
- macOS
- Linux
- CI and key handling

## Windows

Formats:
- **MSIX**: clean install/uninstall, containerized registry/filesystem writes, App Installer
  auto-updates, required for some Store features. Limits: services, drivers, shell extensions
  need extra work. Tooling: MSIX Packaging Tool, `makeappx`, WiX v5+ or framework packagers.
- **MSI (WiX Toolset)**: enterprise-friendly (Group Policy, Intune), per-machine installs,
  upgrade codes. Keep `UpgradeCode` stable forever; change `ProductCode` every version
  (major upgrade).
- **EXE installers** (NSIS, Inno Setup): simple, per-user installs to `%LOCALAPPDATA%` need no admin.
- Microsoft Store accepts MSIX (Store re-signs it, no cert needed) and unpackaged Win32
  MSI/EXE (you sign).

Signing (Authenticode):
- Code-signing private keys must live in an HSM or cloud key service (CA/Browser Forum rule);
  file-based PFX certs are no longer issued.
- Options: Azure Artifact Signing (formerly Trusted Signing; cheap, short-lived certs,
  eligibility limited by country/entity type: check current), cloud HSM certs from a CA
  (DigiCert KeyLocker, SSL.com eSigner...), or a USB token cert.
- EV certificates no longer grant instant SmartScreen reputation; reputation accrues with
  downloads. Expect warnings for early releases; Store distribution avoids them.
- Public code-signing certs (OV and EV) issued since 1 March 2026 last at most 460 days
  (CA/Browser Forum ballot CSC-31): plan yearly renewal and re-keying in CI.
- Always timestamp signatures (`signtool sign /tr <RFC3161 URL> /td sha256 /fd sha256`) so they
  stay valid after the cert expires. Sign every PE inside the installer too.

## macOS

1. Developer ID Application certificate (Apple Developer Program). Mac App Store uses different
   certs and requires the App Sandbox.
2. Sign inner code first (frameworks, helpers, dylibs), then the app; enable hardened runtime
   (`--options runtime`) with only the entitlements needed (JIT for Electron/V8:
   `com.apple.security.cs.allow-jit`; avoid `disable-library-validation` unless plugins require it).
3. Package as DMG or pkg (pkg needs a Developer ID Installer cert).
4. Notarize: `xcrun notarytool submit App.dmg --keychain-profile PROFILE --wait`; on failure fetch
   the log with `xcrun notarytool log`.
5. Staple: `xcrun stapler staple App.dmg` so Gatekeeper works offline.
6. Verify: `spctl -a -vvv -t install App.dmg` and `codesign --verify --deep --strict -vv App.app`.
- Universal binaries (arm64 + x86_64) unless dropping Intel deliberately.
- Distributing via zip: use `ditto -c -k --keepParent` to preserve signatures.

## Linux

- **Flatpak / Flathub**: sandboxed; request minimal permissions; use XDG portals for files,
  notifications, screenshots; manifest builds from source; Flathub reviews submissions and
  handles updates. Provide AppStream metainfo (screenshots, release notes) and a `.desktop` file.
- **AppImage**: single portable file; build on the oldest glibc you support; users integrate it
  themselves; add update info for AppImageUpdate if auto-update is wanted.
- **Snap**: Snap Store, strict confinement with interfaces; auto-updates; Ubuntu-centric.
- **.deb/.rpm**: for distro repos or your own APT/DNF repo (GPG-signed); declare dependencies
  properly rather than bundling everything.
- Follow XDG Base Directory spec for config/data/cache; icons in hicolor theme sizes.

## CI and key handling

- Build each OS on its own runner (macOS signing requires macOS). Store certs/keys in the CI
  secret store or a cloud signing service; never commit them.
- Separate signing job with restricted access; sign only tagged release builds.
- Keep a release checklist: version bump, changelog, sign, notarize, checksum (SHA-256) and
  publish, update feed, smoke-test install on clean VMs (Windows, macOS, one Linux distro).
- Generate an SBOM and include third-party license notices in the app (About dialog).
