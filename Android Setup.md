# Android setup

Install [Termux from GitHub](https://github.com/termux/termux-app), not from the Play Store, because Play Store builds no longer receive updates.

## Install dependencies

Open Termux and update its package index and installed packages:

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
pip install --upgrade pip setuptools
```

## Install the project

The dependencies come from `pyproject.toml`. On Android, the project configuration selects Pydantic 1 because PyPI does not currently provide Android/Termux wheels for Pydantic 2's `pydantic-core` dependency:

```bash
pip install --editable .
```

You can confirm the backend that keyring is using (will most likely be plain text)
```bash
python -c "import keyring; print(keyring.get_keyring())"
```

## Run the application

```bash
python -m main
```

`privvyceedev` is registered by the `[project.scripts]` entry in `pyproject.toml`.
Installing with `pip install --editable .` creates that command inside the
project's `.venv/bin` directory. It works from any directory while the virtual
environment is activated:

```sh
source "$HOME/Privvy_Cee_TUI/.venv/bin/activate"
cd ~
privvyceedev
```

To run it from any directory without activating the environment each time, add
the virtual environment's `bin` directory to Termux's Bash `PATH`:

```sh
printf '\nexport PATH="$HOME/Privvy_Cee_TUI/.venv/bin:$PATH"\n' >> ~/.bashrc
source ~/.bashrc
```

If you cloned the repository somewhere other than `~/Privvy_Cee_TUI`, replace
that path with the actual checkout path. Then test from outside the repository:

```sh
cd ~
command -v privvyceedev # Should return the path
```

Run from anywhere

```bash
privvyceedev
```

## Keyring limitations

Termux does not provide the Windows Credential Manager or a desktop Linux Secret Service by default. The Python `keyring` package may therefore have no usable Android backend.

The application has some credential fallback behaviour due to the use of the `keyrings.alt` package, but keyring-backed credential storage may not be secure or reliable on Android until a compatible backend is configured.

## Troubleshooting

- **Keyboard behaviour:** Android keyboards such as Gboard may behave differently in a terminal. Textual TUI shortcuts can also depend on the keyboard and Termux terminal settings.
- **Color or rendering issues:** Install the terminal library if needed:

  ```bash
  pkg install ncurses -y
  ```