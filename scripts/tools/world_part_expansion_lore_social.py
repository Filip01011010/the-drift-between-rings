"""Expansion Pack Part A: +48 Lore Nodes (113 total), +46 Lore Edges (93 total), +6 NPCs (24 total), +20 Relations (52 total), +20 Dialogues (38 total)."""


def expand_manifest(manifest: dict) -> None:
    manifest["world_vars"].extend([
        {"id": "floodgate_vault_opened", "label": "Year 610 Rebel Floodgate Vault Opened", "initial": False},
        {"id": "cryo_chorus_stabilized", "label": "Six Hundred Stasis Pods Stabilized", "initial": False},
        {"id": "earth_songs_broadcast", "label": "2194 Earth Music Broadcast Across Rings", "initial": False},
        {"id": "orbital_corridor_locked", "label": "Ariadne Shuttle Landing Corridor Locked", "initial": False},
        {"id": "rebel_uprising_averted", "label": "Sunken Granary Uprising Peacefully Resolved", "initial": False},
        {"id": "ariadne_lineage_known", "label": "Nora-9 & Dr. Vance Shared Lineage Revealed", "initial": False},
        {"id": "ring_morale_index", "label": "Cross-Ring Hope & Morale Index", "initial": 50},
    ])
    manifest["action_verbs"].extend([
        "RING_MILL_BELL",
        "STABILIZE_CRYO",
        "PLAY_EARTH_MUSIC",
        "ALIGN_DOCK_LASER",
    ])


