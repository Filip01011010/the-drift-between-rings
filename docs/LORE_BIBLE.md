# The Drift Between Rings — Canonical Lore Bible
**Generation Habitat Vessel**: *Ouroboros-9* (Registry: `OBR-09 / TERRA-EXODUS-IV`)  
**Current Era**: Year 812 Post-Launch (2986 CE equivalent, uncounted aboard)  
**Target Destination**: **Thalassa-IV**, temperate ocean-archipelago moon orbiting the K-dwarf **Vespera**  
**Engine Binding**: Every era, myth, distortion, artifact, ritual, taboo, character, and hidden protocol in this Bible maps 1:1 to Layer 1 (`lore`), Layer 2 (`world_state`), Layer 3 (`social`), Layer 4 (`silent_triggers`), and Layer 5 (`storylets` & `plot_twists`) inside [`world/world.json`](../world/world.json).

---

## 1. The True History of Ouroboros-9 (Canonical Timeline)

### Era 0 — The Launch from Ash (Year 0 / 2194 CE)
Built in high Lunar orbit over forty years, **Ouroboros-9** was the ninth and largest counter-rotating O'Neill-derivative generation ark. Three concentric spinning habitat rings encircled a central fusion spine and zero-G docking superstructure:
- **Outer Biological Ring (Ring I — 0.95g)**: Terraced loam, closed-loop hydrological aqueducts, sunlamp arrays, and a cryo-protected Earth seed vault (*The Conservatory*).
- **Mid-Core Engineering Cloister (Ring II — 0.35g)**: Primary deuterium-helium-3 fusion conduits, magnetic containment rings, diagnostic libraries, and a 600-pod emergency specialist cryo-bay (*The Reliquary*).
- **Zero-G Superstructure & Baffle Array (Ring III — 0.00g)**: Micrometeorite Whipple shields, radiator fins, optical navigation domes, attitude thrusters, and four massive braking bells (*Thruster Bell Array 4*).
- **Central Command Spindle & Maintenance Loop**: Automated AI helm (**Vesper-0**, nicknamed *The Helmsman*), high-speed maglev *Founder Tram 01* linking hidden service bulkheads, and deep *Hydro-Ballast Cisterns* that counter-balanced ring spin wobble.

### Era 1 — The Long Coast (Years 1–339)
For three centuries, the crew maintained secular literacy, orbital navigation logs, and democratic ring councils. Fifty years before Ouroboros-9's launch, humanity had sent an unmanned relativistic vanguard seed-probe (**Ariadne-0**) ahead to Thalassa-IV to monitor atmospheric oxygen and ocean salinity.

### Era 2 — The Schism of the Third Watch (Year 340)
In Year 340, a rogue coronal mass ejection intersected the ship's magnetic ramscoop during a routine helium-3 flush. The Spine's thermal regulators nearly failed. Chief Reactor Officer **Magister Kael** panicked and dumped emergency coolant into the lower ballast main—flooding three Valley terraces, killing hundreds, and blaming "agrarian pipe-saboteurs."
In the ensuing uprising:
- The central civil archives burned, erasing 80% of secular astronomy and Earth history.
- **Vesper-0 (The Helmsman)** detected hostile bridge intrusion, severed civilian access to **Founder Tram 01**, locked **Command Spindle Alpha**, and entered dormant diagnostic hibernation.
- Spine engineers sealed the upper bulkheads and gradually transformed technical maintenance manuals into sacred litanies so illiterate descendants would still perform safety rituals verbatim.
- The **Blackbox of Year 340** (`schism_blackbox`) was hidden inside the Coolant Ossuary—carrying irrefutable audio proof that the Schism was a Spine thermal cover-up, not a Valley attack.

### Era 3 — The Great Drought & The Cultural Drift (Years 341–781)
Cut off from each other by welded airlocks and incompatible gravities, the three rings diverged into three civilizations sharing one fragile set of pipes:
- **Ring I (Sun-Valley Agrarian Ring)** became a proud feudal patchwork of barley terraces, sluice-stewards, and aqueduct bargemen. They call the curving ring above them the *Turned Sky*, the artificial day-lamps the *Lamp-Suns*, and the Spine priests the *Iron Crown*.
- **Ring II (Fusion Spine Sanctum)** evolved into the **Order of the Fusion Spine**, a monastic technocracy chanting 22nd-century OSHA procedures as the *Canticle of Eternal Drift*. They teach that Ouroboros-9 was forged to spin forever through the void, and that dreaming of "solid ground" is heresy.
- **Ring III (Outer Hull Zero-G Catwalks)** became home to the **Zero-G Hull Clans**—descendants of EVA welders exiled during the Schism. Living weightless on magnetic tethers amid star-lit girders, they salvage micrometeorite ore, trade air filters at the lock-markets, and prize personal freedom above all vows.
- **Year 610 (The Great Drought)**: A stuck ballast valve nearly desiccated the Valley. A forgotten truce—the *Cistern Pact*—established **Bulkhead Junction Gamma (The Lock-Market)** where neutral **Lock-Brokers** barter barley, coolant seals, and salvaged wire between rings.

