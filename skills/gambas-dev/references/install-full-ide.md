# Install Gambas 3 — Full IDE from scratch

Target: a machine with a desktop session where an AI agent will drive Gambas development.
This doc is written to be **executed by an AI agent**: every step is a concrete command with a
verification. Run the checks and report their output; never claim success from an install command
alone.

## Correct package names (verified)

| Package | Provides | Needed for IDE |
| --- | --- | --- |
| `gambas3` | meta package: IDE + runtime + devel + common components | yes (simplest) |
| `gambas3-ide` | the graphical IDE only | yes |
| `gambas3-devel` | `gbc3` compiler, `gba3` archiver, `gbi3` informer | yes (pulled in) |
| `gambas3-runtime` | `gbx3` interpreter | yes (pulled in) |
| `gambas3-gb-*` | individual components (net.curl, gtk3, etc.) | as needed |

Note: the package is **`gambas3-devel`**, NOT `gambas3-dev-tools`. The latter does not exist
in Debian/UOS repos. `gambas3-devel` is the one that installs the compiler toolchain.

## Decision: which source?

1. **Standard Debian / Ubuntu** — use the distro repo. One command. Version depends on release
   (bookworm = 3.18.0, trixie = 3.20.2, ubuntu 24.04 = 3.18.0).
2. **UOS / 统信 / other distro whose repo has no gambas3** — add a pinned Debian bookworm repo
   (see §2). Do NOT skip the pin, or apt may replace system libraries.
3. **Need newer version than the repo offers** — use the openSUSE Build Service (OBS) repo (§3),
   or compile from source (last resort, see `install-toolchain-only.md` §4 for the dependency set).

Always check first:

```bash
apt-cache policy gambas3 | head -20
```

If it shows a candidate, go §1. If "Unable to locate package", go §2.

---

## §1. Standard Debian / Ubuntu (repo has gambas3)

```bash
sudo apt-get update
sudo apt-get install -y gambas3
```

That meta package pulls the IDE + compiler + runtime + the common component set. Verify:

```bash
gambas3 --version          # IDE version
gbc3 -V && gbx3 -V && gba3 -V && gbi3 -V
```

If `gambas3` is not installed as a command but the IDE is present, launch by desktop menu entry
("Gambas 3") or `gambas3` binary under `/usr/bin`.

## §2. UOS / 统信 (no gambas3 in official repo) — pinned Debian repo

Verified working on UOS 25 (snipe, Debian bookworm base, glibc 2.38) on 2026-12-07.

**Safety first: snapshot the VM before changing apt sources.** On PVE:

```bash
qm snapshot <VMID> before-gambas-install
```

**Step 1 — add Debian bookworm repo with a pin.** The pin makes apt prefer UOS packages and only
take gambas packages from Debian. Without it, apt will try to upgrade libc/systemd and break UOS.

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
```

`trusted=yes` is needed because Debian's InRelease key is absent on UOS; the pin + HTTPS keep
this controlled. Do not add `bookworm-updates` or `backports` unless you need a newer version.

**Step 2 — install the IDE and toolchain.**

```bash
sudo apt-get install -y --no-install-recommends \
  gambas3 gambas3-ide gambas3-devel gambas3-runtime
```

`--no-install-recommends` prevents a huge dependency pull (gstreamer / rpm / imagemagick etc.).
Add components as needed, e.g.:

```bash
sudo apt-get install -y --no-install-recommends \
  gambas3-gb-net-curl gambas3-gb-util-web gambas3-gb-gtk3
```

**Step 3 — verify no UOS system packages were replaced.**

```bash
apt-get -s install -y --no-install-recommends gambas3 | grep -E '^(Inst|Remv)' | grep -vE 'gambas|libgambas'
```

This line must be empty. If it lists libc/systemd/other base packages, STOP — the pin is not
working. Do not proceed.

**Step 4 — verify binaries.**

```bash
gbc3 -V && gbx3 -V && gba3 -V && gbi3 -V
```

Expected on bookworm: `3.18.0`. Write that number down — you must match `Version=` in `.project`
to it (see `project-format.md`).

**Step 5 — smoke test.** Create a tiny project, compile, run:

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
cd /tmp/gb-smoke && gbc3 -a -t -g && gbx3 .
```

Expected output: `OK`. If you get `Unknown identifier` on basic keywords, the toolchain version
and project `Version=` do not match.

## §3. Newer version via OBS repo (Debian 12/13)

Only when the distro repo version is too old and the project needs a newer feature. Example for
Debian 12 bookworm:

```bash
echo 'deb http://download.opensuse.org/repositories/home:/gambas:/stable/Debian_12/ /' | \
  sudo tee /etc/apt/sources.list.d/home:gambas:stable.list
curl -fsSL https://download.opensuse.org/repositories/home:gambas:stable/Debian_12/Release.key | \
  gpg --dearmor | sudo tee /etc/apt/trusted.gpg.d/home_gambas_stable.gpg >/dev/null
sudo apt-get update
sudo apt-get install -y gambas3
sudo apt-get install -f          # fix any partial dependency upgrade
```

Replace `Debian_12` with `Debian_13` for trixie, `Debian_Testing` for testing. Use the `master`
repo path instead of `stable` for the development version. If switching from master to stable,
delete the old list/key first.

## §4. Desktop session requirement

The IDE needs a graphical session. If the agent connects by SSH, set:

```bash
export DISPLAY=:0
export XAUTHORITY=/home/<user>/.Xauthority
export DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/<uid>/bus
```

Adjust `DISPLAY` / `XAUTHORITY` for the actual desktop (GDM/LightDM/SDDM). On UOS V25 with SPICE,
the desktop runs as the `uos` user; run the IDE as that user, not root. Headless compile/run with
`gbc3`/`gbx3` does **not** need any of these.

## §5. Final report the agent must produce

1. OS / version (`cat /etc/os-release | head -5`)
2. Install source used (distro repo / pinned Debian / OBS)
3. `gbc3 -V` output (version number)
4. Smoke test output (`OK` or the error)
5. Any UOS system packages that were touched (must be none)