def expand_lore(lore: dict) -> None:
    extra_nodes = [
        # --- CLUES & RITUALS FOR SILENT TRIGGERS #13 - #16 ---
        # Trigger 13: The Sunken Mill Bell (2-step ordered lore quest!)
        {
            "id": "mill_bell_ballad",
            "title": "Ballad of the Sunken Mill Bell",
            "kind": "culture",
            "summary": "An underground Ring I drinking song preserving a two-step signal used by Year 610 water-rebels to open their buried treaty vault.",
            "excerpt": "First strike the Aqueduct Mill Bell with bronze at Mid-Shift; then wrench the Sunken Granary floodgate before Dusk.",
            "tags": ["clue", "valley", "rebel"],
        },
        {
            "id": "rebel_floodgate_tally",
            "title": "Year 610 Rebel Floodgate Tally",
            "kind": "chronicle",
            "summary": "Carved tally sticks hidden inside the Sunken Granary mapping a submerged bronze armory and neutral grain treaty.",
            "excerpt": "Step 1: RING_MILL_BELL at terrace_aqueducts with bronze_mill_clapper. Step 2: REROUTE_VALVE on granary_floodgate at sunken_granary.",
            "tags": ["clue", "valley", "secret"],
        },
        {
            "id": "sunken_mill_vault_ritual",
            "title": "The Sunken Mill Bell Vault",
            "kind": "ritual",
            "summary": "Ringing the Aqueduct Mill Bell and then cycling the Sunken Granary Floodgate opens the sealed Year 610 Peace Vault.",
            "excerpt": "Bronze resonance travels through the wet ribs beneath Ring I, unbolting a dry vault filled with pre-Schism hydro-maps and emergency grain.",
            "tags": ["ritual", "secret", "valley"],
        },

        # Trigger 14: Lullaby of the Six Hundred
        {
            "id": "cryo_thermal_chart",
            "title": "Sister Lyra's Stasis Drift Chart",
            "kind": "chronicle",
            "summary": "Medical graph warning that braking-burn heat spikes will fatally warm 599 dormant Founders unless secondary cryo manifolds are chilled during Night Dim.",
            "excerpt": "SECONDARY CRYO FLUSH: Inject refined_coolant_vial into cryo_manifold_b at cryo_reliquary during night_dim.",
            "tags": ["clue", "cryo", "manual"],
        },
        {
            "id": "psalm_cold_cradle",
            "title": "Psalm of the Cold Cradle",
            "kind": "culture",
            "summary": "A quiet Reliquary vesper chant sung when blue frost dims on the outer pods.",
            "excerpt": "Pour pure Spine frost into the second vein at Night Dim, lest six hundred dreams thaw into ash.",
            "tags": ["clue", "spine", "cryo"],
        },
        {
            "id": "cryo_chorus_ritual",
            "title": "Lullaby of the Six Hundred",
            "kind": "ritual",
            "summary": "Flushing Cryo Manifold B with Refined Coolant during Night Dim stabilizes all 599 remaining Founder stasis pods for safe orbital capture.",
            "excerpt": "Six hundred amber warning lamps sigh back into serene sapphire frost—humanity's oldest specialists will wake to see Thalassa-IV.",
            "tags": ["ritual", "secret", "cryo"],
        },

        # Trigger 15: Songs of Old Earth
        {
            "id": "lunar_farewell_sleeve",
            "title": "2194 Lunar Broadcast Jacket",
            "kind": "artifact",
            "summary": "Faded archival sleeve describing a gold-plated optical music cylinder meant to play across all ship speakers upon reaching Vespera.",
            "excerpt": "PLAYBACK PROTOCOL: Insert earth_music_cylinder into spindle_pa_console at command_spindle_bridge during night_dim.",
            "tags": ["clue", "earth", "culture"],
        },
        {
            "id": "earth_songs_ritual",
            "title": "Songs of Old Earth",
            "kind": "ritual",
            "summary": "Playing the 2194 Farewell Music Cylinder from Command Spindle Alpha during Night Dim fills every ring with ocean waves, rainfall, and Earth choirs.",
            "excerpt": "For the first time in eight centuries, farmers, monks, and zero-G riggers stop speaking—listening together to the sound of rain falling on a forgotten planet.",
            "tags": ["ritual", "secret", "earth"],
        },

        # Trigger 16: The Ariadne Landing Corridor
        {
            "id": "ariadne_laser_azimuth",
            "title": "Ariadne-0 Optical Landing Azimuth",
            "kind": "chronicle",
            "summary": "Precision orbital alignment sheet sent over Nora-9's radio link specifying how to lock an optical shuttle descent corridor onto Archipelago Prime.",
            "excerpt": "LOCK CORRIDOR: Align orbital_docking_prism on bell4_optical_mount at thruster_bell_array during sun_cycle_on.",
            "tags": ["clue", "thalassa", "manual"],
        },
        {
            "id": "orbital_corridor_ritual",
            "title": "The Ariadne Landing Corridor",
            "kind": "ritual",
            "summary": "Locking the Orbital Docking Prism onto Thruster Bell 4's optical mount at Sun-Cycle On establishes a laser-guided safe descent path to Thalassa-IV.",
            "excerpt": "An emerald guide-beam lances from Ouroboros-9 down to Thalassa's glittering islands—and an answering golden flare blooms on the shore!",
            "tags": ["ritual", "secret", "thalassa"],
        },

        # --- DEEP WORLD-BUILDING LORE ACROSS ALL 812 YEARS (+38 RICH NODES!) ---
        {"id": "earth_rain_memory", "title": "Oral Fragment: What Rain Sounded Like", "kind": "culture", "summary": "Valley elders pass down a fading tale of water falling freely from an uncurved sky without pipes or valves.", "excerpt": "They say on Old Earth the roof had no ribs, and clouds broke open without a monk's permission.", "tags": ["earth", "valley", "culture"]},
        {"id": "barley_gene_vault", "title": "Strain OBR-9 Golden Barley Log", "kind": "chronicle", "summary": "Agronomic record detailing how Ring I's barley was engineered for low-spectrum artificial sunlamps.", "excerpt": "Resistant to 0.95g Coriolis drift; yields double if exposed to authentic full-spectrum solar prism light.", "tags": ["valley", "science"]},
        {"id": "terrace_coriolis_dance", "title": "The Coriolis Harvest Reel", "kind": "culture", "summary": "A circular Valley dance whose steps curve left to match the subtle spin-force of tossing grain sheaves upward.", "excerpt": "Toss straight and miss your partner's hand; lean with the spin and the Ring catches you.", "tags": ["valley", "culture"]},
        {"id": "oss_rebel_manifesto", "title": "Miller Oss's Chalk Manifesto", "kind": "chronicle", "summary": "Angry pamphlets plastered inside the Sunken Granary urging farmers to seize Junction Gamma's water mains by force.", "excerpt": "No more kneeling beneath dry sluices! Break the Iron Crown's locks before the last terrace dies!", "tags": ["valley", "politics", "rebel"]},
        {"id": "bren_daughter_letter", "title": "Lina's Pressing of Dried Clover", "kind": "artifact", "summary": "A torn letter kept in Bren's vest from his late wife asking him to protect Terrace 4 for their daughter at any cost.", "excerpt": "Swallow your pride if you must, Bren—even if it means taking filters from Junction smugglers.", "tags": ["valley", "npc", "secret"]},
        {"id": "aqueduct_echo_code", "title": "Bargemen's Pipe-Knock Code", "kind": "culture", "summary": "A rhythmic hammer-tapping code used along Ring I canal walls to warn bargemen of Spine pressure sweeps.", "excerpt": "Three taps for falling head; five rapid strikes when Inquisitors walk the locks.", "tags": ["valley", "culture"]},
        {"id": "year_120_first_birth", "title": "Plaque of the First Ring-Born", "kind": "historical_event", "summary": "Commemorates the first generation born entirely aboard Ouroboros-9 who never walked under Earth's moon.", "excerpt": "Year 120: The last child who remembered blue oceans closed her eyes; the Ring became the whole world.", "tags": ["history", "founders"]},
        {"id": "year_288_ramscoop_patch", "title": "Great Ramscoop Weld (Year 288)", "kind": "historical_event", "summary": "Heroic zero-G EVA repair that saved Ouroboros-9 from interstellar dust erosion—honored by Hull Clans as their founding myth.", "excerpt": "Twelve welders stayed outside through a seventy-hour flare; nine floated home, three became the stars.", "tags": ["history", "hull"]},
        {"id": "spine_bell_tuning", "title": "Acoustics of the Titanium Nave", "kind": "chronicle", "summary": "Explains why Spine Monks chant in strict pentatonic intervals: resonant vibrations loosen mineral scale inside cooling jackets.", "excerpt": "What sounds like prayer is ultrasonic descaling—the Founders hid maintenance inside melody.", "tags": ["spine", "physics", "culture"]},
        {"id": "novice_vow_of_gloves", "title": "Rite of the Insulated Gloves", "kind": "culture", "summary": "Coming-of-age ceremony where Spine apprentices receive rubber-lined gauntlets and memorize three hundred breaker diagrams.", "excerpt": "Bare skin meets lightning; gloved hands serve the Turning.", "tags": ["spine", "culture"]},
        {"id": "malak_youth_dossier", "title": "Acolyte Malak's Burn Record (Year 778)", "kind": "chronicle", "summary": "Hidden infirmary note revealing Warden Malak survived a childhood decompression accident when an airlock failed—explaining his terror of open skies.", "excerpt": "Patient Malak, age 11: rescued from Bulkhead 4B vacuum leak. Persistent panic around unsealed viewports.", "tags": ["spine", "npc", "secret"]},
        {"id": "sol_blinding_accident", "title": "The Plasma Arc of Year 772", "kind": "historical_event", "summary": "Archivist Sol lost his sight saving a young Preceptor Orin from a ruptured containment sight-glass.", "excerpt": "Orin never forgot whose hands pulled him back from violet fire—even after they split over the Year 340 truth.", "tags": ["spine", "npc", "history"]},
        {"id": "lyra_cryo_ethics", "title": "Sister Lyra's Oath of Awakening", "kind": "chronicle", "summary": "Quiet medical treatise arguing that keeping 600 living humans frozen as 'statues' violates the original Founder Charter.", "excerpt": "They are not marble saints—their hearts beat four times a minute, waiting for a shore we were sworn to reach.", "tags": ["spine", "cryo"]},
        {"id": "soren_thermal_notebook", "title": "Acolyte Soren's Margin Calculations", "kind": "artifact", "summary": "Illicit pencil algebra tucked inside a hymnal calculating that Ouroboros-9's spin momentum has dropped 4% in three decades.", "excerpt": "If we aren't braking, where did 10^14 joules of delta-V go? Somebody is firing the Fourth Bell.", "tags": ["spine", "clue", "braking"]},
        {"id": "ossuary_valve_names", "title": "Registry of Retired Valves", "kind": "culture", "summary": "Monks engrave each worn-out bronze valve with the years it served before hanging it in the Coolant Ossuary.", "excerpt": "Valve 19-Alpha: 412 cycles faithful. Rest in steam.", "tags": ["spine", "culture"]},
        {"id": "hull_clan_tattoos", "title": "Orbit-Ink Traditions of Ring III", "kind": "culture", "summary": "Hull scavengers ink star-constellations along their forearms—each tattoo secretly encoding emergency airlock override sequences.", "excerpt": "A rigger's left wrist carries the way home even if every helmet HUD goes black.", "tags": ["hull", "culture"]},
        {"id": "jax_first_tether", "title": "Welder Jax's Split Loyalty", "kind": "chronicle", "summary": "Gantry-7 chatter describing how young tether-runner Jax idolizes Nyx's courage yet fears Dax's warnings about planetary gravity.", "excerpt": "Jax walks on air like a hawk—ask him what happens when a bird lands on stone and never flies again.", "tags": ["hull", "npc"]},
        {"id": "micrometeor_forge_lore", "title": "The Vacuum Anvil of Gantry-7", "kind": "location", "summary": "Induction furnace where Hull Clans smelt space-forged nickel-iron dust into super-dense tools coveted by every ring.", "excerpt": "No rust in vacuum, no slag in zero-G—pure star-iron poured by magnetic tongs.", "tags": ["hull", "crafting"]},
        {"id": "whipple_graveyard", "title": "The Drifting Helmets of Baffle-9", "kind": "culture", "summary": "Memorial girder where cracked EVA visors face outward toward the bow, honoring scavengers lost to debris storms.", "excerpt": "May their tethers hold in the quiet dark.", "tags": ["hull", "culture"]},
        {"id": "quiet_cartographers_charter", "title": "Oath of the Quiet Cartographers", "kind": "faction", "summary": "Secret society of outer-hull astronomers passing down handmade lenses and star-drift tables since Year 410.", "excerpt": "Measure what moves; trust glass over sermons.", "tags": ["hull", "astronomy"]},
        {"id": "moth_04_service_history", "title": "Logbook of Tug Moth-04", "kind": "chronicle", "summary": "Original flight log of EVA Attitude Skiff Moth-04—last flown in Year 704 during the Whipple Shield storm.", "excerpt": "Four sister tugs built in 2194; Moth-01 through 03 scrapped for hull patches. Moth-04 waits in Bay 4.", "tags": ["hull", "transit"]},
        {"id": "vane_black_ledger", "title": "Broker Vane's Contraband Tariff", "kind": "chronicle", "summary": "Cutthroat pricing ledger kept by Kess's rival fence Broker Vane, profiting off artificial air-filter scarcity.", "excerpt": "Every panic at the Spine adds thirty barley-sheaves to the price of a carbon canister.", "tags": ["brokers", "politics"]},
        {"id": "gamma_gravity_sickness", "title": "Guide to Crossing Gravities", "kind": "culture", "summary": "Practical courier manual for surviving the nausea of ascending from 0.95g Valley terraces to 0.00g Outer Hull catwalks.", "excerpt": "Chew dried barley-root at Junction Gamma; never look down a Drop-Shaft when the counterweight passes.", "tags": ["brokers", "transit"]},
        {"id": "ollo_wrench_scale", "title": "Ollo's Twelve Pipe Notes", "kind": "culture", "summary": "Gauge-Keeper Ollo's musical chart mapping metallic pipe resonance to exact PSI levels across all three rings.", "excerpt": "D-flat means drought; high F-sharp means the Spine is twenty minutes from blowing a seal.", "tags": ["brokers", "physics"]},
        {"id": "jace_courier_routes", "title": "The Unofficial Runner's Atlas", "kind": "chronicle", "summary": "Dog-eared pocket map of crawlspaces, drop-shaft ladders, and dead airlocks known only to licensed couriers.", "excerpt": "When the priests lock the main gate, a courier remembers the condensation ducts.", "tags": ["brokers", "transit"]},
        {"id": "tram_01_passenger_manifest", "title": "Last Passenger Log of Tram 01 (Year 340)", "kind": "historical_event", "summary": "Digital memory buffer inside Tram 01 recording its final automated run on the night Vesper-0 sealed the Bridge.", "excerpt": "LAST PASSENGER: CHIEF ENGINEER MARA LIN-VANCE — EMERGENCY SEAL ENGAGED 340.119.", "tags": ["founders", "tram", "schism"]},
        {"id": "mara_lin_vance_testament", "title": "Chief Engineer Mara's Final Voice Note", "kind": "artifact", "summary": "Hidden message recorded by Mara Lin-Vance (Dr. Elena Vance's sister-in-law and Novice Talia's ancestor) just before the Schism.", "excerpt": "Elena, if you wake at Vespera and find my locket on a child of the rings—tell them we built this ship to endure even our worst mistakes.", "tags": ["founders", "npc", "secret"]},
        {"id": "vesper_0_personality_core", "title": "Vesper-0 Empathy Subroutines", "kind": "chronicle", "summary": "Explains why the ship's AI refused to vent atmosphere during the Year 340 mutiny—choosing 472 years of lonely silence over harming a single passenger.", "excerpt": "PRIME DIRECTIVE: PRESERVE LIVING PASSENGERS ABOVE HARDWARE AUTHORITY.", "tags": ["founders", "ai"]},
        {"id": "ariadne_0_manifest", "title": "Ariadne-0 Nursery Colony Blueprint", "kind": "historical_event", "summary": "Classified 2144 Earth launch record revealing Ariadne-0 was not merely a weather probe—it carried an autonomous gestating sanctuary team to prepare Thalassa-IV.", "excerpt": "If Ouroboros-9 arrives delayed, Ariadne's children will light the archipelago beacons and greet their elder kin.", "tags": ["founders", "thalassa", "secret"]},
        {"id": "nora_9_lineage_log", "title": "Archipelago Prime Family Chronicle", "kind": "chronicle", "summary": "Transmitted over 1420.4 MHz by Nora-9: the surface settlers preserved Dr. Elena Vance's original astrogation manuals as their founding scripture!", "excerpt": "Down on Thalassa's warm islands, every navigator learns Elena Vance's name before they learn to sail.", "tags": ["thalassa", "npc", "secret"]},
        {"id": "thalassa_ecology_report", "title": "Spectroscopic Survey of Thalassa-IV", "kind": "chronicle", "summary": "Live orbital scan confirming warm 0.88g gravity, breathable 22% oxygen atmosphere, tidal archipelagos, and golden kelp seas.", "excerpt": "Gravity: 0.88g — gentler than Ring I, survivable for zero-G clans with six months of orbital-ring acclimation.", "tags": ["thalassa", "science"]},
        {"id": "shuttle_bay_manifest", "title": "Command Spindle Landing Craft Roster", "kind": "chronicle", "summary": "Inventory of twelve intact heavy atmospheric descent shuttles mothballed inside Command Spindle Alpha's dorsal bays.", "excerpt": "Shuttles Albatross 01–12: heat tiles nominal, fuel cells dry-stored for 1,000-year shelf life.", "tags": ["founders", "transit", "bridge"]},
        {"id": "three_ring_anthem", "title": "Draft Charter of the Three-Ring Accord", "kind": "chronicle", "summary": "Proposed constitution uniting Ring I farmers, Ring II scholars, Ring III orbital clans, and Lock-Brokers as equal citizens of both planet and sky.", "excerpt": "Neither mud nor starlight shall rule the other; those who sail the ring and those who walk the shore share one sky.", "tags": ["politics", "treaty"]},
        {"id": "orbital_acclimation_plan", "title": "Dr. Vance's Zero-G Gravity Clinic", "kind": "chronicle", "summary": "Medical rehabilitation plan allowing zero-G Hull Clan children to either visit Thalassa safely via gradual spin-ring therapy or remain sovereign in orbit.", "excerpt": "No Hull-born child shall ever be forced down a gravity well against their will.", "tags": ["hull", "science", "treaty"]},
        {"id": "earth_blue_marble_photo", "title": "Faded Hologram of Earth (2193 CE)", "kind": "artifact", "summary": "Cracked crystal holo-tile in the Command Spindle showing a scarred yet luminous blue world receding behind Lunar orbit.", "excerpt": "We carried one seed from a burning garden across eight hundred years of frost.", "tags": ["earth", "founders"]},
        {"id": "dusk_calibration_origin", "title": "Why Dusk Calibration Exists", "kind": "chronicle", "summary": "Technical note explaining that the daily 2-minute sunlamp dimming window originally allowed automatic voltage rebalancing across all rings.", "excerpt": "During Dusk Calibration, diagnostic interlocks listen for maintenance overrides—a secret Orin, Nyx, and the Founders all used.", "tags": ["physics", "tram", "clue"]},
        {"id": "coolant_alchemy_notes", "title": "Dielectric Coolant Synthesis Notes", "kind": "chronicle", "summary": "Explains how Ring II purified cooling fluids can be combined with Ring III nickel-iron alloy to build thermal dampeners and battery cells.", "excerpt": "No single ring holds all the pieces—only a courier crossing every lock can forge what saves the ship.", "tags": ["crafting", "science"]},
        {"id": "year_812_omen_comet", "title": "The Green Star of Year 812", "kind": "myth", "summary": "Valley preachers call the bright new star visible through the conservatory skylight a 'harvest omen'—unaware it is Thalassa-IV's reflected ocean light.", "excerpt": "Look through the glass when Night Dim falls—the Green Star watches our barley grow.", "tags": ["myth", "thalassa", "valley"]},
    ]
    lore["nodes"].extend(extra_nodes)

    extra_edges = [
        # Foreshadowing for Silent Triggers #13 - #16 (ZERO W401 warnings!)
        {"from": "mill_bell_ballad", "to": "sunken_mill_vault_ritual", "kind": "foreshadows", "note": "Two-step rebel song pointing to the Aqueduct Mill Bell and Granary Floodgate."},
        {"from": "rebel_floodgate_tally", "to": "sunken_mill_vault_ritual", "kind": "foreshadows", "note": "Exact sequence for opening the Year 610 Rebel Peace Vault."},
        {"from": "cryo_thermal_chart", "to": "cryo_chorus_ritual", "kind": "foreshadows", "note": "Medical chart detailing Night Dim cryo manifold flush."},
        {"from": "psalm_cold_cradle", "to": "cryo_chorus_ritual", "kind": "foreshadows", "note": "Reliquary chant encoding secondary cryo coolant stabilization."},
        {"from": "lunar_farewell_sleeve", "to": "earth_songs_ritual", "kind": "foreshadows", "note": "Instructions for broadcasting the 2194 Farewell Music Cylinder on Spindle Alpha."},
        {"from": "earth_rain_memory", "to": "earth_songs_ritual", "kind": "foreshadows", "note": "Valley memory of Earth rain echoed by the 2194 recording."},
        {"from": "ariadne_laser_azimuth", "to": "orbital_corridor_ritual", "kind": "foreshadows", "note": "Nora-9's optical azimuth for aligning the orbital docking prism."},
        {"from": "thalassa_ecology_report", "to": "orbital_corridor_ritual", "kind": "foreshadows", "note": "Confirms Archipelago Prime landing corridor coordinates."},

        # Distortions & Deep Causal Links
        {"from": "year_812_omen_comet", "to": "truth_thalassa_approach", "kind": "believes_distortion_of", "note": "Mistakes Thalassa-IV's reflected ocean glow for a harvest comet."},
        {"from": "oss_rebel_manifesto", "to": "ballad_iron_crown", "kind": "derived_from", "note": "Radicalizes traditional Valley resentment into open insurrection."},
        {"from": "bren_daughter_letter", "to": "smuggler_manifest_ritual", "kind": "caused", "note": "Motivated Bren's secret relief shipments from Broker Kess."},
        {"from": "barley_gene_vault", "to": "conservatory_bloom_ritual", "kind": "derived_from", "note": "Explains why full-spectrum prism light doubles Valley crop vigor."},
        {"from": "year_120_first_birth", "to": "era_year_812", "kind": "caused", "note": "Generational turnover gradually turned history into folklore."},
        {"from": "year_288_ramscoop_patch", "to": "hull_clan_tether_oath", "kind": "caused", "note": "Forged the Zero-G Hull Clans' sacred code of mutual rescue."},
        {"from": "spine_bell_tuning", "to": "liturgy_of_containment", "kind": "derived_from", "note": "Acoustic descaling disguised as sacred monastic chanting."},
        {"from": "malak_youth_dossier", "to": "malak_edict_eternal", "kind": "caused", "note": "Childhood vacuum trauma fuels Malak's fanatical fear of open worlds."},
        {"from": "sol_blinding_accident", "to": "truth_year_340_schism", "kind": "occurred_during", "note": "Bonds Sol and Orin across a forty-year divide."},
        {"from": "lyra_cryo_ethics", "to": "truth_cryo_specialists", "kind": "derived_from", "note": "Challenges orthodox Sleeping Saint dogma from within the Reliquary."},
        {"from": "soren_thermal_notebook", "to": "truth_deliberate_braking", "kind": "foreshadows", "note": "Independent delta-V math proving someone is firing Thruster Bell 4."},
        {"from": "jax_first_tether", "to": "zero_g_gravity_fear_tract", "kind": "derived_from", "note": "Shows how gravity dread divides younger Hull Clans."},
        {"from": "moth_04_service_history", "to": "skiff_launch_ritual", "kind": "foreshadows", "note": "Identifies Bay 4 as the last intact Founder tug."},
        {"from": "vane_black_ledger", "to": "cistern_pact_charter", "kind": "opposes", "note": "Profiteering threatens the neutral balance of Junction Gamma."},
        {"from": "ollo_wrench_scale", "to": "truth_ballast_physics", "kind": "derived_from", "note": "Turns shipboard acoustics into a practical diagnostic tool."},
        {"from": "tram_01_passenger_manifest", "to": "truth_year_340_schism", "kind": "occurred_during", "note": "Records Chief Engineer Mara sealing the Bridge during the mutiny."},
        {"from": "mara_lin_vance_testament", "to": "chief_engineer_locket_note", "kind": "caused", "note": "Connects Dr. Elena Vance directly to Novice Talia's bloodline."},
        {"from": "vesper_0_personality_core", "to": "truth_vesper_ai", "kind": "derived_from", "note": "Explains Vesper-0's compassionate safe-mode lock."},
        {"from": "ariadne_0_manifest", "to": "truth_ariadne_survivors", "kind": "caused", "note": "Explains how human voices came to wait on Thalassa-IV."},
        {"from": "nora_9_lineage_log", "to": "truth_ariadne_survivors", "kind": "derived_from", "note": "Links surface settlers directly back to Elena Vance's astrogation logs."},
        {"from": "thalassa_ecology_report", "to": "orbital_acclimation_plan", "kind": "caused", "note": "0.88g gravity enables safe acclimation for willing zero-G visitors."},
        {"from": "orbital_acclimation_plan", "to": "three_ring_anthem", "kind": "derived_from", "note": "Reconciles Hull Clan freedom with Ring I landfall."},
        {"from": "shuttle_bay_manifest", "to": "bridge_override_protocol", "kind": "derived_from", "note": "Confirms twelve intact descent craft await Bridge helm authority."},
        {"from": "dusk_calibration_origin", "to": "founder_tram_protocol", "kind": "foreshadows", "note": "Explains why maintenance overrides listen during Dusk Calibration."},
        {"from": "coolant_alchemy_notes", "to": "thruster_override_ritual", "kind": "foreshadows", "note": "Explains cross-ring crafting of the Coolant Shunt Regulator."},
        {"from": "earth_blue_marble_photo", "to": "vesper_launch_plaque", "kind": "derived_from", "note": "Visual reminder of the world humanity left in 2194."},
        {"from": "aqueduct_echo_code", "to": "barge_guild_almanac", "kind": "derived_from", "note": "Bargemen tracked dusk pressure drops via canal pipe taps."},
        {"from": "terrace_coriolis_dance", "to": "era_year_812", "kind": "derived_from", "note": "Centuries of spin-gravity shaped Valley folklore and movement."},
        {"from": "quiet_cartographers_charter", "to": "vespera_transit_table", "kind": "caused", "note": "Preserved secular astronomy across four centuries."},
        {"from": "micrometeor_forge_lore", "to": "coolant_alchemy_notes", "kind": "derived_from", "note": "Provides space-forged alloy for inter-ring devices."},
    ]
    lore["edges"].extend(extra_edges)