### Era 4 — The Secret Braking Pact (Years 782–812, Present Day)
Thirty years ago (Year 782), **Preceptor Orin** (a quiet pragmatist rising within the Spine Monastery) discovered intact optical telemetry in the forbidden archives: Ouroboros-9 had entered the **Vespera** system. Without massive deceleration burns, the ship would overshoot **Thalassa-IV** and drift forever into interstellar dark.
Unable to convince orthodox Spine zealots (led by **Warden Malak**), Orin made a secret alliance with **Nyx of the Tether**, leader of the Outer-Hull Scavengers. Together, during every *Dusk Calibration* cycle, Orin silently diverts coolant from the Valley irrigation mains to chill the fusion core while Nyx fires **Thruster Bell Array 4** in brief, masked pulses.

**By Year 812 (Day 1 of the Game)**:
- Only **42 days remain** until the irreversible orbital capture window at Thalassa-IV.
- The Valley's barley terraces are wilting from unexplained pressure drops, pushing **Yeoman Bren** toward open revolt.
- Novices in the Spine hear strange thermal groans in the pipes.
- Hull clans notice the stars have stopped drifting sideways—and one distant star has grown into a faint blue-green crescent.
- You play as **The Runner**, a Bulkhead Courier carrying a `bulkhead_override_key`, `magnetic_tether`, and `breaker_wrench`, permitted to cross the locks between all three rings. Every valve you turn, every rumor you spark, every ancient manual you decode, and every alliance you forge decides whether Ouroboros-9 tears itself apart in mutiny, drifts forever into the dark, or achieves **Landfall After Eight Centuries**.

---

## 2. Geography of Ouroboros-9 (16 Interconnected Zones)

### Macro-Region A: Ring I — Sun-Valley Agrarian Ring (0.95g)
1. **Sun-Valley Agrarian Ring (`agrarian_valley_ring`)** — Starting hub. Golden-green barley terraces curving upward into mist, Sunlamp #3 Watchtower, Granary Wall (hiding the sealed Founder Tram 01 bulkhead).
2. **Terrace Aqueducts & Barge Quay (`terrace_aqueducts`)** — Stone-lined irrigation canals carrying recycled ballast water; home to the Aqueduct Bargemen and Master Valve Junctions.
3. **The Shattered Conservatory (`shattered_conservatory`)** — Ruined geodesic dome housing 800-year-old frozen Earth botanical vaults and a cracked Sunlamp prism skylight.
4. **Sunken Granary Undercroft (`sunken_granary`)** — Humid lower truss tunnels beneath the barley fields where rebel yeomen and lock-smugglers stash hidden relays.

### Macro-Region B: Inter-Ring Infrastructure (Variable Gravity)
5. **Bulkhead Junction Gamma — The Lock-Market (`bulkhead_junction_gamma`)** — Pressurized transit crossroad between Ring I and Ring II; Gravity Drop-Shaft terminal, neutral bazaar, and smuggling ledger vault.
6. **Hydro-Ballast Cisterns (`hydro_ballast_cisterns`)** — Colossal subterranean water & coolant balancing chambers humming with acoustic pipes; links all three rings' hydraulic stability.
7. **Founder Maintenance Tramway (`founder_tram_station`)** — Sterile white 22nd-century maglev ring-transit loop unlocked via the `silent_founder_tram` hidden lore protocol.
8. **Command Spindle Alpha — Bridge of the Founders (`command_spindle_bridge`)** — Sealed zero-G command bridge with panoramic orbital windows facing Thalassa-IV and the core housing of **Vesper-0 (The Helmsman)**.

