# Hermes shellctl — SSH-layer audio bridge (voice over SSH)

Drive your **local microphone and speakers** from a Hermes TUI running on a
**remote** host, over your **existing SSH connection**. No extra tunnel, no
ControlMaster requirement, and no dependency on iTerm2 / a specific terminal
/ a specific OS.

Works on macOS, Linux, WSL, and any host that runs `ssh` (PuTTY included).
The client is a **single zero-dependency Python 3 file** (stdlib only) — it
installs on a locked-down corporate Mac with no admin/sudo and no package
manager.

## Why this exists

Upstream Hermes already ships a **local** voice stack (push-to-talk + VAD in
`hermes_cli/voice.py`, `tools/voice_mode.py`, `agent/transcription_provider`,
and the gateway `/api/audio/speak` + `/api/audio/transcribe` endpoints). That
stack assumes the microphone and speakers are on the **same box** as Hermes.

But a common setup is: Hermes runs on a remote EC2 instance and you connect
from a Mac over SSH. The mic and speakers are on the **Mac**, not the remote.
The remote's "microphone" and "speakers" are the remote host's — useless to
you.

shellctl bridges that gap. It is a small HTTP listener on **your** machine,
reachable by the remote host through a **reverse SSH forward**, so the remote
Hermes voice stack can:

- **play** its TTS audio on **your** speakers, and
- **record** **your** microphone and hand the audio to its own STT.

This branch is a purely **additive transport layer**. It does not touch or
duplicate the local push-to-talk / VAD logic; it only routes the audio
in/out across SSH so the existing pieces work from a remote TUI.

## The path: Mac → SSH → remote Hermes → back to Mac

```
Your Mac (mic + speakers)          existing SSH (any transport)     Hermes host (remote EC2)
┌───────────────────────────┐                                     ┌─────────────────────────┐
│ hermes-shellctl daemon     │  ◄── RemoteForward 127.0.0.1:8765 ──│ hermes-shellbridge      │
│  • POST /play  → speakers  │      (reverse: host reaches your Mac)│  say  → gateway TTS     │
│  • POST /record → mic WAV  │                                     │  listen → gateway STT   │
└───────────────────────────┘                                     └─────────────────────────┘
```

`say <text>`  → the bridge asks the gateway TTS endpoint
(`/api/audio/speak`) for audio, then POSTs it to your daemon's `/play`, so it
comes out of **your** speakers.

`listen [secs]` → the bridge asks your daemon's `/record` for a WAV captured
from **your** mic, sends it to the gateway STT endpoint
(`/api/audio/transcribe`), and prints the transcript for the next turn.

## Install (run on the HERMES host)

```sh
hermes install shellctl --ssh-host <the-host-alias-you-ssh-to>
```

This prints a token + the exact 4 steps. Summary:

1. **Save the client on your machine:**
   ```sh
   ssh <host> 'hermes install shellctl --print-client' > ~/.hermes-shellctl
   chmod +x ~/.hermes-shellctl
   ```
2. **Add ONE block to `~/.ssh/config` on your machine** (covers plain `ssh`
   and tmux-wrapping helpers like `sshp`; **no ControlMaster needed**):
   ```
   Host <host>
       RemoteForward 127.0.0.1:8765 127.0.0.1:8765
   ```
3. **Run the daemon on your machine** (leave it in a tab, or add to Login
   Items):
   ```sh
   HERMES_SHELLCTL_TOKEN=<token> python3 ~/.hermes-shellctl daemon --port 8765
   ```
4. **SSH in normally.** Verify from the host:
   ```sh
   <bridge> ping     # → {"ok": true, "caps": {"play": true, "record": true}}
   ```

## Audio commands (host side)

| Command | What it does |
|---|---|
| `say <text>` | Gateway TTS → **play on your speakers** |
| `listen [secs]` | **Record your mic** → STT → transcript for the next turn |
| `listen-start` / `listen-stop` | Open-ended (press-to-stop) capture → STT |
| `stop-play` | Barge-in: interrupt any audio currently playing |
| `ping` | Check the client daemon + its capabilities |

## Optional local helpers (better fidelity, not required)

- **Mic recording:** macOS `sox` (`brew install sox`) or `ffmpeg`; Linux
  `arecord` (alsa-utils) or `ffmpeg`. macOS also supports a native
  AVFoundation `micrec` helper placed at `~/.hermes/shellctl/micrec`.
- **Audio playback:** macOS `afplay` (built in); Linux
  `paplay`/`aplay`/`ffplay`/`mpv`.

On macOS, when the daemon runs **outside** the Aqua GUI login session (e.g.
started from an SSH shell), a small GUI-session `miccap` helper captures the
mic and plays audio *inside* the session so it actually reaches the hardware.
It also provides **barge-in**: a newer `/play` preempts the one still
playing, so a fresh spoken reply cuts off the previous one. `stop-play` uses
this by pushing a ~60ms silent WAV.

`hermes-shellctl daemon` reports which capabilities are available at startup
and via `/ping`.

## Security

- The listener binds **127.0.0.1 only** and is reached solely through your
  SSH reverse-forward — nothing on the network can reach it.
- Every request is gated by a **shared token** (`HERMES_SHELLCTL_TOKEN`),
  generated per-install and stored `0600`. `/ping` is the only unauthed
  endpoint (capability probe only, no audio).
- 64 MB per-transfer cap.

## Files

- Client (your machine): `~/.hermes-shellctl` (single file, stdlib only)
- Host orchestrator: `<HERMES_HOME>/shellctl/hermes-shellbridge`
- Token + config: `<HERMES_HOME>/shellctl/bridge-token`, `bridge.env` (`0600`)
- Canonical source (ships with hermes_cli): `hermes_cli/shellctl_assets/`

## Note on scope

This is the **audio** slice of a more general SSH media bridge. The same
client daemon + install scaffolding can also carry image/file transfer; that
half lives in a separate, additive branch. Both are thin slices of one
reverse-forward transport, so the daemon HTTP skeleton and `install_cmd`
scaffolding are shared plumbing by design.