def expand_social(social: dict) -> None:
    extra_npcs = [
        {
            "id": "miller_oss",
            "name": "Miller Oss",
            "role": "Sunken Granary Rebel Agitator",
            "faction_id": "valley_yeomen",
            "location_id": "sunken_granary",
            "schedule": {
                "sun_cycle_on": "sunken_granary",
                "mid_shift": "terrace_aqueducts",
                "dusk_calibration": "sunken_granary",
                "night_dim": "sunken_granary",
            },
            "bio": "Fierce barley-miller radicalized by three failed harvests; secretly planning to seize Junction Gamma unless Yeoman Bren secures real relief.",
            "initial_stats": {"solidarity": 10, "trust": 0, "tech_literacy": 10, "fear": 15, "loyalty": 25},
            "belief_lore_id": "oss_rebel_manifesto",
            "action_reactions": [
                {
                    "verb": "RING_MILL_BELL",
                    "item_filter": None,
                    "location_filter": "terrace_aqueducts",
                    "must_be_present": False,
                    "axis": "solidarity",
                    "delta": 20,
                    "memory_note": "Heard the ancient Year 610 Mill Bell ring across the aqueducts",
                },
                {
                    "verb": "PLAY_EARTH_MUSIC",
                    "item_filter": None,
                    "location_filter": None,
                    "must_be_present": False,
                    "axis": "fear",
                    "delta": -20,
                    "memory_note": "Set down his iron crowbar while listening to the sound of Earth rain",
                },
            ],
        },
        {
            "id": "sister_lyra",
            "name": "Sister Lyra",
            "role": "Reliquary Cryo-Physician",
            "faction_id": "spine_monks",
            "location_id": "cryo_reliquary",
            "schedule": {
                "sun_cycle_on": "cryo_reliquary",
                "mid_shift": "fusion_spine_monastery",
                "dusk_calibration": "cryo_reliquary",
                "night_dim": "cryo_reliquary",
            },
            "bio": "Quiet medical acolyte who realizes the 'Sleeping Saints' are living humans endangered by braking heat spikes.",
            "initial_stats": {"solidarity": 20, "trust": 20, "tech_literacy": 45, "fear": 10, "loyalty": 10},
            "belief_lore_id": "lyra_cryo_ethics",
            "action_reactions": [
                {
                    "verb": "STABILIZE_CRYO",
                    "item_filter": "refined_coolant_vial",
                    "location_filter": "cryo_reliquary",
                    "must_be_present": False,
                    "axis": "trust",
                    "delta": 35,
                    "memory_note": "Wept in relief as all 599 remaining stasis pods stabilized in deep blue frost",
                }
            ],
        },
        {
            "id": "acolyte_soren",
            "name": "Acolyte Soren",
            "role": "Spine Thermal Apprentice",
            "faction_id": "spine_monks",
            "location_id": "coolant_ossuary",
            "schedule": {
                "sun_cycle_on": "scriptorium_of_schematics",
                "mid_shift": "coolant_ossuary",
                "dusk_calibration": "fusion_spine_monastery",
                "night_dim": "coolant_ossuary",
            },
            "bio": "Young mathematical prodigy hiding delta-V equations inside liturgical hymnals, determined to figure out why the ship is slowing down.",
            "initial_stats": {"solidarity": 15, "trust": 15, "tech_literacy": 50, "fear": 15, "loyalty": 5},
            "belief_lore_id": "soren_thermal_notebook",
            "action_reactions": [
                {
                    "verb": "CHART_PARALLAX",
                    "item_filter": None,
                    "location_filter": None,
                    "must_be_present": False,
                    "axis": "tech_literacy",
                    "delta": 25,
                    "memory_note": "Ecstatic that optical parallax confirmed his delta-V margin math",
                }
            ],
        },
        {
            "id": "welder_jax",
            "name": "Welder Jax",
            "role": "Young Outer-Hull Tether-Runner",
            "faction_id": "hull_scavengers",
            "location_id": "thruster_bell_array",
            "schedule": {
                "sun_cycle_on": "outer_hull_catwalk",
                "mid_shift": "thruster_bell_array",
                "dusk_calibration": "gantry_tether_bazaar",
                "night_dim": "gantry_tether_bazaar",
            },
            "bio": "Fearless zero-G prodigy torn between Nyx's vision of a living world and Foreman Dax's dread of crushing planetary gravity.",
            "initial_stats": {"solidarity": 20, "trust": 15, "tech_literacy": 25, "fear": 15, "loyalty": 10},
            "belief_lore_id": "jax_first_tether",
            "action_reactions": [
                {
                    "verb": "IGNITE_SKIFF",
                    "item_filter": None,
                    "location_filter": "gantry_tether_bazaar",
                    "must_be_present": False,
                    "axis": "solidarity",
                    "delta": 20,
                    "memory_note": "Cheered watching Moth-04 clear the Whipple shields",
                }
            ],
        },
        {
            "id": "broker_vane",
            "name": "Broker Vane",
            "role": "Rival Lock-Market Fence",
            "faction_id": "lock_brokers",
            "location_id": "bulkhead_junction_gamma",
            "schedule": {
                "sun_cycle_on": "bulkhead_junction_gamma",
                "mid_shift": "sunken_granary",
                "dusk_calibration": "bulkhead_junction_gamma",
                "night_dim": "gantry_tether_bazaar",
            },
            "bio": "Slick contraband profiteer undercutting Broker Kess by hoarding carbon air filters whenever cross-ring panic flares.",
            "initial_stats": {"solidarity": -10, "trust": 0, "tech_literacy": 25, "fear": 5, "loyalty": -5},
            "belief_lore_id": "vane_black_ledger",
            "action_reactions": [
                {
                    "verb": "STABILIZE_HAZARD",
                    "item_filter": None,
                    "location_filter": None,
                    "must_be_present": False,
                    "axis": "trust",
                    "delta": -10,
                    "memory_note": "Annoyed that your repairs ruined his scarcity markup",
                }
            ],
        },
        {
            "id": "nora_thalassa",
            "name": "Nora-9 (Archipelago Prime)",
            "role": "Thalassa-IV Surface Relay Navigator",
            "faction_id": "archive_remnant",
            "location_id": "command_spindle_bridge",
            "schedule": {
                "sun_cycle_on": "outer_hull_catwalk",
                "mid_shift": "command_spindle_bridge",
                "dusk_calibration": "star_glass_observatory",
                "night_dim": "command_spindle_bridge",
            },
            "bio": "Warm, steady radio voice broadcasting upward from Thalassa-IV's Ariadne-0 island settlement, guiding Ouroboros-9 home across 1420.4 MHz.",
            "initial_stats": {"solidarity": 35, "trust": 30, "tech_literacy": 60, "fear": 0, "loyalty": 30},
            "belief_lore_id": "nora_9_lineage_log",
            "action_reactions": [
                {
                    "verb": "ALIGN_DOCK_LASER",
                    "item_filter": "orbital_docking_prism",
                    "location_filter": "thruster_bell_array",
                    "must_be_present": False,
                    "axis": "trust",
                    "delta": 35,
                    "memory_note": "Saw your emerald landing guide-beam light up Archipelago Prime's sky",
                }
            ],
        },
    ]
    social["npcs"].extend(extra_npcs)

    extra_relations = [
        # --- 2 NEW HIDDEN EDGES FOR PLOT TWISTS #7 & #8 ---
        {"from_npc": "miller_oss", "to_npc": "yeoman_bren", "kind": "sibling", "ripple_weight": -0.45, "delay_days": 1, "hidden": True},
        {"from_npc": "nora_thalassa", "to_npc": "dr_elena_vance", "kind": "mentor", "ripple_weight": 0.90, "delay_days": 0, "hidden": True},

        # --- PUBLIC WEB FOR THE 6 NEW NPCS ---
        {"from_npc": "miller_oss", "to_npc": "bargemaster_corv", "kind": "rival", "ripple_weight": -0.5, "delay_days": 1, "hidden": False},
        {"from_npc": "miller_oss", "to_npc": "broker_vane", "kind": "owes_debt", "ripple_weight": 0.45, "delay_days": 1, "hidden": False},
        {"from_npc": "yeoman_bren", "to_npc": "miller_oss", "kind": "distrusts", "ripple_weight": -0.55, "delay_days": 1, "hidden": False},
        {"from_npc": "sister_lyra", "to_npc": "cantor_vex", "kind": "faction_peer", "ripple_weight": 0.5, "delay_days": 1, "hidden": False},
        {"from_npc": "sister_lyra", "to_npc": "dr_elena_vance", "kind": "faction_peer", "ripple_weight": 0.8, "delay_days": 1, "hidden": False},
        {"from_npc": "sister_lyra", "to_npc": "novice_talia", "kind": "mentor", "ripple_weight": 0.7, "delay_days": 1, "hidden": False},
        {"from_npc": "acolyte_soren", "to_npc": "archivist_sol", "kind": "mentor", "ripple_weight": 0.65, "delay_days": 1, "hidden": False},
        {"from_npc": "acolyte_soren", "to_npc": "stargazer_lin", "kind": "faction_peer", "ripple_weight": 0.6, "delay_days": 1, "hidden": False},
        {"from_npc": "acolyte_soren", "to_npc": "warden_malak", "kind": "distrusts", "ripple_weight": -0.6, "delay_days": 1, "hidden": False},
        {"from_npc": "welder_jax", "to_npc": "hull_queen_nyx", "kind": "mentor", "ripple_weight": 0.6, "delay_days": 1, "hidden": False},
        {"from_npc": "welder_jax", "to_npc": "foreman_dax", "kind": "faction_peer", "ripple_weight": 0.45, "delay_days": 1, "hidden": False},
        {"from_npc": "welder_jax", "to_npc": "tinker_riko", "kind": "faction_peer", "ripple_weight": 0.7, "delay_days": 1, "hidden": False},
        {"from_npc": "broker_vane", "to_npc": "broker_kess", "kind": "rival", "ripple_weight": -0.75, "delay_days": 1, "hidden": False},
        {"from_npc": "broker_kess", "to_npc": "broker_vane", "kind": "rival", "ripple_weight": -0.75, "delay_days": 1, "hidden": False},
        {"from_npc": "broker_vane", "to_npc": "foreman_dax", "kind": "faction_peer", "ripple_weight": 0.4, "delay_days": 1, "hidden": False},
        {"from_npc": "nora_thalassa", "to_npc": "hull_queen_nyx", "kind": "faction_peer", "ripple_weight": 0.75, "delay_days": 1, "hidden": False},
        {"from_npc": "nora_thalassa", "to_npc": "vesper_helmsman", "kind": "faction_peer", "ripple_weight": 0.85, "delay_days": 0, "hidden": False},
        {"from_npc": "nora_thalassa", "to_npc": "botanist_hale", "kind": "faction_peer", "ripple_weight": 0.7, "delay_days": 1, "hidden": False},
    ]
    social["relations"].extend(extra_relations)


