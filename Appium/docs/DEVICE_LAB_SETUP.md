# Device Lab Setup (Real Appium Runs on Physical Phones)

## Quick start: connect a phone in 3 steps (Windows PC)

You only need: a Windows 10/11 PC, an Android phone, a USB data cable, and admin access to the Cockpit.

**Step 1: Add the computer**
1. Open https://automation.electreefi.com and go to **Device Lab**.
2. Click **+ Add Node** and type a name, for example `QA-Desk-Amit`.

**Step 2: Run the setup file on that computer**
1. Click **Download setup file (Windows)**. You get `ElectreeFi-Node-Setup-<name>.bat`.
2. Copy it to the PC the phone will be plugged into, if that's a different PC, and **double-click it**.
   - If Windows says "Windows protected your PC", click **More info > Run anyway**.
3. Wait until the window says **Done**. The first time takes about 5 minutes; it installs Python, Node.js + Appium and adb if they are missing.
4. A second window, **ElectreeFi Device Node**, stays open. Keep it open while tests run.
5. In Device Lab the node now shows **Online**.

**Step 3: Plug in the phone**
1. On the phone, open **Settings > About phone** and tap **Build number** 7 times.
2. Open **Settings > Developer options** and turn on **USB debugging** and **Stay awake**.
3. Connect the USB cable and tap **Allow** on the phone ("Always allow from this computer").
4. Within 15 seconds the phone appears under **Connected Devices**.

Done. Pick the phone in **Execution Orchestrator** or in a **Cron** job.

**Next time:** just double-click **Start-ElectreeFi-Device-Node.bat** on that PC's Desktop.

**Optional, go wireless:** click **Switch to Wi-Fi** on the phone's row, then unplug the cable.

| Problem | Fix |
|---|---|
| Node stays **Offline** | The setup file was not run, or the "ElectreeFi Device Node" window was closed. Double-click the Desktop start file. |
| Lost the setup file / "token" error | Click **New token** on the node card and download the setup file again. |
| Phone not listed | Check that USB debugging is ON, use a data cable (not charge-only), and tap **Allow** on the phone. |
| "Pair & Connect" does nothing | The node must be **Online** first (Step 2). The pairing port and the connect port are **different** numbers. |

## Overnight runs checklist (phone must not sleep, lock or die)

| Risk | What to do | What the system does automatically |
|---|---|---|
| Battery runs out | Keep the phone **on a charger** all night | Device Lab shows battery and charging; the run log warns if the phone is not charging |
| Screen turns off | Nothing | **Night mode** before every run: screen stays on while charging (`stay_on_while_plugged_in`), 30-minute timeout on battery; a watchdog wakes the phone every 2 minutes during the run |
| Screen lock / PIN | Settings > Security > Screen lock = **None** on test phones | Night mode warns if a lock exists. Optional: `DEVICE_UNLOCK_PIN=1234` in `device_agent/.env` unlocks automatically |
| Android kills Appium (battery saver / Doze) | vivo/OPPO/Xiaomi: allow **High background power consumption** for Charge_IN, and enable **USB debugging (Security settings)** in Developer options | Appium helpers and the app are added to the Doze whitelist |
| Phone updates or reboots at night | Developer options > **Automatic system updates** = Off | The phone shows offline; its remaining tests are reported as Skipped with the reason |
| PC sleeps | Power Options > **When I close the lid = Do nothing** (plugged in), or use the Linux server as the node | The agent blocks Windows sleep while its window is open |
| Wi-Fi ADB drops | Prefer **USB** for long runs | Wi-Fi phones are re-connected automatically every 60 s |
| App crash / Appium session dies | Nothing | The session is re-created before the next test; 5-minute limit and 1 retry per test |

After a run, the phone's original screen-timeout and animation settings are restored.

The rest of this document is the detailed reference: Linux server nodes, iPhone, and troubleshooting.

This guide sets up a **Device Node**: a machine with Android or iOS phones attached that runs real Appium tests for the Unified Cockpit.

A node can be:
- the Linux server `192.168.1.20`, or
- any QA Windows PC.

## How it works