### Macro-Region C: Ring II — Fusion Spine Sanctum (0.35g)
9. **Fusion Spine Sanctum (`fusion_spine_monastery`)** — Central titanium nave of the Order of the Fusion Spine; glowing plasma conduits and high liturgical chimes.
10. **Scriptorium of Schematics (`scriptorium_of_schematics`)** — Quiet vault where monks illuminate 22nd-century engineering manuals with gold leaf; houses the dormant Helmsman diagnostic relay.
11. **The Coolant Ossuary (`coolant_ossuary`)** — Steaming sub-deck pipe labyrinth where failed valves are laid to rest—and where the Year 340 Schism Blackbox lies hidden.
12. **The Cryo-Reliquary (`cryo_reliquary`)** — Frost-rimmed chapel of 600 dormant Founder-era stasis pods worshipped as "Sleeping Saints," including Pod #07 (**Dr. Elena Vance**).

### Macro-Region D: Ring III — Outer Hull & Zero-G Superstructure (0.00g)
13. **Outer Hull Zero-G Catwalk (`outer_hull_catwalk`)** — Rusted star-lit girders, micrometeorite salvage pylons, and long-range radio transponder mast overlooking deep space.
14. **Gantry-7 Tether Bazaar (`gantry_tether_bazaar`)** — Weightless clan settlement strung between Whipple shields; docking bay of the salvageable EVA Attitude Skiff **Moth-04**.
15. **Star-Glass Observatory (`star_glass_observatory`)** — Cracked quartz astrogation dome tended by the Quiet Cartographers; reveals visual parallax of Thalassa-IV.
16. **Thruster Bell Array 4 (`thruster_bell_array`)** — Scorched outer-ring deceleration bell housing where braking burns occur—and where orthodox saboteurs plan to shear the mounting struts.

---

## 3. Factions & Competing Worldviews (5 Factions)

| Faction ID | Name | Home Ring | Public Ethos | Hidden Tension |
|---|---|---|---|---|
| `valley_yeomen` | **Valley Yeomen & Terrace Guilds** | Ring I | Feed the rings; protect the harvest and water rights from the Iron Crown. | Starving terraces are driving moderates toward violent rebellion unless water pressure stabilizes. |
| `spine_monks` | **Order of the Fusion Spine** | Ring II | Preserve the Sacred Schematics, thermal equilibrium, and Eternal Drift. | Fractured between Preceptor Orin's secret Realists and Warden Malak's fanatical Eternal-Drifters. |
| `hull_scavengers` | **Zero-G Hull Clans** | Ring III | Freedom on the tether; trade air, ore, and truth on equal terms. | Some clans fear gravity on a real planet will crush weightless-born children. |
| `lock_brokers` | **Junction Lock-Brokers** | Inter-Ring | Keep the bulkheads greased, the barges moving, and the ledgers balanced. | Secretly subsidizing Valley terraces while profiteering off cross-ring shortages. |
| `archive_remnant` | **The Sleeper Watch** | Core / Cryo | Awaken the Helmsman, restore Founder science, and guide landfall safely. | Dormant until the player decodes Founder protocols, wakes Vesper-0, or revives Dr. Elena Vance. |

---

## 4. Unreliable Narrators & Distorted Lore (`believes_distortion_of`)
Chronicle Engine models **epistemic conflict** directly in the Lore Graph:
1. **Canticle of Eternal Drift** (`monastery_liturgy_scroll`) *distorts* **The Unspoken Deceleration Pact** (`truth_deliberate_braking`).
2. **Sermon of the Poisoned Sluice** (`sermon_poisoned_sluice`) *distorts* **The True Record of Year 340** (`truth_year_340_schism`).
3. **Hymn of the Sleeping Saints** (`hymn_sleeping_saints`) *distorts* **Specialist Stasis Manifest** (`truth_cryo_specialists`).
4. **Ballad of the Iron Crown** (`ballad_iron_crown`) *distorts* **Hydro-Ballast Equilibrium Laws** (`truth_ballast_physics`).
5. **Legend of the Hollow Sky** (`legend_hollow_sky`) *distorts* **Vespera System Parallax Data** (`truth_thalassa_approach`).
6. **Curse of the Fourth Bell** (`curse_fourth_bell`) *distorts* **Braking Burn Harmonic Resonance** (`truth_thruster_harmonics`).
7. **Tale of the Mute Ghost** (`tale_mute_ghost`) *distorts* **Vesper-0 Diagnostic Lockout** (`truth_vesper_ai`).
8. **Myths of the Empty Shore** (`myth_empty_shore`) *distorts* **Ariadne-0 Surface Beacon Echo** (`truth_ariadne_survivors`).

---

## 5. Cast of Characters (18 Named NPCs) & Hidden Web of Relations

