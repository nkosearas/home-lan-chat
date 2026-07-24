# Home LAN Chat

A tiny real-time chat/clipboard tool for computers on the same home WiFi network —
mainly for copy-pasting text (command output, code, etc.) between your Raspberry Pi and
your PC. No accounts, no external service, nothing exposed outside your home network.

## Run it (on the Raspberry Pi)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python server.py
```

It'll print something like:
```
* Running on http://192.168.x.x:5000
```

That `192.168.x.x` address is your Pi's LAN IP — open `http://<that address>:5000` in a
browser on any other device on the same WiFi (your PC, phone, etc.) to join the chat.

## How it works

- One shared chat "room" — anyone who opens the page sees the same messages.
- Messages appear instantly on all connected devices (via WebSockets).
- Each message has a "Copy" button for pulling text back out.
- Set your display name once at the top — it's remembered in your browser.
- Multi-line paste supported in the text box; press **Ctrl+Enter** or click **Send** to
  post (plain Enter just adds a new line, so pasted code blocks don't send early).

## Limitations

- **Message history is in-memory only** — restarting `server.py` clears it. Fine for a
  quick copy/paste tool; let me know if you want it saved to disk instead.
- **LAN only, intentionally** — there's no login and no encryption, so don't expose
  port 5000 to the internet (no port forwarding, no tunneling) unless you first add
  authentication.
- Uses Flask's built-in development server, which is fine for light home use but not
  meant for heavy/public traffic.

## Running it permanently (optional)

If you want this always running in the background on the Pi (not just while you have a
terminal open), the same systemd approach used for the PST bot works here too — let me
know and I'll set up a service file.