```
Cockpit (https://automation.electreefi.com)            Device Node (server or PC)
  Orchestrator / Cron  -> queues a device job  <-poll--  device_agent/agent.py
                                                         |- adb / go-ios (finds phones)
                                                         |- Appium server 127.0.0.1:4723
                                                         '- pytest on the phone
  report.html + email  <- results.json, junit.xml, screenshots --'
```

- The agent only makes **outbound HTTPS** calls to the Cockpit. No port needs to be opened on the PC.
- The tests run on the node. The Cockpit builds the `new_format` report and sends the cron email.
- A test that cannot run (device offline, not linked to code) is reported as **Skipped** with the reason. It is never reported as Passed.

---

## 1. Install the node software

| Component | Windows PC | Linux server |
|---|---|---|
| Node.js 20 LTS | nodejs.org installer | `curl -fsSL https://rpm.nodesource.com/setup_20.x \| sudo bash - && sudo dnf install -y nodejs` (or the apt equivalent) |
| Appium 2 | `npm i -g appium` | `sudo npm i -g appium` |
| Android driver | `appium driver install uiautomator2` | same |
| iOS driver (optional) | `appium driver install xcuitest` | same |
| adb | Android SDK platform-tools, added to PATH | `sudo dnf install android-tools` or unzip platform-tools into `~/platform-tools` |
| go-ios (iOS only) | `ios.exe` from github.com/danielpaulus/go-ios releases | `ios` linux binary |
| Python packages | `pip install -r Appium\requirements.txt` | `venv/bin/pip install -r Appium/requirements.txt` |
| Java 17 (UiAutomator2) | Temurin JDK 17, with `JAVA_HOME` set | `sudo dnf install java-17-openjdk` |

Set `ANDROID_HOME` (or `ANDROID_SDK_ROOT`) to the folder that contains `platform-tools`. Appium needs it.

### Linux only: USB permissions

```bash
sudo usermod -aG plugdev amit
echo 'SUBSYSTEM=="usb", MODE="0666", GROUP="plugdev"' | sudo tee /etc/udev/rules.d/51-android.rules
sudo udevadm control --reload-rules && sudo udevadm trigger
# log out and in again, then:
adb devices
```

---

## 2. Register the node in the Cockpit

1. Go to Cockpit, then **Device Lab**, then **+ Add Node**, and give it a name (for example `Linux-Server-192.168.1.20`).
2. Copy the **token**. It is shown only once; if you lose it, use **New token**.
3. On the node: `cp Appium/device_agent/.env.example Appium/device_agent/.env` and fill it in:

```ini
COCKPIT_URL=https://automation.electreefi.com   # on the server itself: http://127.0.0.1:5050
AGENT_TOKEN=<node_id>.<secret>
NODE_NAME=Linux-Server-192.168.1.20
APPIUM_SERVER_URL=http://127.0.0.1:4723
ADB_PATH=adb
GO_IOS_PATH=                                    # e.g. C:\tools\go-ios\ios.exe  (iOS only)
```

4. Start the node:
   - **Windows:** double-click `Appium\device_agent\run_agent.bat`. It opens Appium in a second window, then starts the agent.
   - **Linux (one-off):** `bash Appium/device_agent/run_agent.sh`
   - **Linux (permanent, survives reboots):** use the systemd user units below.

```ini
# ~/.config/systemd/user/appium.service
[Unit]
Description=Appium server
[Service]
ExecStart=/usr/bin/appium --address 127.0.0.1 --port 4723 --relaxed-security
Environment=ANDROID_HOME=/home/amit/Android
Restart=always
[Install]
WantedBy=default.target

# ~/.config/systemd/user/device-agent.service
[Unit]
Description=ElectreeFi Device Agent
After=appium.service
[Service]
WorkingDirectory=/home/amit/automation-framework/Robo_and_Appium/Appium
ExecStart=/home/amit/automation-framework/Robo_and_Appium/venv/bin/python3 device_agent/agent.py
Restart=always
[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now appium device-agent
loginctl enable-linger amit        # keep the services running when nobody is logged in
journalctl --user -u device-agent -f
```

Within about 15 seconds the node shows **Online** in Device Lab.

---

## 3. Connect phones

