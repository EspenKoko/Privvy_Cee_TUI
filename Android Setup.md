# Android setup

Install [Termux from GitHub](https://github.com/termux/termux-app), not from the Play Store, because Play Store builds no longer receive updates.

## Install dependencies

In the Termux terminal:

```bash
pkg update && pkg upgrade -y
pkg install python python-pip git openssl ca-certificates -y
```

Verify Python and OpenSSL:

```bash
python --version
python -c "import ssl; print(ssl.OPENSSL_VERSION)"
```

## Pull the repository

```bash
git clone --depth 1 https://github.com/EspenKoko/Privvy_Cee_TUI.git
cd Privvy_Cee_TUI
```

## Setup the application

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools
```

## Install the project

The dependencies come from `pyproject.toml`. On Android, the project configuration selects Pydantic 1 because PyPI does not currently provide Android/Termux wheels for Pydantic 2's `pydantic-core` dependency:

```bash
python -m pip install --editable .
```

## Run the application

```bash
python main.py
```

## Keyring limitations

Termux does not provide the Windows Credential Manager or a desktop Linux Secret Service by default. The Python `keyring` package may therefore have no usable Android backend.

The application has some credential fallback behavior, but keyring-backed credential storage may not be secure or reliable on Android until a compatible backend is configured.

## Troubleshooting

- **Keyboard behavior:** Android keyboards such as Gboard may behave differently in a terminal. Textual TUI shortcuts can also depend on the keyboard and Termux terminal settings.
- **Color or rendering issues:** Install the terminal library if needed:

  ```bash
  pkg install ncurses -y
  ```
