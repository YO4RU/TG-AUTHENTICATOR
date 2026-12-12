<div align="center">

# `xMaSrY` / AUTHENTICATOR

### YOUR ACCOUNTS. YOUR CODES. ONE PRIVATE CONTROL PANEL.

<p>
  <img src="https://img.shields.io/badge/STATUS-PRIVATE%20PROJECT-B5121B?style=for-the-badge&labelColor=090909" />
  <img src="https://img.shields.io/badge/PYTHON-3.9%2B-ECE9E4?style=for-the-badge&labelColor=090909" />
  <img src="https://img.shields.io/badge/PLATFORM-TELEGRAM-B5121B?style=for-the-badge&labelColor=090909" />
</p>

**A Telegram-based TOTP authenticator built for fast access and encrypted storage.**

[DEVELOPER @YO4RU](https://t.me/YO4RU)

</div>

---

```text
  ┌──────────────────────────────────────────────┐
  │                                              │
  │   xMaSrY AUTHENTICATOR                       │
  │                                              │
  │   SCAN   /   GENERATE   /   PROTECT          │
  │                                              │
  │   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━    │
  │   PRIVATE TOTP MANAGEMENT                   │
  │                                              │
  └──────────────────────────────────────────────┘
```

## / THE SYSTEM

No crowded screens. No unnecessary steps.

Add your 2FA accounts through a QR image, an `otpauth://` link, or manual setup. View live verification codes from a Telegram dashboard, manage saved accounts, and keep account records encrypted at rest.

## / CORE FEATURES

| MODULE | CAPABILITY |
|:--|:--|
| `01` · GENERATOR | Live TOTP codes with automatic dashboard refresh |
| `02` · QR IMPORT | Read authenticator QR images directly in the bot |
| `03` · URI IMPORT | Import `otpauth://totp/...` links |
| `04` · MANUAL SETUP | Add an account using its Base32 secret |
| `05` · ALGORITHMS | SHA1 · SHA256 · SHA512 |
| `06` · CODE CONTROL | Show or hide codes, with remaining-time display |
| `07` · ACCOUNT CONTROL | Rename and delete saved accounts |
| `08` · ENCRYPTION | Fernet-encrypted account records |
| `09` · BACKUP | Timestamped backups and restore support |
| `10` · ACCESS CONTROL | Private-chat operation and per-user rate limiting |

## / PREVIEW THE WORKFLOW

```text
      TELEGRAM
         │
         ▼
   ┌───────────────┐
   │  MAIN PANEL   │
   └───────┬───────┘
           │
     ┌─────┼──────────┐
     ▼     ▼          ▼
   SCAN   IMPORT    MANUAL
     │     │          │
     └─────┼──────────┘
           ▼
   ┌───────────────┐
   │  ENCRYPTED DB │
   └───────┬───────┘
           ▼
   ┌───────────────┐
   │ LIVE OTP CODE │
   └───────────────┘
```

## / INSTALLATION

**Requirements:** Python 3.9+ and a Telegram bot token from [@BotFather](https://t.me/BotFather).

```bash
git clone https://github.com/YO4RU/TG-AUTHENTICATOR.git
cd REPOSITORY
python -m pip install pyTelegramBotAPI pyotp cryptography Pillow numpy
```

Optional QR-decoding backends:

```bash
python -m pip install opencv-python pyzbar
```

The project includes its own QR decoder in `xQR.py`; OpenCV and `pyzbar` are optional fallback backends. `pyzbar` may require the system ZBar library.

## / CONFIGURATION

Set your Telegram bot token as an environment variable.

**Linux / Termux**
```bash
export BOT_TOKEN="YOUR_TELEGRAM_BOT_TOKEN"
```

**Windows PowerShell**
```powershell
$env:BOT_TOKEN="YOUR_TELEGRAM_BOT_TOKEN"
```

> **One required source edit:** `GeTToKeN()` in `xCoRe.py` currently starts with a placeholder token assignment. Replace that first assignment with:

```python
tOkEn = os.environ.get("BOT_TOKEN", "").strip()
```

Keep the existing `token.txt` and hidden-input fallback logic below it. Never commit your real token.

## / LAUNCH

```bash
python main.py
```

Open your bot in Telegram:

```text
/start
```

The bot operates in private chats. Group messages and bot accounts are ignored.

## / ADD YOUR FIRST ACCOUNT

Choose `ADD ACCOUNT`, then use one of the available routes:

- **SCAN QR** — send a QR screenshot as a photo or image document.
- **OTPAUTH URI** — send a valid `otpauth://totp/...` link.
- **MANUAL SETUP** — provide the service name, account name, and Base32 secret.

**Limits:** Up to 20 accounts per Telegram user. QR images are limited to 5 MB and are also checked against an internal pixel limit. Duplicate secrets are rejected.

## / PROJECT STRUCTURE

```text
.
├── main.py       # Telegram interface, menus and handlers
├── xCoRe.py      # TOTP engine, encrypted storage, backup/restore
├── xQR.py        # QR image detection and decoding
│
├── secret.key    # Fernet encryption key (generated at runtime)
├── users.json    # Encrypted user/account records
├── users.json.bak
├── users.json.lock
└── backups/      # Timestamped database backups
```

Keep the three Python source files together. `main.py` imports `xCoRe.py` and `xQR.py`.

## / BACKUP & RESTORE

Create a backup:

```bash
python main.py --backup
```

Restore a backup:

```bash
python main.py --restore backups/users-YYYYMMDD-HHMMSS.json
```

The restore process validates encrypted records before replacing the database. If a current database exists, it is copied into `backups/` first.

## / SECURITY NOTES

- Account records are encrypted at rest using Fernet.
- `secret.key` is essential. Without the matching key, encrypted records cannot be decrypted.
- Store `secret.key` separately in a secure location. Do not publish it.
- Never commit `users.json`, `secret.key`, backups, bot tokens, or raw 2FA secrets to a public repository.
- QR decoding happens locally inside the bot process; no external QR-decoding service is used.
- Images and secrets sent to the bot still pass through Telegram. Use a bot and server you trust.

**This is not a replacement for secure server administration.** Protect the machine, environment variables, backups, and bot access.

## / BUILT WITH

`Python` · `pyTelegramBotAPI` · `pyotp` · `cryptography` · `Pillow` · `NumPy`

## / DISCLAIMER

This is an independent project and is not affiliated with Google, Microsoft, Telegram, or any service whose accounts may be added to it. TOTP compatibility depends on the parameters encoded in the imported account setup.

## / LICENSE

This project is licensed under the [MIT License](https://github.com/YO4RU/TG-AUTHENTICATOR/blob/main/LICENSE).

You are free to use, modify, distribute, and sublicense this software, subject to the terms of the MIT License.

---

<div align="center">

**BUILT WITH PRECISION.**

[ `@YO4RU` ](https://github.com/YO4RU)

<sub> xMaSrY AUTHENTICATOR · PRIVATE TOTP MANAGEMENT </sub>

</div>
