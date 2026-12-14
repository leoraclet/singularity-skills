---
name: personal-cybersecurity
description: Digital security for individuals and families — password managers (Bitwarden, KeePassXC), passkeys and 2FA, recovery codes, securing the email and phone accounts first, SIM swap, device updates, 3-2-1 backups of personal data, recognizing phishing and scams, privacy settings, reacting to a data breach or hacked account, and French victim resources (17Cyber, cybermalveillance.gouv.fr, Perceval, THESEE). Use when someone wants to protect their accounts or family, got a suspicious SMS, email or call, had an account hacked or taken over (Gmail, social media, messages sent to contacts), saw their email in a breach, lost money to a scam or card fraud, or sets up a child's phone. Mots-clés FR — sécurité informatique, mot de passe, gestionnaire de mots de passe, double authentification, compte piraté, hameçonnage, phishing, arnaque, fraude carte bancaire, faux conseiller bancaire, virement frauduleux, escroquerie, contrôle parental, fuite de données, cybermalveillance, sauvegarde
license: MIT
---

# Personal Cybersecurity (individuals and families)

Defensive only: protect your own accounts and devices and those of family members who agree
(children under your authority). Machine-level hardening, disk encryption and admin baselines:
`system-hardening`. Backups in depth: `backup-disaster-recovery`. Spotting scam emails:
`email-reading-triage`. Rights, complaints and refunds: `citizen-rights-france`.

## 0. Emergency first (account hacked, money lost, ongoing scam)

| Situation | Do now, in this order |
|---|---|
| Card details given or unknown card payment | Call the bank's opposition line (or app) to block the card; note the opposition number; then report on **Perceval** (service-public, needs FranceConnect, card still in your possession); contest the debit in writing with the bank. Unauthorized payments must be refunded promptly unless the bank proves gross negligence (Code monétaire et financier; 13 months to contest): verify current, see service-public F31324 |
| Transfer to a scammer, fake bank advisor, fake investment | Call the bank immediately (recall request), then complain to police/gendarmerie; investment scams: also report to AMF (`personal-finance-france`) |
| Email or social account taken over | From a clean device: password reset, sign out all sessions, check recovery email/phone and forwarding rules, re-enroll 2FA; warn contacts the account may send scams |
| Phone suddenly has no signal and SMS codes fail | Possible **SIM swap**: call the operator from another phone, freeze the line, then secure the bank and email |
| Sextortion, threats, harassment, illegal content | Do not pay; keep evidence (screenshots with URL and date); report illegal content on **Pharos** (internet-signalement.gouv.fr); minors: 3018 (e-Enfance) |
| Unsure what happened | **17Cyber** (17cyber.gouv.fr): official diagnostic and chat with police/gendarmerie and cybermalveillance.gouv.fr, routes to the right channel |

Complaints: online scam (e-commerce, fake ad, extortion by email, etc.) via **THESEE** (online
complaint via service-public, FranceConnect); otherwise any police station or gendarmerie
(they must accept the complaint) or pre-complaint online. Keep: dates, amounts, IBANs, phone
numbers, URLs, screenshots, emails with headers. Never pay a "recovery" service that promises to
get money back: it is the second wave of the scam.

## 1. Priority order (protect what resets everything else)

1. **Main email account** (it resets every other password) and the **phone line** (SMS codes).
2. Password manager itself, bank, government (FranceConnect / impots / ameli), Apple/Google
   account (controls the phone, photos, backups).
3. Social networks, shopping, the rest.

For each: unique password from the manager, 2FA on, recovery codes stored, recovery email and
phone up to date, unknown sessions and devices removed.

## 2. Passwords and password manager

- One manager for the household. Default: **Bitwarden** (open source, free tier with sync,
  family plan, self-host via Vaultwarden for technical users). Offline/local-only:
  **KeePassXC** (GPL, a single encrypted file you sync yourself). Polished paid option with
  good family sharing: 1Password (paid). Built-in Apple Passwords or Google Password Manager
  are acceptable for non-technical people who stay in one ecosystem.
- Master password: a passphrase of 5-6 random words (diceware), never reused, written on paper
  stored at home for the emergency kit. Enable 2FA on the manager.
- Generated passwords of 16+ random chars for everything else; the manager's breach and reuse
  report fixes the worst first.
- Emergency access: Bitwarden/1Password emergency access or a sealed envelope with master
  password + recovery codes for a trusted person (ties to `family-succession-france`).

## 3. Passkeys and 2FA