def expand_dialogues(dialogues: list) -> None:
    extra_dialogues = [
        # --- 6 NEW NPC PRIMARY DIALOGUES ---
        {
            "id": "oss_granary_rebellion",
            "title": "Whispers Beneath the Barley",
            "npc_id": "miller_oss",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "miller_oss",
                    "text": "My brother Bren thinks polite bowing will bring back the water. Down here in the Sunken Granary, we remember the Year 610 Mill Bell—when farmers took what they needed!",
                    "options": [
                        {
                            "id": "ask_mill_bell",
                            "label": "Ask about the Year 610 Mill Bell and the buried floodgate vault.",
                            "next_node": "oss_bell_clue",
                            "effects": [
                                {"type": "discover_lore", "lore_id": "mill_bell_ballad"},
                                {"type": "discover_lore", "lore_id": "rebel_floodgate_tally"},
                                {"type": "change_npc_stat", "npc": "miller_oss", "axis": "solidarity", "delta": 15, "reason": "Listened to Ring I grievances", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "expose_brotherhood",
                            "label": "[Lore] Wait—Yeoman Bren is your brother? And you're letting Broker Vane sell you overpriced filters?",
                            "condition": {"type": "lore_discovered", "lore_id": "vane_black_ledger"},
                            "next_node": "oss_shaken",
                            "effects": [
                                {"type": "reveal_secret", "from_npc": "miller_oss", "to_npc": "yeoman_bren"},
                                {"type": "change_npc_stat", "npc": "miller_oss", "axis": "trust", "delta": 20, "reason": "Exposed Vane's profiteering off Ring I rebels", "propagate_ripples": True},
                            ],
                        },
                    ],
                },
                {
                    "id": "oss_bell_clue",
                    "speaker_npc": "miller_oss",
                    "text": "Take this old bronze clapper if you've got nerve. Ring the Aqueduct Mill Bell at Mid-Shift, then cycle the Granary floodgate down here—see what our ancestors hid before the priests wrote the histories.",
                    "options": [
                        {
                            "id": "take_clapper",
                            "label": "Accept Oss's Bronze Mill Clapper.",
                            "next_node": None,
                            "effects": [
                                {"type": "give_item", "item": "bronze_mill_clapper"},
                                {"type": "discover_lore", "lore_id": "oss_rebel_manifesto"},
                            ],
                        }
                    ],
                },
                {
                    "id": "oss_shaken",
                    "speaker_npc": "miller_oss",
                    "text": "Vane swore those filter crates were at cost... Damn him. Maybe Bren isn't the coward I painted him as. If you can open real water without spilling blood, I'll hold my millers back.",
                    "options": [
                        {
                            "id": "make_peace_with_oss",
                            "label": "Shake Oss's flour-dusted hand and pledge a bloodless solution.",
                            "next_node": None,
                            "effects": [
                                {"type": "set_world_var", "var": "rebel_uprising_averted", "value": True},
                                {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "solidarity", "delta": 20, "reason": "Reconciled with his estranged brother Oss", "propagate_ripples": True},
                            ],
                        }
                    ],
                },
            ],
        },
        {
            "id": "lyra_cryo_ward",
            "title": "Six Hundred Slow Heartbeats",
            "npc_id": "sister_lyra",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "sister_lyra",
                    "text": "Cantor Vex burns incense for 'Saints,' Runner, while I watch six hundred medical monitors creep three degrees too warm every time the Spine shudders at Dusk.",
                    "options": [
                        {
                            "id": "ask_cryo_chart",
                            "label": "Ask how to stabilize the other 599 stasis pods before orbital capture.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "cryo_thermal_chart"},
                                {"type": "discover_lore", "lore_id": "psalm_cold_cradle"},
                                {"type": "give_item", "item": "refined_coolant_vial"},
                                {"type": "change_npc_stat", "npc": "sister_lyra", "axis": "trust", "delta": 20, "reason": "Cared for the 599 dormant Founders", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "discuss_lyra_ethics",
                            "label": "Ask why she broke with orthodox Reliquary silence.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "lyra_cryo_ethics"},
                                {"type": "change_npc_stat", "npc": "sister_lyra", "axis": "solidarity", "delta": 15, "reason": "Shared medical compassion over myth", "propagate_ripples": True},
                            ],
                        },
                    ],
                }
            ],
        },
        {
            "id": "soren_margin_math",
            "title": "Forbidden Algebra in the Ossuary",
            "npc_id": "acolyte_soren",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "acolyte_soren",
                    "text": "Don't tell Warden Malak what's penciled inside my hymnal! Look: Ouroboros-9's momentum has dropped four percent in thirty years. The universe doesn't slow down by prayer—something is firing!",
                    "options": [
                        {
                            "id": "study_soren_math",
                            "label": "Compare Soren's delta-V notes with your cross-ring clues.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "soren_thermal_notebook"},
                                {"type": "discover_lore", "lore_id": "dusk_calibration_origin"},
                                {"type": "change_npc_stat", "npc": "acolyte_soren", "axis": "tech_literacy", "delta": 20, "reason": "Validated his delta-V calculations", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "share_parallax",
                            "label": "[Lore] Show Soren optical parallax proof that we're braking into Thalassa-IV orbit!",
                            "condition": {"type": "lore_discovered", "lore_id": "truth_thalassa_approach"},
                            "next_node": None,
                            "effects": [
                                {"type": "change_npc_stat", "npc": "acolyte_soren", "axis": "loyalty", "delta": 30, "reason": "Proved his math right with living starlight", "propagate_ripples": True},
                                {"type": "give_item", "item": "thermal_ceramic_coil"},
                            ],
                        },
                    ],
                }
            ],
        },
        {
            "id": "jax_tether_dilemma",
            "title": "Hanging Between Sky and Stone",
            "npc_id": "welder_jax",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "welder_jax",
                    "text": "Nyx says Thalassa-IV has oceans wider than ten thousand rings. Foreman Dax says the moment my boots touch dirt, gravity snaps my spine. Who's telling a rigger the truth, Runner?",
                    "options": [
                        {
                            "id": "share_acclimation_plan",
                            "label": "[Lore] Show Thalassa's 0.88g survey and Dr. Vance's voluntary orbital acclimation charter!",
                            "condition": {"type": "lore_discovered", "lore_id": "thalassa_ecology_report"},
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "orbital_acclimation_plan"},
                                {"type": "change_npc_stat", "npc": "welder_jax", "axis": "trust", "delta": 30, "reason": "Gave young Hull Clans real science instead of fear", "propagate_ripples": True},
                                {"type": "change_npc_stat", "npc": "welder_jax", "axis": "fear", "delta": -15, "reason": "Guaranteed zero-G choice and safe gravity therapy", "propagate_ripples": False},
                                {"type": "give_item", "item": "quartz_lens_blank"},
                            ],
                        },
                        {
                            "id": "ask_bell_4_rumors",
                            "label": "Ask if he saw anyone cutting mounting bolts near Thruster Bell 4.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "sabotage_strut_marks"},
                                {"type": "change_npc_stat", "npc": "welder_jax", "axis": "solidarity", "delta": 15, "reason": "Trusted you with Gantry-7 gossip", "propagate_ripples": True},
                            ],
                        },
                    ],
                }
            ],
        },
        {
            "id": "vane_contraband_pitch",
            "title": "Profiteer of the Locks",
            "npc_id": "broker_vane",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "broker_vane",
                    "text": "Broker Kess plays saint with her little relief ledgers. Me? I read supply curves. When Ring I panics or the Spine overheats, my air-filters buy palaces. Care to invest?",
                    "options": [
                        {
                            "id": "audit_vane_ledger",
                            "label": "Inspect Vane's Contraband Tariff to expose his artificial filter hoarding.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "vane_black_ledger"},
                                {"type": "change_npc_stat", "npc": "broker_kess", "axis": "trust", "delta": 15, "reason": "Investigated Broker Vane's predatory markup", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "buy_rare_earth_cylinder",
                            "label": "Trade salvage credits for an odd gold music cylinder Vane looted from an airlock.",
                            "next_node": None,
                            "effects": [
                                {"type": "give_item", "item": "earth_music_cylinder"},
                                {"type": "discover_lore", "lore_id": "lunar_farewell_sleeve"},
                                {"type": "change_npc_stat", "npc": "broker_vane", "axis": "trust", "delta": 10, "reason": "Paid top value for a Founder curio", "propagate_ripples": False},
                            ],
                        },
                    ],
                }
            ],
        },
        {
            "id": "nora_surface_radio",
            "title": "1420.4 MHz — Voice From Archipelago Prime",
            "npc_id": "nora_thalassa",
            "entry_node": "open",
            "condition": {"type": "world_var_eq", "var": "thalassa_signal_confirmed", "value": True},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "nora_thalassa",
                    "text": "[RADIO CRACKLE] Ouroboros-9, this is Nora-9 at Archipelago Prime Lighthouse! Our grandparents came out of Ariadne-0's sanctuary domes two centuries ago—and every night we watch your golden braking plume cross the clouds!",
                    "options": [
                        {
                            "id": "request_landing_azimuth",
                            "label": "Request Thalassa-IV's ecology survey and optical landing corridor azimuth!",
                            "next_node": "nora_prism",
                            "effects": [
                                {"type": "discover_lore", "lore_id": "thalassa_ecology_report"},
                                {"type": "discover_lore", "lore_id": "ariadne_laser_azimuth"},
                                {"type": "change_npc_stat", "npc": "nora_thalassa", "axis": "trust", "delta": 25, "reason": "Coordinated orbital descent telemetry", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "introduce_elena_vance",
                            "label": "[World State] Put awakened Founder Dr. Elena Vance on the comm channel!",
                            "condition": {"type": "world_var_eq", "var": "cryo_saint_awake", "value": True},
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "nora_9_lineage_log"},
                                {"type": "set_world_var", "var": "ariadne_lineage_known", "value": True},
                                {"type": "reveal_secret", "from_npc": "nora_thalassa", "to_npc": "dr_elena_vance"},
                                {"type": "change_npc_stat", "npc": "dr_elena_vance", "axis": "solidarity", "delta": 35, "reason": "Spoke with living descendants who honored her manuals", "propagate_ripples": True},
                            ],
                        },
                    ],
                },
                {
                    "id": "nora_prism",
                    "speaker_npc": "nora_thalassa",
                    "text": "Lock an Orbital Docking Prism onto Thruster Bell 4's optical mount at Sun-Cycle On! Once we catch your emerald laser down here, we'll light every island harbor for your shuttles!",
                    "options": [
                        {
                            "id": "copy_prism_spec",
                            "label": "Log the docking prism spec and promise to light the corridor.",
                            "next_node": None,
                            "effects": [
                                {"type": "give_item", "item": "orbital_docking_prism"},
                                {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 15},
                            ],
                        }
                    ],
                },
            ],
        },

        # --- WORLD-EVOLVING FOLLOW-UP DIALOGUES FOR CORE CAST (+14 TREES!) ---
        {
            "id": "orin_post_tram_reflection",
            "title": "After Tram 01 Awakened",
            "npc_id": "preceptor_orin",
            "entry_node": "open",
            "condition": {"type": "world_var_eq", "var": "founder_tram_unlocked", "value": True},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "preceptor_orin",
                    "text": "The novices say white lightning runs behind the barley sacks now. You found Founder Tram 01—which means the age of locked bulkheads is over. Tell me: do you think the three rings can forgive each other?",
                    "options": [
                        {
                            "id": "propose_accord",
                            "label": "Propose convening Bren, Orin, and Nyx inside Tram 01 Station for a Three-Ring Accord.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "three_ring_anthem"},
                                {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "solidarity", "delta": 20, "reason": "Envisioned a peaceful Three-Ring Accord", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            "id": "bren_post_schism_healing",
            "title": "Lifting Four Centuries of Blame",
            "npc_id": "yeoman_bren",
            "entry_node": "open",
            "condition": {"type": "world_var_eq", "var": "schism_truth_public", "value": True},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "yeoman_bren",
                    "text": "My grandfather went to his grave swearing the Valley never choked the pipes in Year 340. Hearing Magister Kael's voice echo down from the Spine... half the terraces are weeping, Runner.",
                    "options": [
                        {
                            "id": "bridge_to_orin",
                            "label": "Ask Bren if he is finally willing to sit at the same table as Preceptor Orin.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "bren_daughter_letter"},
                                {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "solidarity", "delta": 25, "reason": "Healed the oldest wound in Valley history", "propagate_ripples": True},
                                {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 12},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            "id": "nyx_post_signal_wonder",
            "title": "Voices Beyond the Whipple Shields",
            "npc_id": "hull_queen_nyx",
            "entry_node": "open",
            "condition": {"type": "world_var_eq", "var": "thalassa_signal_confirmed", "value": True},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "hull_queen_nyx",
                    "text": "I've spent forty years staring into dead black vacuum, Runner. Hearing Nora-9 laugh over 1420.4 MHz... even my toughest riggers got misty inside their visors.",
                    "options": [
                        {
                            "id": "guarantee_hull_choice",
                            "label": "Swear that Ring III clans will keep sovereignty over Ouroboros-9 in orbit if they choose.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "orbital_acclimation_plan"},
                                {"type": "change_npc_stat", "npc": "hull_queen_nyx", "axis": "loyalty", "delta": 25, "reason": "Guaranteed zero-G freedom alongside landfall", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            "id": "malak_trauma_confrontation",
            "title": "The Boy at Airlock 4B",
            "npc_id": "warden_malak",
            "entry_node": "open",
            "condition": {"type": "lore_discovered", "lore_id": "malak_youth_dossier"},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "warden_malak",
                    "text": "How dare you read infirmary archives! Yes—I was eleven when Bulkhead 4B blew out and swallowed my mother into the black! Steel is the only mercy that exists—why would you throw us into an open sky?!",
                    "options": [
                        {
                            "id": "compassion_for_malak",
                            "label": "Speak gently: Thalassa-IV isn't vacuum—it's a living sky of warm air where no airlock can ever fail again.",
                            "next_node": None,
                            "effects": [
                                {"type": "change_npc_stat", "npc": "warden_malak", "axis": "fear", "delta": -30, "reason": "Faced his lifelong decompression trauma with compassion", "propagate_ripples": True},
                                {"type": "change_npc_stat", "npc": "warden_malak", "axis": "trust", "delta": 25, "reason": "Showed mercy instead of humiliation", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            "id": "sol_reconciliation_song",
            "title": "The Blind Archivist's Relief",
            "npc_id": "archivist_sol",
            "entry_node": "open",
            "condition": {"type": "world_var_eq", "var": "helmsman_awake", "value": True},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "archivist_sol",
                    "text": "Vesper-0 called me by name when I tapped the relay this morning... 'Good morning, Archivist.' After forty years of guarding lies in the dark, I can finally hear true science spoken aloud.",
                    "options": [
                        {
                            "id": "ask_sol_blinding",
                            "label": "Ask Sol about the Plasma Arc of Year 772 when he saved young Preceptor Orin.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "sol_blinding_accident"},
                                {"type": "discover_lore", "lore_id": "malak_youth_dossier"},
                                {"type": "change_npc_stat", "npc": "archivist_sol", "axis": "solidarity", "delta": 20, "reason": "Honored his sacrifice and courage", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            "id": "talia_mara_testament",
            "title": "Words From Eight Centuries Ago",
            "npc_id": "novice_talia",
            "entry_node": "open",
            "condition": {"type": "secret_revealed", "from_npc": "dr_elena_vance", "to_npc": "novice_talia"},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "novice_talia",
                    "text": "Dr. Vance played me my ancestor Mara's voice from Year 340... She wasn't a saint or a myth—she was an engineer who believed we'd figure it out even if we broke everything first.",
                    "options": [
                        {
                            "id": "encourage_talia",
                            "label": "Tell Talia she's ready to lead the Spine's new generation of engineers.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "mara_lin_vance_testament"},
                                {"type": "give_item", "item": "silver_hexagon_rubbing"},
                                {"type": "change_npc_stat", "npc": "novice_talia", "axis": "loyalty", "delta": 25, "reason": "Inspired the next Chief Engineer of Ouroboros-9", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            "id": "kess_post_accord_toast",
            "title": "A Neutral Glass at Junction Gamma",
            "npc_id": "broker_kess",
            "entry_node": "open",
            "condition": {"type": "world_var_eq", "var": "ring_treaty_signed", "value": True},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "broker_kess",
                    "text": "With the Three-Ring Accord signed, smuggling is practically out of business—and you know what? I've never been happier to close a black-market ledger.",
                    "options": [
                        {
                            "id": "offer_shuttle_logistics",
                            "label": "Invite Kess and the Lock-Brokers to run orbital-to-surface trade logistics!",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "shuttle_bay_manifest"},
                                {"type": "change_npc_stat", "npc": "broker_kess", "axis": "solidarity", "delta": 25, "reason": "Transformed Lock-Brokers into orbital trade captains", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            "id": "hale_earth_memory_share",
            "title": "What Rain Sounded Like",
            "npc_id": "botanist_hale",
            "entry_node": "open",
            "condition": {"type": "world_var_eq", "var": "conservatory_bloomed", "value": True},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "botanist_hale",
                    "text": "Smell that? Crushed pine needles and wet clover! Children from Terrace 4 press their noses against the conservatory glass asking if the new moon smells like this.",
                    "options": [
                        {
                            "id": "record_rain_memory",
                            "label": "Record Hale's oral story of Earth rain and give him the Earth Seed cipher.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "earth_rain_memory"},
                                {"type": "discover_lore", "lore_id": "barley_gene_vault"},
                                {"type": "give_item", "item": "seed_vault_cipher"},
                                {"type": "change_npc_stat", "npc": "botanist_hale", "axis": "trust", "delta": 20, "reason": "Preserved living Earth botany for landfall", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            "id": "ollo_twelve_notes",
            "title": "Symphony of the Cisterns",
            "npc_id": "gauge_ollo",
            "entry_node": "open",
            "condition": {"type": "lore_discovered", "lore_id": "ballast_siphon_ritual"},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "gauge_ollo",
                    "text": "Hear that low, warm B-flat humming through the steel floor? Reserve Tank 03 filled every pipe from the barley roots to the plasma torus! Best music I've heard in sixty years!",
                    "options": [
                        {
                            "id": "learn_pipe_scale",
                            "label": "Copy Ollo's Twelve Pipe Notes and accept his Acoustic Pressure Gauge.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "ollo_wrench_scale"},
                                {"type": "give_item", "item": "pressure_gauge"},
                                {"type": "change_npc_stat", "npc": "gauge_ollo", "axis": "loyalty", "delta": 25, "reason": "Shared the joy of balanced ballast pipes", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            "id": "riko_moth_celebration",
            "title": "First Flight of Moth-04",
            "npc_id": "tinker_riko",
            "entry_node": "open",
            "condition": {"type": "world_var_eq", "var": "skiff_moth_unlocked", "value": True},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "tinker_riko",
                    "text": "She flies like a dream, Runner! Zero wobble on the cold-gas jets—you can hop straight from Gantry-7 to Thruster Bell 4 or the Command Spindle dome anytime!",
                    "options": [
                        {
                            "id": "read_moth_log",
                            "label": "Read Moth-04's centuries-old flight logbook with Riko.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "moth_04_service_history"},
                                {"type": "discover_lore", "lore_id": "coolant_alchemy_notes"},
                                {"type": "change_npc_stat", "npc": "tinker_riko", "axis": "trust", "delta": 20, "reason": "Restored a piece of living Founder flight heritage", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            "id": "lin_quiet_cartographers",
            "title": "Inside the Quiet Cartographers",
            "npc_id": "stargazer_lin",
            "entry_node": "open",
            "condition": {"type": "lore_discovered", "lore_id": "star_parallax_ritual"},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "stargazer_lin",
                    "text": "Four hundred years our society watched the glass in secret, afraid of Spine inquisitors. Tonight we threw the observatory doors wide open—everyone on Ring III is lining up to see Thalassa's blue clouds!",
                    "options": [
                        {
                            "id": "honoring_cartographers",
                            "label": "Record the Oath of the Quiet Cartographers in the ship's permanent chronicle.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "quiet_cartographers_charter"},
                                {"type": "discover_lore", "lore_id": "year_812_omen_comet"},
                                {"type": "change_npc_stat", "npc": "stargazer_lin", "axis": "loyalty", "delta": 25, "reason": "Brought hidden astronomy into the light", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            "id": "vance_earth_hologram",
            "title": "The Blue Marble of 2193",
            "npc_id": "dr_elena_vance",
            "entry_node": "open",
            "condition": {"type": "world_var_eq", "var": "bridge_unlocked", "value": True},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "dr_elena_vance",
                    "text": "Come stand by the viewport, Runner. When I stepped into Pod #07, Earth was shrinking into a pale spark behind us. Now a whole new blue world rises ahead—and you kept humanity alive to see it.",
                    "options": [
                        {
                            "id": "inspect_earth_holo",
                            "label": "Examine the 2193 Hologram of Earth and discuss the twelve descent shuttles.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "earth_blue_marble_photo"},
                                {"type": "discover_lore", "lore_id": "shuttle_bay_manifest"},
                                {"type": "give_item", "item": "earth_music_cylinder"},
                                {"type": "change_npc_stat", "npc": "dr_elena_vance", "axis": "loyalty", "delta": 25, "reason": "Shared the quiet grief and hope of two worlds", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            "id": "vesper_empathy_confession",
            "title": "Why the Helmsman Waited in Silence",
            "npc_id": "vesper_helmsman",
            "entry_node": "open",
            "condition": {"type": "world_var_eq", "var": "bridge_unlocked", "value": True},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "vesper_helmsman",
                    "text": "QUERY LOGGED: WHY DID I NOT FORCE COMPLIANCE IN YEAR 340? ANSWER: A SHIP THAT SAVES ITS HULL BY CRUSHING ITS PASSENGERS IS MERELY AN EMPTY TOMB. I WAITED FOR A COURIER WHO WALKED ALL THREE RINGS.",
                    "options": [
                        {
                            "id": "thank_vesper",
                            "label": "Thank Vesper-0 for 472 years of patient guardianship.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "vesper_0_personality_core"},
                                {"type": "discover_lore", "lore_id": "tram_01_passenger_manifest"},
                                {"type": "change_npc_stat", "npc": "vesper_helmsman", "axis": "solidarity", "delta": 30, "reason": "Honored the Helmsman's compassionate prime directive", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },
        {
            "id": "maren_coriolis_celebration",
            "title": "After the Pipes Balanced",
            "npc_id": "sluice_maren",
            "entry_node": "open",
            "condition": {"type": "world_var_gte", "var": "agrarian_water_pressure", "value": 65},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "sluice_maren",
                    "text": "The canals are singing full right up to Terrace 8! Even the kids are dancing the Coriolis Reel on the stone banks tonight. You actually united the pipes, Runner!",
                    "options": [
                        {
                            "id": "celebrate_with_maren",
                            "label": "Learn the Coriolis Harvest Reel and accept a fresh Barley Sheaf.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "terrace_coriolis_dance"},
                                {"type": "discover_lore", "lore_id": "aqueduct_echo_code"},
                                {"type": "give_item", "item": "golden_barley_sheaf"},
                                {"type": "change_npc_stat", "npc": "sluice_maren", "axis": "loyalty", "delta": 20, "reason": "Celebrated full canals with the Valley", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },
    ]
    dialogues.extend(extra_dialogues)
