# Install Gambas 3 — Compiler toolchain only (headless / CI)

Target: a machine or container with **no desktop**, where an AI agent only edits text files and
runs `gbc3` / `gba3` / `gbx3` / `gbi3`. This is the recommended setup for automation — it installs
in seconds, has no GUI dependency, and is enough for the full edit → compile → run → fix loop.

This doc is written to be **executed by an AI agent**: concrete commands with verification at each
step. Report the outputs; never claim success from an install command alone.

## Correct package names (verified)

| Package | Provides | Why needed |
| --- | --- | --- |
| **`gambas3-devel`** | `gbc3` (compiler), `gba3` (archiver), `gbi3` (informer) | core toolchain |
| **`gambas3-runtime`** | `gbx3` (interpreter) | running compiled projects |
| `gambas3-gb-*` | individual components | only if code imports them |

- The compiler package is **`gambas3-devel`** — it contains the compiler, archiver and informer.
  `gambas3-dev-tools` does NOT exist in Debian/UOS repos; do not use that name.
- `gambas3-devel` depends on `gambas3-runtime`, so installing `gambas3-devel` alone is usually
  enough, but install both explicitly to be safe.
- **Do NOT install `gambas3` or `gambas3-ide`** — those pull the GUI and a large dependency tree.

## Decision: which source?

```bash
apt-cache policy gambas3-devel | head -20
```

- Candidate shown → §1 (standard repo).
- "Unable to locate package" → §2 (UOS / repo without gambas — pinned Debian repo).
- Need a newer version → §3 (OBS) or §4 (build from source).

---

## §1. Standard Debian / Ubuntu / CI image

```bash
sudo apt-get update
sudo apt-get install -y --no-install-recommends gambas3-devel gambas3-runtime
```

Add only the components your code actually imports. Common ones:

```bash
sudo apt-get install -y --no-install-recommends \
  gambas3-gb-net gambas3-gb-net-curl gambas3-gb-util-web \
  gambas3-gb-settings gambas3-gb-crypt gambas3-gb-image
```

A `.project` declaring `Component=gb.net.curl` needs the matching `gambas3-gb-net-curl` package;
a missing component shows up as `Unknown identifier` at compile time. See `project-format.md`.

## §2. UOS / 统信 (official repo has no gambas3) — pinned Debian repo

Verified working on UOS 25 (snipe, bookworm base, glibc 2.38) 2026-12-07. This exact recipe was
used to build the headless compiler on VM 192.168.168.209.

**Snapshot first** (PVE): `qm snapshot <VMID> before-gambas-install`

```bash
sudo tee /etc/apt/sources.list.d/debian-bookworm.list >/dev/null <<'EOF'
deb [trusted=yes] https://deb.debian.org/debian bookworm main
EOF

sudo tee /etc/apt/preferences.d/debian-bookworm-pin >/dev/null <<'EOF'
Package: *
Pin: origin deb.debian.org
Pin-Priority: 100
EOF

sudo apt-get update

sudo apt-get install -y --no-install-recommends \
  gambas3-devel gambas3-runtime \
  gambas3-gb-net-curl gambas3-gb-util-web
```

The last two components auto-pull `gambas3-gb-net`, `gb-gui`, `gb-gtk3`, `gb-image`. Result on
bookworm: version `3.18.0-4`, **0 UOS system packages replaced**.

**Mandatory safety check** — must output nothing:

```bash
apt-get -s install -y --no-install-recommends gambas3-devel gambas3-runtime \
  | grep -E '^(Inst|Remv)' | grep -vE 'gambas|libgambas'
```

If anything is listed (libc, systemd, etc.), the pin failed — STOP.

Why the pin: UOS's repo lacks gambas; adding Debian bookworm without a pin makes apt treat all
Debian packages as equal and it will try to downgrade/upgrade core system libraries. Pin priority
100 makes Debian packages "install only if not available elsewhere". `trusted=yes` is needed
because UOS lacks Debian's signing key; HTTPS + pin keep this acceptable.

## §3. Newer version via OBS repo (Debian 12/13)

