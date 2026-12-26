# The Drift Between Rings — Game Design & Architecture Spec

- **Era & Setting**: Year 812 Post-Launch — Generation Habitat Ring *Ouroboros-9* approaching ocean moon **Thalassa-IV**
- **Genre**: Stylized 3D Open-Zone Narrative RPG + Social Life-Simulation & Lore-Driven Mystery Exploration (Android-First)
- **Target Playtime**: **75–100+ hours** across 6 Narrative Acts + Epilogue, 4 World Eras, 16 Animated 3D Zones, 24 Named NPCs, 38 Multi-Node Dialogues, 16 Hidden Lore-Triggered Silent Quests, 8 Dormant Plot Twists, 50 Storylets, 6 Transportation Modes, 48 Interactive Items, and 14 Workbench Crafting Recipes
- **Engine**: [Chronicle Engine](https://github.com/Filip01011010/chronicle-engine) `v0.1.0` (Zero-Dep Rust 5-Layer World-Graph Core + Godot 4.7.2-stable GL Compatibility)
- **Android Package**: `com.chronicleengine.driftrings`
- **Canonical Documentation**:
  - [`docs/LORE_BIBLE.md`](docs/LORE_BIBLE.md) — Complete 812-year history, 3 Rings + Inter-Ring Core, 5 Factions, Unreliable Myths vs. Physics Truths, Cast & Hidden Relations
  - [`docs/CONTENT_BLUEPRINT_70H.md`](docs/CONTENT_BLUEPRINT_70H.md) — 70+ Hour Content Budget, 6 Acts, Consequence Matrix, World Evolution & 6 Transportation Modes

## Core Pillars
- **Lore-First World Architecture**: 113 canonical lore nodes and 85 typed lore edges drive every quest, item, transit route, NPC schedule, and 3D architectural transformation.
- **Dual-Rhythm Mobile Play**: Rewarding both 5-minute daily check-ins (scheduled NPC chats, barge/salvage runs, rumor ripples, instant Rust JSON auto-save anywhere) and 30–60 minute deep dives (multi-zone exploration, multi-step lore puzzles, faction crises).
- **Zero-Marker Silent Lore Quests**: 16 hidden quests (including ordered multi-zone rituals like *The Sunken Mill Bell*) activate purely through physical actions grounded in lore clues—with distinct **Intentional** and **Accidental** narrations.
- **Living Consequences & World Evolution**: 22 multi-day causal world ripples, 52 NPC-to-NPC relations (8 hidden) with 3-hop decaying rumor cascades, state-of-the-world emergency quests, social-status-gated NPC arcs, procedural ring ambient audio, and animated 3D architectural transformations across all 16 zones.
- **Ethical Monetization**: Zero forced interstitials, zero pay-to-win, zero energy walls; strictly optional rewarded convenience ads capped at 2/day + **\$1.99–\$2.99 Remove Ads Forever** IAP + future full Region Expansion Chapters.

## World-Graph Configuration (`world/world.json` + `world/items_and_transport.json`)
- **Custom Multi-Axis Social Stats**: `solidarity`, `trust`, `tech_literacy`, `fear`, `loyalty`
- **Enabled Tier-3 Mechanics Modules**: `Mod_Bulkhead_Traversal`, `Mod_ZeroG_Tether`, `Mod_Ship_Systems`, `Mod_Hazard_Survival`
- **16 Interconnected Animated 3D Zones**:
  - **Ring I (Sun-Valley)**: `agrarian_valley_ring`, `terrace_aqueducts`, `shattered_conservatory`, `sunken_granary`
  - **Inter-Ring Infrastructure**: `bulkhead_junction_gamma`, `hydro_ballast_cisterns`, `founder_tram_station`, `command_spindle_bridge`
  - **Ring II (Fusion Spine)**: `fusion_spine_monastery`, `scriptorium_of_schematics`, `coolant_ossuary`, `cryo_reliquary`
  - **Ring III (Outer Hull)**: `outer_hull_catwalk`, `gantry_tether_bazaar`, `star_glass_observatory`, `thruster_bell_array`
- **6 Transportation Modes**: Bulkhead Footways, Gravity Drop-Shafts, Aqueduct Cargo Barges, Zero-G Magnetic Tethers, Founder Maintenance Tram 01 (lore-unlocked), EVA Attitude Skiff *Moth-04* (lore-unlocked).
- **24 Named NPCs across 5 Factions**: `valley_yeomen`, `spine_monks`, `hull_scavengers`, `lock_brokers`, `archive_remnant`.
- **16 Hidden Lore-Triggered Silent Quests**: Including *Blackout Calibration: Tram 01*, *The Forgotten Conservatory Bloom*, *Echoes of Vesper-0*, *The Third Sluice Canticle*, *The Unbound Reliquary*, *Proof of Parallax*, *Awakening Moth-04*, *The Truth of Year 340*, *Singing the Fourth Bell*, *The Lock-Broker's Ghost Manifest*, *Calling Down to Thalassa*, *The Founder's Keyhole*, *The Sunken Mill Bell* (2-step ordered!), *Lullaby of the Six Hundred*, *Songs of Old Earth*, and *The Ariadne Landing Corridor*.
- **8 Dormant Plot Twists**: *Landfall After Eight Centuries*, *The Mentor's Buried Confession*, *Barley for Contraband Filters*, *The Chief Engineer's Silver Hexagon*, *The Inquisitor's Plasma Cutter*, *We Are Not the First on Thalassa*, *Blood Beneath the Sunken Granary*, and *Elena's Star-Chart on a Living Shore*.