### Android over USB
1. Open **Settings > About phone** and tap **Build number** 7 times.
2. Open **Developer options** and turn on **USB debugging** and **Stay awake**.
3. Plug the phone into the node and accept **Allow USB debugging** (tick "Always allow").
4. The phone appears in Device Lab as `USB / online`.

### Android over Wi-Fi
- **From USB (any Android):** with the phone on USB, click **Switch to Wi-Fi** on its row. The agent runs `adb tcpip 5555` and then `adb connect <phone-ip>:5555`. Then unplug the cable.
- **No cable (Android 11+):** the phone and the node must be on the same Wi-Fi.
  1. On the phone, open **Developer options > Wireless debugging**, turn it on, and tap **Pair device with pairing code**.
  2. In Device Lab, use **Connect Android over Wi-Fi** and enter the IP, pairing port, the 6-digit code, and the connect port from the main Wireless debugging screen.
- Wi-Fi ADB drops when the phone sleeps, reboots or changes network. For overnight runs keep the phone charging, with **Stay awake** on and a fixed DHCP IP.

### iPhone (no Mac needed)
1. Set `GO_IOS_PATH` in the agent `.env`.
2. Plug in the iPhone, unlock it, and tap **Trust This Computer**.
3. Turn on **Settings > Privacy & Security > Developer Mode** (iOS 16+) and restart the phone.
4. Install the **signed WebDriverAgent** IPA, then run `ios install --path=WebDriverAgentRunner.ipa`. See `iOS_WebDriverAgent_Signing_Guide.pdf`.
   - With a free Apple ID, WDA must be **re-signed every 7 days**. With the paid developer program, yearly.
5. Click **Prepare iOS (WDA)** on the iPhone row. The agent starts `ios tunnel`, `ios runwda` and `ios forward 8100`.
6. The iOS suite is `Appium/tests/ios/test_ios_sanity.py`: 18 read-only checks.

---

## 4. Run tests

1. **Test Cases > Sync Appium Tests from Code** (needed once, and again after adding tests).
   - It collects `Appium/tests/android/staging` and `Appium/tests/ios`, links each case to its pytest node id, and deactivates old unlinked cases.
2. **Manual run:** open **Execution Orchestrator**, pick Charge_IN and the `Mobile - …` / `iOS - …` modules, then choose the device in **Physical Devices**. Logs stream live.
3. **Nightly run:** open **Cron Setup > Create**. Pick the modules and the **Physical Device**, then set **Email report at**.
   - Example: run at `01:00`, email at `09:00`.
   - The email uses the client template and attaches the `new_format` `report.html`.
   - If the run is still going at email time, the dispatcher waits up to 60 minutes and then sends a "still in progress" notice.

Per-test safeguards:
- `pytest-timeout`: 300 s per test.
- 1 automatic rerun.
- The Appium session is re-created automatically if it dies, so one crash does not fail the rest of the night.
- Screenshots are taken on **pass and fail**.

Tunables, as env vars on the Cockpit server:

| Variable | Default |
|---|---|
| `APPIUM_JOB_TIMEOUT_SEC` | 28800 (8 hours) |
| `APPIUM_PER_TEST_TIMEOUT_SEC` | 300 |
| `APPIUM_RERUNS` | 1 |

---

## 5. Troubleshooting

| Symptom | Check |
|---|---|
| Node shows Offline | Is the agent running? Look at its console or `journalctl --user -u device-agent`. A 401 in the log means the token is wrong: use **New token**. |
| Appium: `down` | Start Appium (`appium --address 127.0.0.1 --port 4723`) and check `curl http://127.0.0.1:4723/status`. |
| Phone missing | Run `adb devices` on the node. `unauthorized` means you need to accept the USB prompt on the phone. |
| Every test Skipped: "not linked to runnable pytest code" | Run **Sync Appium Tests from Code**. |
| Every test Skipped: "device offline" | The phone dropped off (Wi-Fi sleep, cable). Reconnect it and make sure Stay awake is on. |
| iOS prepare fails | Check that WDA is installed and signed, Developer Mode is on, the computer is trusted, and the iOS logs in `Appium/reports/ios_logs/*.log`. |
| Agent job stuck "queued" | The node is offline, or another job is running on the same device. Jobs that are not picked up within 15 minutes time out. |
