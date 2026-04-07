# GoHomeView — Fusion 360 Add-In

**Instantly reset the active 3D viewport to your saved Home View with a keyboard shortcut.**

---

## What it does

GoHomeView adds a single command called **"Go Home"** to Fusion 360.  
When triggered, it immediately snaps the viewport back to the Home View you have saved — exactly the same as clicking the 🏠 house icon next to the ViewCube — but fully assignable to any keyboard shortcut you like (e.g. `Cmd+H`, `Ctrl+Shift+Space`, etc.).

---

## Installation

1. Download and unzip `GoHomeView.zip`.
2. Place the **GoHomeView** folder in your Fusion 360 add-ins directory:
   - **macOS:** `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/AddIns/`
   - **Windows:** `%APPDATA%\Autodesk\Autodesk Fusion 360\API\AddIns\`
3. In Fusion 360, open **Utilities → Scripts and Add-Ins** (`Shift+S`).
4. Under the **Add-Ins** tab, locate **GoHomeView** and click **Run**.
5. Check **"Run on Startup"** so the add-in loads automatically every time.

---

## Assigning a Keyboard Shortcut

1. Go to **Fusion 360 menu → Preferences → Shortcuts** (or search "Shortcuts" in the search bar).
2. Search for **"Go Home"**.
3. Click the entry and press your desired key combination.
4. Click **OK** — done!

---

## Usage

Press your assigned shortcut (or click the **Go Home** button in the **Scripts and Add-Ins** panel) while a design is open. The viewport resets to your saved Home View instantly.

> **Tip:** To save a new Home View, orient your viewport as desired, right-click the ViewCube, and choose **Set Current View as Home**.

---

## Compatibility

| Platform | Supported |
|----------|-----------|
| macOS    | ✅        |
| Windows  | ✅        |

Requires Fusion 360 with API access enabled.

---

## License

MIT — see [LICENSE](LICENSE).

---

## Author

**SaiRev**  
Issues and feedback welcome via the [Autodesk App Store](https://apps.autodesk.com) listing.