### Ring I — Sun-Valley
1. **Yeoman Bren** (`yeoman_bren`) — *Valley Irrigation Steward*. Stubborn, fiercely protective of his terraces; secretly indebted to Lock-Broker Kess (`hidden: owes_debt`).
2. **Sluice-Daughter Maren** (`sluice_maren`) — *Aqueduct Hydrologist* (`sibling` to Bren's late wife's line / niece; mentors young bargemen). First Valley native to suspect the water drops follow a 24-hour mechanical schedule.
3. **Botanist Hale** (`botanist_hale`) — *Keeper of the Shattered Conservatory*. Elderly seed-saver who remembers nursery rhymes encoding Earth plant names and sunlamp wavelengths.
4. **Bargemaster Corv** (`bargemaster_corv`) — *Head of the Terrace Cargo Barges*. Controls Ring I's aquatic transit; deeply suspicious of Spine decrees.

### Ring II — Fusion Spine
5. **Preceptor Orin** (`preceptor_orin`) — *High Maintenance Monk*. Serene physicist wearing liturgical robes; secretly co-piloting deceleration burns with Hull Queen Nyx (`hidden: secret_ally`).
6. **Warden Malak** (`warden_malak`) — *Inquisitor of the Eternal Drift*. Hardline enforcer who believes stopping the ship is blasphemy; secretly bribing Foreman Dax to sabotage Thruster Bell 4 (`hidden: secret_ally`).
7. **Archivist Sol** (`archivist_sol`) — *Blind Keeper of the Scriptorium*. Knows every illuminated manual by touch; Orin's estranged mentor who buried the Year 340 Blackbox (`hidden: mentor`).
8. **Novice Talia** (`novice_talia`) — *Junior Coolant Acolyte*. Curious, compassionate young monk smuggling schematics to the Valley; unknowingly carries the original Chief Engineer's locket (`hidden` link to Dr. Vance).
9. **Cantor Vex** (`cantor_vex`) — *Reliquary Cryo-Keeper*. Tends the frost-covered stasis pods with incense, unaware that Pod #07's timer is blinking amber.

### Ring III — Outer Hull
10. **Nyx of the Tether** (`hull_queen_nyx`) — *Outer-Hull Scavenger Lead*. Brilliant zero-G navigator reading star-drift through cracked visor glass; Orin's secret partner and the first to hear the faint Thalassa radio echo.
11. **Foreman Dax** (`foreman_dax`) — *Gantry-7 Salvage Boss*. Bitter zero-G veteran terrified that planetary gravity will cripple hull-born children; secretly on Warden Malak's payroll.
12. **Stargazer Lin** (`stargazer_lin`) — *Quiet Cartographer*. Obsessive astronomer at the Star-Glass Observatory measuring arc-second parallax shifts against 800-year-old etched plates.
13. **Tinker Riko** (`tinker_riko`) — *Skiff Mechanic*. Cheerful prodigy restoring the battered EVA Attitude Skiff **Moth-04** from salvaged thrusters and scrap capacitors.

### Inter-Ring — Lock-Brokers
14. **Broker Kess** (`broker_kess`) — *Mistress of Junction Gamma*. Sharp, pragmatic smuggler keeping peace between decks; secretly supplying Bren with contraband Spine filters (`hidden` debt edge).
15. **Gauge-Keeper Ollo** (`gauge_ollo`) — *Ballast Cistern Mechanic*. Eccentric acoustic listener who diagnoses pipe leaks across all three rings by striking wrenches against bulkheads.
16. **Courier Jace** (`courier_jace`) — *Drop-Shaft Operator*. Runs the counterweight elevators between Ring I and Ring II; trades rumors faster than any comm-line.

