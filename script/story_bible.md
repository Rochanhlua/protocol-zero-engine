# PROTOCOL ZERO — MASTER STORY BIBLE

## 1. Metadata
- **Title:** PROTOCOL ZERO
- **Genre:** Hard Sci-Fi / Cyber-Physical Thriller
- **Runtime:** ~90 Minutes (80 Scenes @ 24 FPS)
- **Visual Style:** Semi-Realistic 3D / Cyberpunk Noir (Blender Eevee Next)
- **Tech Rule:** All terminal commands, network packets, and Rust/C exploits shown on screen must be 100% real-world executable logic (using RFC 5737 dummy IPs).

## 2. Main Characters (4 Core Rigs)
1. **KAEL (Protagonist):**
   - **Role:** Low-level systems & Rust kernel engineer.
   - **Traits:** Calm, analytical, reluctant hero who only did bug bounties until uncovering Aegis's backdoor.
   - **Asset ID:** `char_kael` | **Voice ID:** `am_adam` (Deep, steady male)
2. **NYX (Co-Protagonist):**
   - **Role:** Hardware hacker & physical red-team infiltrator (RFID cloning, lockpicking, air-gap implants).
   - **Traits:** Sharp, fast-thinking, resourceful, street-smart.
   - **Asset ID:** `char_nyx` | **Voice ID:** `af_bella` (Confident, sharp female)
3. **VEX (Mentor / Whistleblower):**
   - **Role:** Former Aegis cryptographer turned fugitive informant.
   - **Traits:** Paranoid, urgent; passes the encrypted hardware key (`YubiKey` prototype) to Kael before being assassinated in Act 1.
   - **Asset ID:** `char_vex` | **Voice ID:** `am_michael` (Older, raspy male)
4. **DIRECTOR VANCE (Antagonist):**
   - **Role:** Head of Aegis Corp, a tech conglomerate replacing global TLS/HTTPS standards.
   - **Traits:** Cold, calculated, authoritarian; engineered a firmware-level zero-day backdoor for global mass surveillance.
   - **Asset ID:** `char_vance` | **Voice ID:** `bm_george` (Authoritative British male)

## 3. Three-Act Plot Outline (80 Scenes)

### Cold Open (Scenes 1–3 | Minute 0:00–03:00)
- **Location:** Rain-slicked Aegis Tower exterior & getaway van.
- **Plot:** High-stakes flash-forward. Alarms blare as Kael and an injured Nyx escape Aegis mercenaries under heavy drone pursuit with a stolen cryptographic hardware module. Cut to black: *"48 HOURS EARLIER."*

### Act 1: The Anomaly (Scenes 4–22 | Minute 03:00–25:00)
- **Locations:** Kael's basement rig, Night Metro Station, Safe House.
- **Plot:** Kael audits an open-source Aegis network library and spots a 42ms covert timing channel via `tcpdump` and a custom Rust sniffer. Vex meets Kael at the Night Metro, hands over an encrypted hardware key, and is killed by Aegis operatives minutes later. Kael decodes the key using `gdb`/`objdump`, uncovering Aegis's global firmware backdoor, and recruits Nyx.

### Act 2: The Infiltration & Betrayal (Scenes 23–60 | Minute 25:00–70:00)
- **Locations:** Aegis Corporate Tower, Air-Gapped Server Vault, Underground Tunnel, Moving Van.
- **Plot:** Because the master signing key is air-gapped, Nyx infiltrates Aegis Tower disguised as a maintenance tech and plants a hardware beacon. Kael bridges the air-gap using acoustic fan-noise/screen-brightness exfiltration. Mid-extraction, an anonymous broker betrays them, triggering a facility lockdown. They fight past tactical guards, Nyx takes a graze wound, and they escape in their van while decrypting the payload under drone pursuit (tying back to the Cold Open).

### Act 3: The Submarine Cable Station (Scenes 61–80 | Minute 70:00–90:00)
- **Locations:** Coastal Submarine Fiber-Optic Landing Station & Server Core.
- **Plot:** Vance initiates the global firmware push. Kael and Nyx breach the coastal undersea cable landing station—the physical chokepoint of global internet traffic. Kael executes a Rust kernel exploit to hijack the root signing server. Confronted by Vance, Kael chooses to permanently burn/revoke the master root key rather than seize control for himself, broadcasting Aegis's hidden backdoor proof to the world. Aegis collapses; Kael and Nyx vanish off-grid.