```bash
echo 'deb http://download.opensuse.org/repositories/home:/gambas:/stable/Debian_12/ /' | \
  sudo tee /etc/apt/sources.list.d/home:gambas:stable.list
curl -fsSL https://download.opensuse.org/repositories/home:gambas:stable/Debian_12/Release.key | \
  gpg --dearmor | sudo tee /etc/apt/trusted.gpg.d/home_gambas_stable.gpg >/dev/null
sudo apt-get update
sudo apt-get install -y --no-install-recommends gambas3-devel gambas3-runtime
sudo apt-get install -f
```

Use `Debian_13` / `Debian_Testing` / `master` as appropriate.

## §4. Build from source (last resort, no apt package available)

Official wiki: https://gambaswiki.org/wiki/install . This needs ~40 dev packages; a minimal
bookworm dependency set from the official docs:

```bash
sudo apt-get update && sudo apt-get install -y \
  build-essential g++ automake autoconf libtool git \
  libbz2-dev libzstd-dev default-libmysqlclient-dev unixodbc-dev libpq-dev libsqlite3-dev \
  libglib2.0-dev libgtk2.0-dev libcurl4-gnutls-dev libpcre2-dev libxml2-dev libxslt1-dev \
  librsvg2-dev libpoppler-dev libpoppler-glib-dev libpoppler-cpp-dev libasound2-dev \
  libxtst-dev libffi-dev libepoxy-dev libimlib2-dev libv4l-dev \
  libgdk-pixbuf-xlib-2.0-dev linux-libc-dev libgstreamer1.0-dev \
  libgstreamer-plugins-base1.0-dev libcairo2-dev libgsl-dev libncurses-dev \
  libgmime-3.0-dev libalure-dev libgmp-dev libgtk-3-dev \
  libsdl2-dev libsdl2-mixer-dev libsdl2-ttf-dev libsdl2-image-dev sane-utils \
  libdumb1-dev libqt5opengl5-dev libqt5svg5-dev libqt5x11extras5-dev \
  qtbase5-dev qtwebengine5-dev libwebkit2gtk-4.1-dev libssl-dev

git clone --depth=1 https://gitlab.com/gambas/gambas.git
cd gambas
./reconf-all
./configure -C --disable-keyring --disable-sqlite2 --disable-qt4 --disable-gtkopengl
make -j$(nproc)
sudo make install
```

Prefer packages over source whenever possible. If networking to GitLab fails, set
`http_proxy/https_proxy=http://192.168.168.2:20171` (see memory: proxy channel).

## §5. Verify the headless toolchain

```bash
gbc3 -V && gbx3 -V && gba3 -V && gbi3 -V
```

All four must print the **same version** (e.g. `3.18.0`). If one is missing, its package is not
installed. Version mismatch across tools is a real failure mode — Gambas toolchain components
must match.

Smoke test — compile, archive, run, with zero GUI:

```bash
mkdir -p /tmp/gb-smoke/.src
cat > /tmp/gb-smoke/.project <<'EOF'
Version=3.18.0
Startup=Main
EOF
cat > /tmp/gb-smoke/.src/Main.module <<'EOF'
Public Sub Main()
  Print "OK"
End
EOF
cd /tmp/gb-smoke
gbc3 -a -t -g
gba3 -o test.gambas
gbx3 .
# or: gbx3 test.gambas
```

Expected: `OK`. Set `Version=` in `.project` to the exact `gbc3 -V` number; a `3.22.99` project
fails on a `3.18.0` compiler.

No `DISPLAY`, `XAUTHORITY`, or `DBUS_SESSION_BUS_ADDRESS` is needed for the headless path.

## §6. Final report the agent must produce

1. OS / version and install source used
2. `gbc3 -V` / `gbx3 -V` / `gba3 -V` / `gbi3 -V` outputs (must agree)
3. Smoke test output (`OK`)
4. Confirmation that no system packages were replaced (UOS check was empty)
5. Which `gambas3-gb-*` components are installed (`dpkg -l | grep gambas3-gb`)