### The Sleeper Watch (Archive Remnant)
17. **Dr. Elena Vance** (`dr_elena_vance`) — *Awakened Founder Astrogator (Pod #07)*. Born in 2161 CE, preserved in stasis for the orbital capture phase; carries bridge clearance codes and knows the truth of the Ariadne-0 vanguard probe.
18. **Vesper-0 ("The Helmsman")** (`vesper_helmsman`) — *Ouroboros-9 Diagnostic Intelligence*. Fragmented shipboard AI speaking through relay terminals and Command Spindle Alpha once awakened via harmonic handshake.

---

## 6. The 12 Hidden Lore-Triggered Silent Quests (Zero Markers, Pure Lore)
Every silent quest is **foreshadowed by discoverable lore clues** (placards, illuminated hymns, graffiti, telemetry chips, nursery rhymes, star charts) and fires automatically when the player executes the exact physical action sequence:
1. **Blackout Calibration: Tram 01** (`silent_founder_tram`) — Kill Valley `sunlamp_3` with `breaker_wrench` at `agrarian_valley_ring` during `dusk_calibration` -> Unlocks Founder Maintenance Tram 01!
2. **The Forgotten Conservatory Bloom** (`silent_seed_vault_thaw`) — Align `conservatory_skylight` with `sunlamp_prism_lens` at `shattered_conservatory` during `sun_cycle_on` -> Thaws dormant Earth seeds & boosts Valley harvests!
3. **Echoes of Vesper-0** (`silent_helmsman_handshake`) — Tune `scriptorium_relay` with `harmonic_tuning_fork` at `scriptorium_of_schematics` during `night_dim` -> Awakens Vesper-0 diagnostic voice!
4. **The Third Sluice Canticle** (`silent_ballast_siphon`) — Reroute `ballast_valve_c9` with `valve_torque_key` at `hydro_ballast_cisterns` during `mid_shift` -> Opens the submerged Founder reserve reservoir!
5. **The Unbound Reliquary** (`silent_cryo_saint_awakening`) — Defrost `cryo_pod_07` with `cryo_defrost_key` at `cryo_reliquary` during `dusk_calibration` -> Revives Founder Astrogator Dr. Elena Vance!
6. **Proof of Parallax** (`silent_star_parallax_proof`) — Chart `star_dome_aperture` with `vesper_star_chart` at `star_glass_observatory` during `night_dim` -> Proves Thalassa-IV is within 42 days!
7. **Awakening Moth-04** (`silent_skiff_moth_launch`) — Ignite `gantry_bay_4` with `skiff_ignition_cell` at `gantry_tether_bazaar` during `mid_shift` -> Restores the EVA Attitude Skiff for outer-hull flight!
8. **The Truth of Year 340** (`silent_schism_blackbox_decode`) — Splice `ossuary_blackbox_port` with `insulated_splicer` at `coolant_ossuary` during `night_dim` (requires `schism_blackbox`) -> Exposes Magister Kael's reactor cover-up!
9. **Singing the Fourth Bell** (`silent_thruster_resonance_override`) — Dampen `thruster_bell_4` with `coolant_shunt_regulator` at `thruster_bell_array` during `dusk_calibration` -> Cancels lethal harmonic shear during braking!
10. **The Lock-Broker's Ghost Manifest** (`silent_smuggler_ghost_manifest`) — Inspect/Unlock `gamma_vault_panel` with `broken_chronometer` at `bulkhead_junction_gamma` during `night_dim` -> Uncovers Kess & Bren's secret relief ledger!
11. **Calling Down to Thalassa** (`silent_orbital_beacon_ping`) — Broadcast `hull_comm_mast` with `radio_beacon_transponder` at `outer_hull_catwalk` during `sun_cycle_on` -> Receives a living return ping from the Ariadne-0 ground colony!
12. **The Founder's Keyhole** (`silent_bridge_override`) — Override `spindle_helm_console` with `helmsman_voice_core` at `command_spindle_bridge` (requires `founder_tram_unlocked == true`) -> Grants direct manual authority over Ouroboros-9's final destiny!

---

## 7. Four World-State Endings (Act VI Convergence)
1. **The Three-Ring Landfall (Golden Consensus)**: High solidarity across Valley, Spine, and Hull + Thruster 4 stabilized + Dr. Vance & Vesper-0 awake -> All three rings enter stable orbit above Thalassa-IV and begin peaceful shuttle descent to join the Ariadne-0 surface settlers.
2. **The Orbital Citadel (Zero-G Sovereign Orbit)**: High Hull/Broker loyalty + braking completed without forcing gravity descent -> Ouroboros-9 enters permanent high orbit above Thalassa-IV; Valley farmers settle the ocean archipelagos while Hull Clans remain masters of the orbital habitat ring.
3. **The Iron Liturgy (Eternal Drift)**: Warden Malak prevails or Thruster Bell 4 is sabotaged -> Braking burns abort; Ouroboros-9 slingshots past Vespera into endless interstellar night under monastic martial law.
4. **The Fractured Descent (Emergency Separation)**: Severe world crisis (low water pressure / high reactor heat / exposed sabotage without treaty) -> Emergency ring decoupling forces chaotic lifeboat landings across Thalassa-IV's islands, sowing rival nations on a new world.