- Strength order: **passkeys** / FIDO2 security key (phishing-resistant) > authenticator app
  (TOTP: Aegis or Ente Auth on Android, Ente Auth or the manager's TOTP on iOS) > push approval
  > SMS > nothing. SMS is still better than nothing but is exposed to SIM swap and phishing.
- Turn passkeys on where offered (Google, Apple, Microsoft, PayPal, many banks via app). Store
  them in the password manager or the platform keychain; register at least two (phone + key or
  second device) so losing one device is not a lockout.
- Banks: strong authentication through the bank app (DSP2); never validate a payment in the app
  you did not start yourself, whatever the caller says.
- **Recovery codes**: download at 2FA setup, print or store in the manager plus a paper copy;
  test one code on a low-risk account to know the flow.
- Check which sites support what at 2fa.directory and passkeys.directory.

## 4. Phone line and SIM swap

- Ask the operator for a **SIM/portability PIN or extra verification** if offered; use a
  different, secret email for the operator account.
- Lock screen PIN (6+ digits) and SIM PIN; Find My / Find My Device on; eSIM transfers require
  device authentication (keep it so).
- Where possible move 2FA off SMS for email and bank-like accounts.

## 5. Devices, home network, backups

- Automatic updates on phones, computers, browsers, router and NAS. Replace phones and routers
  that no longer get security updates (check the vendor's support end date).
- Router (box): change default admin password, WPA3 (or WPA2/WPA3 mixed) with a long Wi-Fi key,
  WPS off, firmware auto-update, separate guest Wi-Fi for visitors and cheap IoT devices,
  remote admin off. Deeper: `network-engineering`, `home-automation`.
- Full-disk encryption on laptops and phones (default on modern phones; see `system-hardening`).
- **Backups 3-2-1**: 3 copies, 2 media, 1 off-site (cloud or a disk at a relative's). Photos and
  documents first. Cloud sync is not a backup alone (deletion and ransomware sync too): keep one
  versioned or offline copy and test a restore twice a year. Tools: restic or Duplicati for
  technical users, the OS backup (Time Machine, Windows File History) plus a cloud with version
  history for others.

## 6. Phishing and scam recognition

Red flags: urgency or fear (account blocked, fine, parcel fee, CPF, Ameli card renewal),
request for a code, a payment validation or a remote-control app, a "bank advisor" asking to
move money to a "safe account", a familiar contact with a new number ("Hi mum, new phone"),
links to look-alike domains, QR codes in letters or on parking meters. French public bodies
never ask for card data by SMS or email.

Rules: never act from the message; open the official app or type the address yourself; call
back on the number printed on the card or contract, not the one given. Forward scam SMS to
**33700** and phishing emails to signal-spam.fr; report sites on
internet-signalement.gouv.fr (Pharos). For email reading and header checks:
`email-reading-triage`.

## 7. Data breach response

1. Check the address on haveibeenpwned.com (subscribe to alerts) and the manager's breach report.
2. Change the password on the breached site and anywhere it was reused; turn on 2FA.
3. If ID documents or IBAN leaked: watch bank statements, beware of targeted calls quoting your
   real data (breaches of French operators, health insurers and retailers fuel "fake advisor"
   scams); report identity theft to police if documents are misused.
4. The organization must notify the CNIL and, if high risk, you; you can ask what data they hold
   (`gdpr-compliance`, complaint to CNIL if no answer within one month).

## 8. Kids and family

- Children's accounts: Apple Family Sharing / Screen Time, Google Family Link, console parental
  settings, router-level DNS filtering. Since French law (loi Studer), devices sold in France
  must offer a parental control at first setup: activate it. Ages and screen time guidance on
  jeprotegemonenfant.gouv.fr.
- Social networks: minimum age 13 in platform terms; the French ban for under-15s (loi du
  24 août 2026) was censured by the Conseil constitutionnel (décision 2026-911 DC, 14 Aug 2026)
  and a new text is being prepared: verify current, rely on parental controls meanwhile.
- Talk before locking: explain sextortion and grooming, agree the child tells you without
  punishment. Helpline **3018** (free, anonymous, can get content removed fast).
- Don't post children's photos publicly (location, school, future identity theft).
- Elderly relatives: set up the manager or a simple written-password book kept at home,
  call-blocking on the phone, and a family rule "call me before paying anyone".

## 9. Privacy settings (one pass per year)

Review app permissions (location, microphone, contacts), ad tracking off (iOS "Ask app not to
track", Android delete advertising ID), social profiles visible to friends only, old accounts
deleted, location history off, browser with tracker blocking (Firefox, Brave) plus uBlock
Origin. Opt out of marketing calls: since August 2026 prior consent is required (see
`citizen-rights-france`).

## Traps

| Trap | Fix |
|---|---|
| Securing social accounts but not the email that resets them | Email and phone line first |
| 2FA on, recovery codes not saved, phone lost | Save codes at setup; register two passkeys/devices |
| "Bank" calls and asks to validate an operation to cancel fraud | Hang up, call the number on the card |
| Paying a ransom or a "fund recovery" firm | Never; complain and report |
| Cloud sync treated as backup | Versioned or offline copy, tested restore |
| Same password with a variant (Password1!, Password2!) | Generated unique passwords |
| Installing a remote-control app at a caller's request | Never, whoever claims to call |
| Router never updated, default admin password | Change it, auto-update, replace if unsupported |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Email, phone line, password manager and bank have unique passwords, 2FA (passkey or app where
  offered) and saved recovery codes; a second passkey or device is registered.
- Every household member uses the manager; reused passwords flagged by its report are fixed.
- Devices and router update automatically; a 3-2-1 backup exists and one restore was tested.
- Children's devices have parental controls and the family knows 17Cyber and 3018.
- For an incident: card blocked or bank called, evidence saved, report filed on the right channel
  (Perceval, THESEE, Pharos or police), and passwords and sessions reset.
