# Disease Surveillance: The Outbreak Adventure — Multiplayer Deluxe

This package contains the upgraded **playable HTML5 game** and its small, self-hosted online multiplayer server. The original disease stories, Mayor and City Hall, NPCs, hospital beds, patient investigation notebook, case definitions, automatic question timer, and touch controls are retained.

## Three playable modes

| Mode | Devices | Server needed? | What it does |
|---|---|---|---|
| Solo Adventure | One | No | Explore and investigate a disease story on your own. |
| Local Group Challenge | One shared screen | No | 2–12 editable groups; facilitator selects the active group and awards points for correct oral answers. |
| Online Multiplayer | Individual phones and computers | **Yes** | Up to 20 simultaneous players in a six-character room, visible avatars, team radio chat, synchronized evidence, automatic decision timers, and live scores. |

Online rooms offer two options:

- **Cooperative investigation:** all players share one 20-patient case file and one team score. Players can explore different places simultaneously; patient evidence and completed reports sync between devices.
- **Team competition:** 2–8 teams, each with its own independent 20-patient case progress and score. The host can reassign players. Team scores update for everyone; teams cannot see other teams' case evidence.

The complete game has **21 individual disease stories with 20 patient records per story (420 total)**.

## A. Easiest way to play on one computer (no server)

Open `index.html` in a modern browser. Choose **Solo Adventure** through the story browser, or use **Local Group Challenge** on the home page. This mode works without internet when the browser permits local HTML files.

The standalone copy `Disease-Surveillance-Multiplayer-Deluxe.html` is the same game file and can also be used for offline/local play.

## B. Play together on the SAME Wi-Fi network

1. Install **Python 3.10 or newer** on the host laptop or desktop, if it is not already installed.
2. Extract this entire ZIP into a folder. Open a terminal or command prompt inside that folder.
3. Install the server package:

   ```bash
   python -m pip install -r requirements.txt
   ```

   On Windows, `py -m pip install -r requirements.txt` may work if `python` does not. You can also double-click `start-windows.bat` after installing Python.

4. Start the game server:

   ```bash
   python server.py
   ```

5. On the host computer, open `http://localhost:8765/` to test it.
6. To join from phones, find the **host computer's local Wi-Fi IPv4 address** (Windows: run `ipconfig` in Command Prompt; look for IPv4 Address). If it is `192.168.1.20`, for example, every phone on the same Wi-Fi should open **`http://192.168.1.20:8765/`** in Chrome or Safari.
7. On one device, select **Online multiplayer → Create Room**. Choose a disease and cooperative or team mode. A six-character room code will appear.
8. Other players open the **same website address**, choose **Join Room**, enter the code and their own display names. Everyone receives their own walking avatar.

Keep the server terminal open throughout the session. If Windows Firewall asks, allow Python to accept connections on the trusted private network. Some school or hospital Wi-Fi networks block device-to-device connections; use an approved network or a properly hosted Internet server instead.

**Important:** If you use `localhost` to create an invitation link, it will not work on other phones. Open the game using the host computer's LAN IP address first, and then copy the invitation link.

## C. Play together from different networks or over the Internet

This needs a publicly reachable **Python web hosting service that supports WebSockets**. Static-file hosting *alone* cannot run multiplayer rooms.

1. Upload this folder (including `server.py`, `answer_keys.json`, `requirements.txt`, and `index.html`) to your server or a Git repository.
2. Deploy the service to a WebSocket-capable Python host. The included `render.yaml` is an example deployment configuration for Render.
3. The hosting service should install `requirements.txt` and run `python server.py`; it must expose the host-provided `PORT` environment variable. This server already supports that.
4. Open the resulting **HTTPS** game URL on each participant's phone. The game automatically selects a matching secure `wss://` connection.
5. Have one participant create a room and share the HTTPS invitation link or six-character code.

If your online host uses a different WebSocket address, expand **Connection / server settings** on the Join/Create page and enter its full `wss://.../ws` URL.

No public deployment is included in the ZIP; you or your organization's administrator need to run or deploy the server. A hosted link is needed for people on separate networks.

## Controls

- **Desktop**: WASD / arrow keys to walk; **E** to interact; **Esc** for back/menu; **M** map; **I** notebook; **C** patient board; **G** mission guide; **T** multiplayer room/chat.
- **Phones and tablets**: on-screen D-pad, **A – Interact**, **B – Back**, Map, Notebook, Choose person/place, and **Players / Chat**.
- The classification timer starts automatically when the classification question opens; reading interviews, notebook content, and exploring is untimed.

## Online scoring

- +20 once for a useful witness clue
- +20 once for an environmental clue
- +100 for a correctly filed case classification
- Reports and scores are synchronized by team.
- Host can export the live scoreboard to CSV from **Players / Chat**.

## Important safeguards and limitations

- This is a **training simulation**, not a system for clinical diagnosis or actual patient records. Use fictional cases only.
- Online rooms are held **in memory**: restarting the server removes live rooms and unsaved server-side progress. Do not stop the server during training. Local solo/group browser saves are separate and remain available on that device.
- The online room code acts as a simple invitation; this version does **not** have account authentication, private medical-data security, or production-grade moderation. Do not enter identifiable patient information or use this as a hospital information system.
- The server supports up to **20 connected players per room**. It is intended for classroom training, not a massive public MMO.
- Team evidence is shared within the assigned team; an individual's position and room-chat messages are visible to other participants.
- The facilitator should confirm case definitions against current official guidance before using the simulation for formal clinical training.
- The standalone HTML file cannot create a multi-device session by itself. The supplied server must be running and reachable.

## Files

- `index.html` — complete mobile-friendly playable game
- `server.py` — live WebSocket and game website server (Python / aiohttp)
- `answer_keys.json` — internal server-side classification checks
- `requirements.txt` — Python dependency
- `render.yaml` — sample cloud deployment config
- `start-windows.bat` — Windows launcher
- `README.md` — this guide

## Troubleshooting

- **Blank page on phone?** Open the hosted URL in Chrome or Safari rather than using a phone file-preview app.
- **Cannot join room?** Verify every device uses the correct website and server, and check the six-character code.
- **Server error?** Make sure `python -m pip install -r requirements.txt` completed successfully.
- **Phones cannot open your laptop URL?** Ensure they use the same Wi-Fi, use the laptop's LAN IPv4 address (not `localhost`), and check the firewall.
- **Need remote participants?** Use a secure WebSocket-capable Internet host; localhost or LAN IP addresses are not reachable from other networks.
- **Temporary network interruption?** The browser automatically tries to reconnect to the same room. If the server was restarted or the room expired, create/join a new room.
- **Need score records?** Open Players / Chat and choose **Export scoreboard (CSV)**.
