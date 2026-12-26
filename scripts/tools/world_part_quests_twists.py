"""World Ripple Rules, 12 Hidden Lore Silent Triggers, 6 Dormant Plot Twists, and 38+ Storylets."""


def build_world_state() -> dict:
    return {
        "ripple_rules": [
            # 1. Preserved signature thermal ripple
            {
                "id": "reactor_overheat_ripple",
                "description": "Fusion Spine thermal load exceeds 65 -> coolant alarms chime across the Monastery 1 day later!",
                "when": {"type": "int_gte", "var": "reactor_heat", "value": 65},
                "delay_days": 1,
                "one_shot": True,
                "mutations": [
                    {"type": "add_int", "var": "agrarian_water_pressure", "delta": -15},
                    {"type": "add_int", "var": "air_recycler_purity", "delta": -8},
                ],
                "faction_social_effects": [
                    {"faction_id": "spine_monks", "axis": "fear", "delta": 20, "reason": "Thermal spike frightened the Spine novices"}
                ],
            },
            # 2. Valley Drought Cascade
            {
                "id": "valley_drought_ripple",
                "description": "Valley irrigation pressure falls below 35 -> upper barley terraces wilt and Drop-Shafts groan 1 day later!",
                "when": {"type": "int_lte", "var": "agrarian_water_pressure", "value": 34},
                "delay_days": 1,
                "one_shot": True,
                "mutations": [
                    {"type": "add_int", "var": "valley_harvest_yield", "delta": -20}
                ],
                "faction_social_effects": [
                    {"faction_id": "valley_yeomen", "axis": "fear", "delta": 18, "reason": "Drying canals threatened the barley harvest"},
                    {"faction_id": "valley_yeomen", "axis": "solidarity", "delta": -12, "reason": "Water rationing strained terrace unity"},
                ],
            },
            # 3. Conservatory Ecological Revival
            {
                "id": "conservatory_bloom_ripple",
                "description": "The thawed Shattered Conservatory seeds oxygen-rich Earth clover across Ring I 2 days later!",
                "when": {"type": "eq", "var": "conservatory_bloomed", "value": True},
                "delay_days": 2,
                "one_shot": True,
                "mutations": [
                    {"type": "add_int", "var": "valley_harvest_yield", "delta": 25},
                    {"type": "add_int", "var": "air_recycler_purity", "delta": 16},
                ],
                "faction_social_effects": [
                    {"faction_id": "valley_yeomen", "axis": "solidarity", "delta": 20, "reason": "Ancient Earth flora bloomed across the terraces"},
                    {"faction_id": "valley_yeomen", "axis": "fear", "delta": -15, "reason": "Abundant green shoots calmed famine dread"},
                ],
            },
            # 4. Founder Tram 01 Awakens Cross-Ring Mobility
            {
                "id": "tram_awakening_ripple",
                "description": "Word of Founder Tram 01 gliding behind the granary spreads across all decks, advancing Ouroboros-9 into the Awakening Era!",
                "when": {"type": "eq", "var": "founder_tram_unlocked", "value": True},
                "delay_days": 1,
                "one_shot": True,
                "mutations": [
                    {"type": "set", "var": "world_era", "value": "awakening"}
                ],
                "faction_social_effects": [
                    {"faction_id": "lock_brokers", "axis": "trust", "delta": 15, "reason": "Unlocked ancient maglev transit between rings"},
                    {"faction_id": "spine_monks", "axis": "tech_literacy", "delta": 15, "reason": "Founder rails challenged static liturgy"},
                ],
            },
            # 5. Year 340 Schism Cover-Up Exposed
            {
                "id": "schism_revelation_ripple",
                "description": "Magister Kael's Year 340 confession echoes through the ventilation shafts -> orthodox Spine dogma fractures 1 day later!",
                "when": {"type": "eq", "var": "schism_truth_public", "value": True},
                "delay_days": 1,
                "one_shot": True,
                "mutations": [
                    {"type": "add_int", "var": "story_act", "delta": 1}
                ],
                "faction_social_effects": [
                    {"faction_id": "valley_yeomen", "axis": "solidarity", "delta": 20, "reason": "Four centuries of false blame lifted from the Valley"},
                    {"faction_id": "spine_monks", "axis": "tech_literacy", "delta": 20, "reason": "Novices demanded honest technical records"},
                ],
            },
            # 6. Vesper-0 Helmsman Awakens
            {
                "id": "helmsman_diagnostic_ripple",
                "description": "Vesper-0 automatically balances atmospheric scrubbers and thermal shunts across Ouroboros-9!",
                "when": {"type": "eq", "var": "helmsman_awake", "value": True},
                "delay_days": 1,
                "one_shot": True,
                "mutations": [
                    {"type": "add_int", "var": "air_recycler_purity", "delta": 15},
                    {"type": "add_int", "var": "reactor_heat", "delta": -10},
                ],
                "faction_social_effects": [
                    {"faction_id": "archive_remnant", "axis": "loyalty", "delta": 25, "reason": "Restored the ship's dormant Helmsman AI"}
                ],
            },
            # 7. Thruster Bell 4 Stabilized -> Braking Accelerates Smoothly
            {
                "id": "thruster_stabilized_ripple",
                "description": "With Thruster Bell 4 dampened, deceleration burns surge smoothly without hull shear!",
                "when": {"type": "eq", "var": "thruster_4_stabilized", "value": True},
                "delay_days": 1,
                "one_shot": True,
                "mutations": [
                    {"type": "add_int", "var": "braking_progress", "delta": 25},
                    {"type": "add_int", "var": "hull_integrity", "delta": 12},
                    {"type": "set", "var": "world_era", "value": "orbital_capture"},
                ],
                "faction_social_effects": [
                    {"faction_id": "hull_scavengers", "axis": "loyalty", "delta": 20, "reason": "Silenced the deadly flutter of the Fourth Bell"}
                ],
            },
            # 8. Hull Integrity Breach Warning
            {
                "id": "hull_breach_ripple",
                "description": "Outer Hull integrity falls below 50 -> micrometeorite alarms wail across Gantry-7 1 day later!",
                "when": {"type": "int_lte", "var": "hull_integrity", "value": 49},
                "delay_days": 1,
                "one_shot": True,
                "mutations": [
                    {"type": "add_int", "var": "air_recycler_purity", "delta": -15}
                ],
                "faction_social_effects": [
                    {"faction_id": "hull_scavengers", "axis": "fear", "delta": 20, "reason": "Hull micro-fractures endangered Gantry-7"}
                ],
            },
            # 9. Heavy Braking Turbulence
            {
                "id": "braking_turbulence_ripple",
                "description": "Orbital braking passes 60% -> deep structural tremors ripple across all three rings as Thalassa-IV fills the viewports!",
                "when": {"type": "int_gte", "var": "braking_progress", "value": 60},
                "delay_days": 1,
                "one_shot": True,
                "mutations": [
                    {"type": "add_int", "var": "days_to_orbital_capture", "delta": -18},
                    {"type": "set", "var": "world_era", "value": "turbulence"},
                ],
                "faction_social_effects": [
                    {"faction_id": "valley_yeomen", "axis": "fear", "delta": 10, "reason": "Deceleration tremors shook the barley terraces"},
                    {"faction_id": "hull_scavengers", "axis": "solidarity", "delta": 15, "reason": "Clans rallied together during heavy delta-V burn"},
                ],
            },
            # 10. Thalassa-IV Surface Signal Broadcast
            {
                "id": "thalassa_signal_ripple",
                "description": "Recordings of the living human greeting from Thalassa-IV sweep every ring, igniting hope across Ouroboros-9!",
                "when": {"type": "eq", "var": "thalassa_signal_confirmed", "value": True},
                "delay_days": 1,
                "one_shot": True,
                "mutations": [
                    {"type": "add_int", "var": "braking_progress", "delta": 15}
                ],
                "faction_social_effects": [
                    {"faction_id": "valley_yeomen", "axis": "solidarity", "delta": 20, "reason": "Heard living voices calling from Thalassa-IV"},
                    {"faction_id": "hull_scavengers", "axis": "trust", "delta": 20, "reason": "Confirmed Ariadne-0's surface beacons are alive"},
                ],
            },
            # 11. Three-Ring Accord Ratified
            {
                "id": "three_ring_accord_ripple",
                "description": "The Three-Ring Accord opens shared coolant, air, and barley reserves across all decks!",
                "when": {"type": "eq", "var": "ring_treaty_signed", "value": True},
                "delay_days": 1,
                "one_shot": True,
                "mutations": [
                    {"type": "add_int", "var": "agrarian_water_pressure", "delta": 15},
                    {"type": "add_int", "var": "hull_integrity", "delta": 10},
                    {"type": "add_int", "var": "air_recycler_purity", "delta": 15},
                    {"type": "set", "var": "world_era", "value": "landfall"},
                ],
                "faction_social_effects": [
                    {"faction_id": "valley_yeomen", "axis": "loyalty", "delta": 20, "reason": "Ratified the Three-Ring Accord"},
                    {"faction_id": "spine_monks", "axis": "solidarity", "delta": 20, "reason": "Opened the Spine in brotherhood"},
                    {"faction_id": "hull_scavengers", "axis": "solidarity", "delta": 20, "reason": "Secured zero-G clan rights in the Accord"},
                ],
            },
            # 12. EVA Skiff Moth-04 Flight Surge
            {
                "id": "skiff_operational_ripple",
                "description": "With Moth-04 patrolling the outer shields, salvage crews rapidly patch micrometeorite pitting!",
                "when": {"type": "eq", "var": "skiff_moth_unlocked", "value": True},
                "delay_days": 1,
                "one_shot": True,
                "mutations": [
                    {"type": "add_int", "var": "hull_integrity", "delta": 12}
                ],
                "faction_social_effects": [
                    {"faction_id": "hull_scavengers", "axis": "trust", "delta": 15, "reason": "Restored outer-hull tug capability"}
                ],
            },
        ]
    }


def build_silent_triggers() -> list:
    return [
        # 1. Signature Trigger — Preserved exact mechanics for tests!
        {
            "id": "silent_founder_tram",
            "title": "Blackout Calibration: Tram 01",
            "lore_node_id": "founder_tram_protocol",
            "ordered": False,
            "steps": [
                {
                    "verb": "KILL_SUNLAMP",
                    "target": "sunlamp_3",
                    "item": "breaker_wrench",
                    "location": "agrarian_valley_ring",
                    "time_slot": "dusk_calibration",
                }
            ],
            "intentional_narration": "Matching the faded hull placard, you cut Valley Sunlamp #3 during Dusk Calibration. Behind the granary sacks, an eight-hundred-year-old bulkhead hisses open—Founder Tram 01 glides to a halt with its cabin lights glowing!",
            "accidental_narration": "As your wrench trips Sunlamp #3 right as dusk falls, the granary wall behind you groans—ancient white alloy doors part to reveal a spotless Founder-era railcar waiting silently on glowing rails!",
            "effects": [
                {"type": "set_world_var", "var": "founder_tram_unlocked", "value": True},
                {"type": "discover_lore", "lore_id": "founder_tram_protocol"},
                {"type": "discover_lore", "lore_id": "deceleration_telemetry_chip"},
                {"type": "give_item", "item": "tram_01_master_fob"},
                {"type": "set_quest_state", "quest": "bridge_of_the_founders", "state": "active"},
                {"type": "add_journal_entry", "entry": "Hidden Protocol Awakened: Founder Maintenance Tram 01 is now online!"},
            ],
        },
        # 2. The Forgotten Conservatory Bloom
        {
            "id": "silent_seed_vault_thaw",
            "title": "The Forgotten Conservatory Bloom",
            "lore_node_id": "conservatory_bloom_ritual",
            "ordered": False,
            "steps": [
                {
                    "verb": "ALIGN_PRISM",
                    "target": "conservatory_skylight",
                    "item": "sunlamp_prism_lens",
                    "location": "shattered_conservatory",
                    "time_slot": "sun_cycle_on",
                }
            ],
            "intentional_narration": "Following Botanist Hale's nursery rhyme, you seat the Sunlamp Prism Lens into the skylight right as Sun-Cycle On peaks. Prismatic amber floods the frost-beds—eight-hundred-year-old Earth clover and pine unfurl before your eyes!",
            "accidental_narration": "As you wedge the cut prism into the cracked skylight at dawn, rainbows lance through the frozen dome! Frost evaporates in fragrant mist and forgotten Earth seedlings erupt across the soil!",
            "effects": [
                {"type": "set_world_var", "var": "conservatory_bloomed", "value": True},
                {"type": "add_world_var_int", "var": "valley_harvest_yield", "delta": 20},
                {"type": "discover_lore", "lore_id": "conservatory_bloom_ritual"},
                {"type": "discover_lore", "lore_id": "earth_seed_manifest"},
                {"type": "set_quest_state", "quest": "conservatory_revival", "state": "completed"},
                {"type": "add_journal_entry", "entry": "Hidden Protocol Awakened: The Shattered Conservatory is blooming with Earth flora!"},
            ],
        },
        # 3. Echoes of Vesper-0
        {
            "id": "silent_helmsman_handshake",
            "title": "Echoes of Vesper-0",
            "lore_node_id": "helmsman_handshake_ritual",
            "ordered": False,
            "steps": [
                {
                    "verb": "TUNE_RELAY",
                    "target": "scriptorium_relay",
                    "item": "harmonic_tuning_fork",
                    "location": "scriptorium_of_schematics",
                    "time_slot": "night_dim",
                }
            ],
            "intentional_narration": "Recalling the Illuminated Folio of the Tuning Pitch, you strike the 440 Hz fork against the Scriptorium relay in the hush of Night Dim. Green phosphor blooms across dusty glass: 'VESPER-0 ONLINE. WELCOME BACK, COURIER.'",
            "accidental_narration": "The pure metallic ring of your tuning fork against the silent copper cabinet triggers a cascade of emerald lights—an impossibly calm ancient voice greets you from four centuries of sleep!",
            "effects": [
                {"type": "set_world_var", "var": "helmsman_awake", "value": True},
                {"type": "discover_lore", "lore_id": "helmsman_handshake_ritual"},
                {"type": "discover_lore", "lore_id": "truth_vesper_ai"},
                {"type": "give_item", "item": "helmsman_voice_core"},
                {"type": "set_quest_state", "quest": "awaken_vesper_helmsman", "state": "completed"},
                {"type": "add_journal_entry", "entry": "Hidden Protocol Awakened: Shipboard AI Vesper-0 (The Helmsman) is awake!"},
            ],
        },
        # 4. The Third Sluice Canticle (Submerged Reserve)
        {
            "id": "silent_ballast_siphon",
            "title": "The Third Sluice Canticle",
            "lore_node_id": "ballast_siphon_ritual",
            "ordered": False,
            "steps": [
                {
                    "verb": "REROUTE_VALVE",
                    "target": "ballast_valve_c9",
                    "item": "valve_torque_key",
                    "location": "hydro_ballast_cisterns",
                    "time_slot": "mid_shift",
                }
            ],
            "intentional_narration": "Just as the bargemen's Third Sluice Canticle promised, turning Valve C-9 during Mid-Shift breaks an eight-century hydrostatic seal—crystal Founder reserve water thunders into the Valley and Spine mains!",
            "accidental_narration": "Your torque key cracks centuries of mineral crust on Valve C-9 at Mid-Shift! A hidden subterranean chamber roars open, sending fresh, cold ballast water surging across every ring gauge!",
            "effects": [
                {"type": "add_world_var_int", "var": "agrarian_water_pressure", "delta": 30},
                {"type": "add_world_var_int", "var": "reactor_heat", "delta": -15},
                {"type": "discover_lore", "lore_id": "ballast_siphon_ritual"},
                {"type": "discover_lore", "lore_id": "truth_ballast_physics"},
                {"type": "set_quest_state", "quest": "submerged_reserve_opened", "state": "completed"},
                {"type": "add_journal_entry", "entry": "Hidden Protocol Awakened: Reserve Tank 03 unlocked behind Valve C-9!"},
            ],
        },
        # 5. The Unbound Reliquary (Dr. Elena Vance)
        {
            "id": "silent_cryo_saint_awakening",
            "title": "The Unbound Reliquary",
            "lore_node_id": "cryo_awakening_ritual",
            "ordered": False,
            "steps": [
                {
                    "verb": "DEFROST_CRYO",
                    "target": "cryo_pod_07",
                    "item": "cryo_defrost_key",
                    "location": "cryo_reliquary",
                    "time_slot": "dusk_calibration",
                }
            ],
            "intentional_narration": "Following the altar thaw manual during Dusk Calibration thermal bleed, you unlock Pod #07. Frost fractures into silver mist as Dr. Elena Vance—born on Earth in 2161—steps into the living world!",
            "accidental_narration": "The key turns cleanly in Pod #07's amber slot at dusk! Steam hisses across the sacred tiles, the glass lid rises, and a 'Sleeping Saint' gasps awake, asking how close you are to Vespera!",
            "effects": [
                {"type": "set_world_var", "var": "cryo_saint_awake", "value": True},
                {"type": "discover_lore", "lore_id": "cryo_awakening_ritual"},
                {"type": "discover_lore", "lore_id": "truth_cryo_specialists"},
                {"type": "set_quest_state", "quest": "founder_from_the_frost", "state": "active"},
                {"type": "add_journal_entry", "entry": "Hidden Protocol Awakened: Dr. Elena Vance (Pod #07) has awakened from 812-year stasis!"},
            ],
        },
        # 6. Proof of Parallax
        {
            "id": "silent_star_parallax_proof",
            "title": "Proof of Parallax",
            "lore_node_id": "star_parallax_ritual",
            "ordered": False,
            "steps": [
                {
                    "verb": "CHART_PARALLAX",
                    "target": "star_dome_aperture",
                    "item": "vesper_star_chart",
                    "location": "star_glass_observatory",
                    "time_slot": "night_dim",
                }
            ],
            "intentional_narration": "Holding the etched Vesper Star Chart to the quartz aperture during Night Dim, the 800-year-old hairline locks dead-center onto a glowing blue-green ocean moon—irrefutable proof of Thalassa-IV!",
            "accidental_narration": "In the dark hush of Night Dim, the quartz plate aligns with the dome's brightest blue star—suddenly resolving white cloud bands and sparkling ocean arcs right before your eyes!",
            "effects": [
                {"type": "discover_lore", "lore_id": "star_parallax_ritual"},
                {"type": "discover_lore", "lore_id": "truth_thalassa_approach"},
                {"type": "add_world_var_int", "var": "braking_progress", "delta": 10},
                {"type": "set_quest_state", "quest": "proof_of_living_world", "state": "completed"},
                {"type": "add_journal_entry", "entry": "Hidden Protocol Awakened: Optical parallax confirms Thalassa-IV is an ocean moon!"},
            ],
        },
        # 7. Awakening EVA Skiff Moth-04
        {
            "id": "silent_skiff_moth_launch",
            "title": "Awakening Moth-04",
            "lore_node_id": "skiff_launch_ritual",
            "ordered": False,
            "steps": [
                {
                    "verb": "IGNITE_SKIFF",
                    "target": "gantry_bay_4",
                    "item": "skiff_ignition_cell",
                    "location": "gantry_tether_bazaar",
                    "time_slot": "mid_shift",
                }
            ],
            "intentional_narration": "Matching the Bay 4 wiring tag at Mid-Shift peak voltage, you seat the charged ignition cell. Cold-gas jets cough frost across Gantry-7—EVA Attitude Skiff Moth-04 is ready for flight!",
            "accidental_narration": "Slotting the heavy power cell into Bay 4 during Mid-Shift wakes a century-dead micro-thruster tug—Moth-04 lifts smoothly off its magnetic cradle with green flight strobes blinking!",
            "effects": [
                {"type": "set_world_var", "var": "skiff_moth_unlocked", "value": True},
                {"type": "discover_lore", "lore_id": "skiff_launch_ritual"},
                {"type": "set_quest_state", "quest": "moth_04_flight_ready", "state": "completed"},
                {"type": "add_journal_entry", "entry": "Hidden Protocol Awakened: EVA Attitude Skiff Moth-04 is operational for outer-hull transit!"},
            ],
        },
        # 8. The Truth of Year 340
        {
            "id": "silent_schism_blackbox_decode",
            "title": "The Truth of Year 340",
            "lore_node_id": "schism_blackbox_ritual",
            "ordered": False,
            "steps": [
                {
                    "verb": "SPLICE_BLACKBOX",
                    "target": "ossuary_blackbox_port",
                    "item": "insulated_splicer",
                    "location": "coolant_ossuary",
                    "time_slot": "night_dim",
                }
            ],
            "extra_condition": {"type": "has_item", "item": "schism_blackbox"},
            "intentional_narration": "Following the dying technician's graffiti at Night Dim, you splice the Year 340 Blackbox into the Ossuary pipe-bus. Magister Kael's terrified cover-up confession resonates through every vent in the Spine!",
            "accidental_narration": "Your splicer bridges a buried copper terminal in the dark Ossuary—suddenly a 470-year-old voice shrieks out of the coolant mains, confessing that the Spine faked Valley sabotage during a solar flare!",
            "effects": [
                {"type": "set_world_var", "var": "schism_truth_public", "value": True},
                {"type": "discover_lore", "lore_id": "schism_blackbox_ritual"},
                {"type": "discover_lore", "lore_id": "truth_year_340_schism"},
                {"type": "set_quest_state", "quest": "ghosts_of_year_340", "state": "completed"},
                {"type": "add_journal_entry", "entry": "Hidden Protocol Awakened: The Year 340 Schism cover-up has been broadcast!"},
            ],
        },
        # 9. Singing the Fourth Bell
        {
            "id": "silent_thruster_resonance_override",
            "title": "Singing the Fourth Bell",
            "lore_node_id": "thruster_override_ritual",
            "ordered": False,
            "steps": [
                {
                    "verb": "DAMPEN_THRUSTER",
                    "target": "thruster_bell_4",
                    "item": "coolant_shunt_regulator",
                    "location": "thruster_bell_array",
                    "time_slot": "dusk_calibration",
                }
            ],
            "intentional_narration": "Just as the Bell 4 placard and Talia's Illuminated Psalm instructed, clamping the Coolant Shunt Regulator during Dusk Calibration kills the 14.2 Hz flutter—the raging Fourth Bell sings pure and steady!",
            "accidental_narration": "Bracing against the dusk braking tremor, you clamp the ceramic coil onto Thruster Bell 4—instantly the violent metal shudder smooths into a warm, triumphant hum across the outer hull!",
            "effects": [
                {"type": "set_world_var", "var": "thruster_4_stabilized", "value": True},
                {"type": "discover_lore", "lore_id": "thruster_override_ritual"},
                {"type": "discover_lore", "lore_id": "truth_thruster_harmonics"},
                {"type": "set_quest_state", "quest": "stop_fourth_bell_sabotage", "state": "completed"},
                {"type": "add_journal_entry", "entry": "Hidden Protocol Awakened: Thruster Bell 4 harmonic shear eliminated!"},
            ],
        },
        # 10. The Lock-Broker's Ghost Manifest
        {
            "id": "silent_smuggler_ghost_manifest",
            "title": "The Lock-Broker's Ghost Manifest",
            "lore_node_id": "smuggler_manifest_ritual",
            "ordered": False,
            "steps": [
                {
                    "verb": "UNLOCK_VAULT",
                    "target": "gamma_vault_panel",
                    "item": "broken_chronometer",
                    "location": "bulkhead_junction_gamma",
                    "time_slot": "night_dim",
                }
            ],
            "intentional_narration": "Solving Junction Gamma's chalked chime riddle at Night Dim, you press the stopped pocket-watch into the brass seam. A secret compartment slides open, revealing Kess's hidden relief invoices keeping Yeoman Bren's terraces alive!",
            "accidental_narration": "The brass bevel of your broken watch catches a hidden magnetic latch in Junction Gamma's quiet night corridor—spilling secret smuggling tallies signed by Yeoman Bren and Broker Kess!",
            "effects": [
                {"type": "discover_lore", "lore_id": "smuggler_manifest_ritual"},
                {"type": "discover_lore", "lore_id": "lock_broker_code"},
                {"type": "set_quest_state", "quest": "ghost_manifest_mystery", "state": "completed"},
                {"type": "add_journal_entry", "entry": "Hidden Protocol Awakened: Discovered Kess & Bren's secret relief ledger!"},
            ],
        },
        # 11. Calling Down to Thalassa
        {
            "id": "silent_orbital_beacon_ping",
            "title": "Calling Down to Thalassa",
            "lore_node_id": "orbital_beacon_ritual",
            "ordered": False,
            "steps": [
                {
                    "verb": "BROADCAST_BEACON",
                    "target": "hull_comm_mast",
                    "item": "radio_beacon_transponder",
                    "location": "outer_hull_catwalk",
                    "time_slot": "sun_cycle_on",
                }
            ],
            "intentional_narration": "Tuning the transponder to 1420.4 MHz at Sun-Cycle On line-of-sight, you cast a ping toward Thalassa-IV. Eighteen seconds later, a warm living voice answers across the void: 'Ouroboros-9, landing beacons lit on Archipelago Prime!'",
            "accidental_narration": "Testing your salvaged transponder on the sunlit hull mast sends a sharp carrier beam into deep space—and impossibly, a living human voice crackles back from the blue ocean moon ahead!",
            "effects": [
                {"type": "set_world_var", "var": "thalassa_signal_confirmed", "value": True},
                {"type": "discover_lore", "lore_id": "orbital_beacon_ritual"},
                {"type": "discover_lore", "lore_id": "truth_ariadne_survivors"},
                {"type": "set_quest_state", "quest": "voices_from_thalassa", "state": "completed"},
                {"type": "add_journal_entry", "entry": "Hidden Protocol Awakened: Living human radio contact established with Thalassa-IV!"},
            ],
        },
        # 12. The Founder's Keyhole (Bridge Authority)
        {
            "id": "silent_bridge_override",
            "title": "The Founder's Keyhole",
            "lore_node_id": "bridge_override_protocol",
            "ordered": False,
            "steps": [
                {
                    "verb": "OVERRIDE_BRIDGE",
                    "target": "spindle_helm_console",
                    "item": "helmsman_voice_core",
                    "location": "command_spindle_bridge",
                    "time_slot": None,
                }
            ],
            "extra_condition": {"type": "world_var_eq", "var": "founder_tram_unlocked", "value": True},
            "intentional_narration": "Following the Command Spindle Captain's card, you seat the Helmsman Voice Core into the zero-G helm console. Holographic orbital arcs bloom across the dome as full authority over Ouroboros-9 transfers to you!",
            "accidental_narration": "As you slot the humming voice core into the silent central pedestal on Command Spindle Alpha, the entire 22nd-century bridge awakens in sapphire light—handing you the destiny of all three rings!",
            "effects": [
                {"type": "set_world_var", "var": "bridge_unlocked", "value": True},
                {"type": "set_world_var", "var": "story_act", "value": 6},
                {"type": "discover_lore", "lore_id": "bridge_override_protocol"},
                {"type": "set_quest_state", "quest": "bridge_of_the_founders", "state": "completed"},
                {"type": "set_quest_state", "quest": "choose_the_landing", "state": "active"},
                {"type": "add_journal_entry", "entry": "Hidden Protocol Awakened: Full manual helm authority unlocked on Command Spindle Alpha!"},
            ],
        },
    ]


def build_plot_twists() -> list:
    return [
        # 1. Preserved Signature Plot Twist
        {
            "id": "twist_braking_pact",
            "title": "Landfall After Eight Centuries",
            "secret_from_npc": "preceptor_orin",
            "secret_to_npc": "hull_queen_nyx",
            "condition": {
                "type": "any",
                "conditions": [
                    {"type": "lore_discovered", "lore_id": "truth_deliberate_braking"},
                    {"type": "world_var_eq", "var": "founder_tram_unlocked", "value": True},
                    {"type": "world_var_gte", "var": "reactor_heat", "value": 65},
                ],
            },
            "reveal_narration": "A blue-green horizon fills the Outer Hull viewport! Preceptor Orin and Scavenger Queen Nyx were never enemies—they have been secretly braking Ouroboros-9 together for thirty years to bring all three rings home to a new world.",
            "effects": [
                {"type": "set_quest_state", "quest": "choose_the_landing", "state": "active"},
                {"type": "change_npc_stat", "npc": "hull_queen_nyx", "axis": "solidarity", "delta": 40, "reason": "Shared the truth of landfall", "propagate_ripples": False},
            ],
        },
        # 2. The Schism Cover-Up (Sol -> Orin)
        {
            "id": "twist_schism_coverup",
            "title": "The Mentor's Buried Confession",
            "secret_from_npc": "archivist_sol",
            "secret_to_npc": "preceptor_orin",
            "condition": {
                "type": "any",
                "conditions": [
                    {"type": "world_var_eq", "var": "schism_truth_public", "value": True},
                    {"type": "lore_discovered", "lore_id": "truth_year_340_schism"},
                ],
            },
            "reveal_narration": "Blind Archivist Sol bows his head beside the cooling pipes: he was Preceptor Orin's mentor, and forty years ago he hid the Year 340 flare blackbox to prevent the Order from tearing itself apart—leaving the Valley wrongly blamed for generations.",
            "effects": [
                {"type": "change_npc_stat", "npc": "archivist_sol", "axis": "trust", "delta": 25, "reason": "Unburdened a forty-year secret", "propagate_ripples": True},
                {"type": "add_journal_entry", "entry": "Plot Twist Revealed: Archivist Sol was Orin's mentor who buried the Year 340 Blackbox."},
            ],
        },
        # 3. Yeoman Bren's Smuggler Debt (Bren -> Kess)
        {
            "id": "twist_bren_smuggler_debt",
            "title": "Barley for Contraband Filters",
            "secret_from_npc": "yeoman_bren",
            "secret_to_npc": "broker_kess",
            "condition": {
                "type": "any",
                "conditions": [
                    {"type": "lore_discovered", "lore_id": "smuggler_manifest_ritual"},
                    {
                        "type": "all",
                        "conditions": [
                            {"type": "npc_stat_gte", "npc": "yeoman_bren", "axis": "trust", "value": 45},
                            {"type": "npc_stat_gte", "npc": "broker_kess", "axis": "trust", "value": 30},
                        ],
                    },
                ],
            },
            "reveal_narration": "The proudest opponent of the Lock-Brokers was their quietest customer: Yeoman Bren has been secretly trading his own reserve barley to Broker Kess for Spine coolant filters to save his daughter's terrace from rust-blight.",
            "effects": [
                {"type": "change_npc_stat", "npc": "broker_kess", "axis": "solidarity", "delta": 25, "reason": "Proved the Lock-Brokers kept Ring I breathing", "propagate_ripples": True},
                {"type": "add_journal_entry", "entry": "Plot Twist Revealed: Yeoman Bren owes a secret relief debt to Broker Kess."},
            ],
        },
        # 4. The Sleeper's Heir (Dr. Vance -> Novice Talia)
        {
            "id": "twist_sleeper_heir",
            "title": "The Chief Engineer's Silver Hexagon",
            "secret_from_npc": "dr_elena_vance",
            "secret_to_npc": "novice_talia",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "world_var_eq", "var": "cryo_saint_awake", "value": True},
                    {"type": "lore_discovered", "lore_id": "chief_engineer_locket_note"},
                ],
            },
            "reveal_narration": "Seeing the tarnished silver hexagon around Novice Talia's throat, Dr. Elena Vance catches her breath—it belonged to Mara Lin-Vance, Ouroboros-9's original Chief Engineer in 2194! Talia is the living heir of the ship's creator.",
            "effects": [
                {"type": "change_npc_stat", "npc": "novice_talia", "axis": "tech_literacy", "delta": 30, "reason": "Inherited Founder engineering legacy", "propagate_ripples": True},
                {"type": "add_journal_entry", "entry": "Plot Twist Revealed: Novice Talia is the direct descendant of Ouroboros-9's original Chief Engineer!"},
            ],
        },
        # 5. The Fourth Bell Sabotage Cell (Malak -> Dax)
        {
            "id": "twist_saboteur_cell",
            "title": "The Inquisitor's Plasma Cutter",
            "secret_from_npc": "warden_malak",
            "secret_to_npc": "foreman_dax",
            "condition": {
                "type": "any",
                "conditions": [
                    {"type": "world_var_eq", "var": "sabotage_exposed", "value": True},
                    {"type": "lore_discovered", "lore_id": "dax_payoff_chit"},
                ],
            },
            "reveal_narration": "Fanatical orthodoxy and zero-G terror found common cause: Warden Malak has been quietly smuggling Spine oxygen chits to Hull Foreman Dax to score the mounting struts of Thruster Bell 4 so Ouroboros-9 can never brake into orbit!",
            "effects": [
                {"type": "set_quest_state", "quest": "stop_fourth_bell_sabotage", "state": "active"},
                {"type": "change_npc_stat", "npc": "warden_malak", "axis": "fear", "delta": 25, "reason": "Conspiracy with Foreman Dax unmasked", "propagate_ripples": True},
                {"type": "add_journal_entry", "entry": "Plot Twist Revealed: Warden Malak & Foreman Dax conspired to sabotage Thruster Bell 4!"},
            ],
        },
        # 6. Voices on the Shore (Nyx -> Dr. Vance)
        {
            "id": "twist_thalassa_signal",
            "title": "We Are Not the First on Thalassa",
            "secret_from_npc": "hull_queen_nyx",
            "secret_to_npc": "dr_elena_vance",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "world_var_eq", "var": "thalassa_signal_confirmed", "value": True},
                    {"type": "world_var_eq", "var": "cryo_saint_awake", "value": True},
                ],
            },
            "reveal_narration": "Nyx replays the 1420.4 MHz return ping while Dr. Elena Vance decodes the telemetry header: the advance probe Ariadne-0 succeeded two centuries early—and descendants of its automated nursery beacons have already built welcoming lights on Thalassa-IV's islands!",
            "effects": [
                {"type": "add_world_var_int", "var": "braking_progress", "delta": 15},
                {"type": "change_npc_stat", "npc": "dr_elena_vance", "axis": "solidarity", "delta": 30, "reason": "Confirmed living human community awaits on Thalassa-IV", "propagate_ripples": True},
                {"type": "add_journal_entry", "entry": "Plot Twist Revealed: Descendants of the Ariadne-0 vanguard mission are waiting on Thalassa-IV!"},
            ],
        },
    ]


def build_storylets() -> list:
    return [
        # =====================================================================
        # ACT I — THE DYING PIPES (MAIN QUESTS)
        # =====================================================================
        {
            "id": "valve_pressure_crisis",
            "title": "Act I: The Shared Coolant Main",
            "kind": "main_quest",
            "npc_id": "yeoman_bren",
            "location_id": "agrarian_valley_ring",
            "priority": 100,
            "repeatable": False,
            "prompt": "The Valley's barley terraces are drying out while the Fusion Spine demands full coolant pressure for an unexplained burn.",
            "condition": {"type": "day_gte", "day": 1},
            "choices": [
                {
                    "id": "divert_to_valley",
                    "label": "Open the irrigation sluice for Yeoman Bren's fields (spiking Spine heat)",
                    "outcome_text": "Water cascades across the dry terraces—Bren pledges Valley solidarity as reactor temperature climbs two rings up.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "agrarian_water_pressure", "delta": 25},
                        {"type": "add_world_var_int", "var": "reactor_heat", "delta": 30},
                        {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "solidarity", "delta": 35, "reason": "Saved the Valley harvest", "propagate_ripples": True},
                        {"type": "set_world_var", "var": "story_act", "value": 2},
                        {"type": "set_quest_state", "quest": "act1_dying_pipes", "state": "completed"},
                    ],
                },
                {
                    "id": "hold_for_spine",
                    "label": "Preserve coolant pressure for Preceptor Orin's Spine Sanctum",
                    "outcome_text": "Orin bows in quiet respect for your technical discipline, opening the monastery's inner data shelves—while Valley terraces crack.",
                    "effects": [
                        {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "trust", "delta": 35, "reason": "Protected Fusion Spine stability", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "tech_literacy", "delta": 25, "reason": "Understood thermal load limits", "propagate_ripples": True},
                        {"type": "add_world_var_int", "var": "agrarian_water_pressure", "delta": -15},
                        {"type": "set_world_var", "var": "story_act", "value": 2},
                        {"type": "set_quest_state", "quest": "act1_dying_pipes", "state": "completed"},
                    ],
                },
                {
                    "id": "balance_with_ballast_knowledge",
                    "label": "[Lore] Bypass the bottleneck using Hydro-Ballast Equilibrium Laws to feed both decks!",
                    "condition": {"type": "lore_discovered", "lore_id": "truth_ballast_physics"},
                    "outcome_text": "Using Gauge-Keeper Ollo's ballast ratios, you split the siphon cleanly—cooling the Spine AND reviving the upper barley terraces!",
                    "effects": [
                        {"type": "add_world_var_int", "var": "agrarian_water_pressure", "delta": 15},
                        {"type": "add_world_var_int", "var": "reactor_heat", "delta": -5},
                        {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "solidarity", "delta": 20, "reason": "Balanced water pressure without war", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "tech_literacy", "delta": 25, "reason": "Solved a multi-ring hydraulic dilemma", "propagate_ripples": True},
                        {"type": "set_world_var", "var": "story_act", "value": 2},
                        {"type": "set_quest_state", "quest": "act1_dying_pipes", "state": "completed"},
                    ],
                },
            ],
        },

        # =====================================================================
        # ACT II — ACROSS THE LOCKS (MAIN QUESTS)
        # =====================================================================
        {
            "id": "act2_junction_standoff",
            "title": "Act II: Blockade at Junction Gamma",
            "kind": "main_quest",
            "npc_id": "broker_kess",
            "location_id": "bulkhead_junction_gamma",
            "priority": 95,
            "repeatable": False,
            "prompt": "Warden Malak's inquisitors threaten to weld Bulkhead Junction Gamma shut unless the Lock-Brokers surrender Valley barley shipments and Hull salvage manifests.",
            "condition": {"type": "world_var_gte", "var": "story_act", "value": 2},
            "choices": [
                {
                    "id": "invoke_cistern_pact",
                    "label": "[Lore] Cite the Cistern Pact of Year 610 to legally force the locks open",
                    "condition": {"type": "lore_discovered", "lore_id": "cistern_pact_charter"},
                    "outcome_text": "Even Malak's acolytes dare not defy the ancient bronze charter; Junction Gamma remains an open cross-ring sanctuary.",
                    "effects": [
                        {"type": "change_npc_stat", "npc": "broker_kess", "axis": "loyalty", "delta": 30, "reason": "Defended Junction Gamma neutrality", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "warden_malak", "axis": "fear", "delta": 10, "reason": "Outmaneuvered by pre-Schism law", "propagate_ripples": False},
                        {"type": "set_world_var", "var": "story_act", "value": 3},
                    ],
                },
                {
                    "id": "bribe_with_salvage",
                    "label": "Broker a pragmatic truce—pay Malak's toll in salvaged hull alloy",
                    "outcome_text": "Malak's guards step back with heavy crates of titanium scrap, grumbling as traders resume crossing between gravities.",
                    "effects": [
                        {"type": "change_npc_stat", "npc": "warden_malak", "axis": "loyalty", "delta": 15, "reason": "Respected Spine toll authority", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "broker_kess", "axis": "trust", "delta": 15, "reason": "Kept commerce alive at Gamma", "propagate_ripples": True},
                        {"type": "set_world_var", "var": "story_act", "value": 3},
                    ],
                },
                {
                    "id": "rally_tether_guards",
                    "label": "Call down Nyx's Outer-Hull tether crews to break the blockade by force",
                    "outcome_text": "Zero-G riggers drop from the upper hatches with magnetic grapples; Malak retreats up the Drop-Shaft swearing vengeance.",
                    "effects": [
                        {"type": "change_npc_stat", "npc": "hull_queen_nyx", "axis": "loyalty", "delta": 25, "reason": "Stood shoulder-to-shoulder against the Inquisition", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "warden_malak", "axis": "trust", "delta": -30, "reason": "Humiliated Spine inquisitors at Gamma", "propagate_ripples": True},
                        {"type": "set_world_var", "var": "story_act", "value": 3},
                    ],
                },
            ],
        },

        # =====================================================================
        # ACT III — GHOSTS OF YEAR 340 (MAIN QUESTS)
        # =====================================================================
        {
            "id": "act3_schism_reckoning",
            "title": "Act III: Reckoning for the Third Watch",
            "kind": "main_quest",
            "npc_id": "archivist_sol",
            "location_id": "scriptorium_of_schematics",
            "priority": 92,
            "repeatable": False,
            "prompt": "With the Year 340 solar flare records and Magister Kael's cover-up uncovered, Archivist Sol asks whether Ouroboros-9 is ready to hear four centuries of dogma shattered.",
            "condition": {
                "type": "any",
                "conditions": [
                    {"type": "world_var_eq", "var": "schism_truth_public", "value": True},
                    {"type": "lore_discovered", "lore_id": "schism_flare_log"},
                ],
            },
            "choices": [
                {
                    "id": "publish_truth_all_rings",
                    "label": "Broadcast the truth across all three rings to heal the ancient feud",
                    "outcome_text": "Farmers weep in the granaries and young novices throw open the Scriptorium shutters; the hatred of Year 340 finally begins to thaw.",
                    "effects": [
                        {"type": "set_world_var", "var": "schism_truth_public", "value": True},
                        {"type": "set_world_var", "var": "story_act", "value": 4},
                        {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "solidarity", "delta": 25, "reason": "Exonerated the Valley of Year 340", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "novice_talia", "axis": "trust", "delta": 25, "reason": "Restored honesty to the Scriptorium", "propagate_ripples": True},
                    ],
                },
                {
                    "id": "seal_archive_for_stability",
                    "label": "Keep the confession sealed so the Monastery does not splinter before orbital capture",
                    "outcome_text": "Preceptor Orin nods somberly—stability holds for now, though Sol and Talia grieve the continued lie.",
                    "effects": [
                        {"type": "set_world_var", "var": "story_act", "value": 4},
                        {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "trust", "delta": 20, "reason": "Preserved Spine cohesion during braking", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "novice_talia", "axis": "trust", "delta": -15, "reason": "Hid the truth of Year 340", "propagate_ripples": True},
                    ],
                },
            ],
        },

        # =====================================================================
        # ACT IV — THE UNSPOKEN DECELERATION (MAIN QUESTS)
        # =====================================================================
        {
            "id": "act4_braking_council",
            "title": "Act IV: The Forty-Two-Day Horizon",
            "kind": "main_quest",
            "npc_id": "hull_queen_nyx",
            "location_id": "outer_hull_catwalk",
            "priority": 90,
            "repeatable": False,
            "prompt": "With the Braking Pact exposed and Thalassa-IV's crescent swelling beyond the girders, Nyx and Orin must decide how to execute the high-thrust deceleration burn.",
            "condition": {
                "type": "any",
                "conditions": [
                    {"type": "secret_revealed", "from_npc": "preceptor_orin", "to_npc": "hull_queen_nyx"},
                    {"type": "world_var_gte", "var": "story_act", "value": 4},
                ],
            },
            "choices": [
                {
                    "id": "full_burn_now",
                    "label": "Commit to aggressive dusk braking burns (accelerates capture, heats Spine)",
                    "outcome_text": "Thruster Bell 4 roars crimson against the stars! Braking jumps ahead of schedule while Spine conduits glow amber.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "braking_progress", "delta": 22},
                        {"type": "add_world_var_int", "var": "reactor_heat", "delta": 18},
                        {"type": "set_world_var", "var": "story_act", "value": 5},
                        {"type": "change_npc_stat", "npc": "hull_queen_nyx", "axis": "loyalty", "delta": 20, "reason": "Committed boldly to orbital capture", "propagate_ripples": True},
                    ],
                },
                {
                    "id": "measured_burn_with_vance",
                    "label": "[World State] Let awakened Astrogator Dr. Elena Vance compute a zero-stress gravity assist!",
                    "condition": {"type": "world_var_eq", "var": "cryo_saint_awake", "value": True},
                    "outcome_text": "Dr. Vance plots an elegant Vespera slingshot trajectory—gaining massive braking efficiency with zero extra thermal load!",
                    "effects": [
                        {"type": "add_world_var_int", "var": "braking_progress", "delta": 28},
                        {"type": "add_world_var_int", "var": "reactor_heat", "delta": -5},
                        {"type": "set_world_var", "var": "story_act", "value": 5},
                        {"type": "change_npc_stat", "npc": "dr_elena_vance", "axis": "trust", "delta": 25, "reason": "Trusted Founder astrogation calculations", "propagate_ripples": True},
                    ],
                },
            ],
        },

        # =====================================================================
        # ACT V — THE THREE-RING ACCORD & FOURTH BELL CRISIS (MAIN QUESTS)
        # =====================================================================
        {
            "id": "act5_three_ring_accord",
            "title": "Act V: Convening the Three-Ring Accord",
            "kind": "main_quest",
            "npc_id": "preceptor_orin",
            "location_id": "founder_tram_station",
            "priority": 94,
            "repeatable": False,
            "prompt": "Standing inside the gleaming white hall of Founder Tram 01, delegates from Ring I, Ring II, and Ring III gather for the first time in 472 years to decide whether to unite before orbital capture.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "world_var_eq", "var": "founder_tram_unlocked", "value": True},
                    {"type": "npc_stat_gte", "npc": "yeoman_bren", "axis": "solidarity", "value": 30},
                    {"type": "npc_stat_gte", "npc": "preceptor_orin", "axis": "trust", "value": 30},
                    {"type": "npc_stat_gte", "npc": "hull_queen_nyx", "axis": "solidarity", "value": 30},
                ],
            },
            "choices": [
                {
                    "id": "sign_equal_accord",
                    "label": "Ratify the Three-Ring Accord: equal landfall rights AND sovereign orbital habitat charter!",
                    "outcome_text": "Bren, Orin, and Nyx press their palms to the Founder bulkhead. For the first time since 2194, Ouroboros-9 speaks with one voice.",
                    "effects": [
                        {"type": "set_world_var", "var": "ring_treaty_signed", "value": True},
                        {"type": "set_world_var", "var": "bridge_unlocked", "value": True},
                        {"type": "set_world_var", "var": "story_act", "value": 6},
                        {"type": "set_quest_state", "quest": "three_ring_accord", "state": "completed"},
                        {"type": "add_journal_entry", "entry": "Historic Milestone: The Three-Ring Accord has been ratified!"},
                    ],
                }
            ],
        },

        # =====================================================================
        # ACT VI — LANDFALL AFTER EIGHT CENTURIES (4 CONVERGENT ENDINGS!)
        # =====================================================================
        {
            "id": "act6_final_helm_decision",
            "title": "Act VI: The Destiny of Ouroboros-9",
            "kind": "main_quest",
            "npc_id": "vesper_helmsman",
            "location_id": "command_spindle_bridge",
            "priority": 120,
            "repeatable": False,
            "prompt": "Thalassa-IV fills the panoramic dome of Command Spindle Alpha—emerald archipelagos glittering beneath white cloud spirals. Every choice you made across 812 years of history now converges at the helm.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "world_var_eq", "var": "bridge_unlocked", "value": True},
                    {"type": "world_var_gte", "var": "braking_progress", "value": 55},
                ],
            },
            "choices": [
                {
                    "id": "ending_golden_landfall",
                    "label": "[Golden Ending] Execute the Three-Ring Landfall — unite Ouroboros-9 with the Ariadne-0 settlers on Thalassa-IV!",
                    "condition": {
                        "type": "all",
                        "conditions": [
                            {"type": "world_var_eq", "var": "ring_treaty_signed", "value": True},
                            {"type": "world_var_eq", "var": "thruster_4_stabilized", "value": True},
                        ],
                    },
                    "outcome_text": "Ouroboros-9 settles gracefully into low emerald orbit. Shuttles descend toward warm island beacons as Valley farmers feel real rain, Spine scholars open the skies, and Hull clans keep watch overhead!",
                    "effects": [
                        {"type": "set_world_var", "var": "ending_chosen", "value": "three_ring_landfall"},
                        {"type": "set_world_var", "var": "world_era", "value": "landfall"},
                        {"type": "set_quest_state", "quest": "choose_the_landing", "state": "completed"},
                        {"type": "add_journal_entry", "entry": "ENDING ACHIEVED: The Three-Ring Landfall (Golden Consensus)."},
                    ],
                },
                {
                    "id": "ending_orbital_citadel",
                    "label": "[Orbital Ending] Establish the Sovereign Orbital Citadel — settle Thalassa by shuttle while keeping Ring III home in the stars!",
                    "condition": {"type": "world_var_eq", "var": "thruster_4_stabilized", "value": True},
                    "outcome_text": "Ouroboros-9 becomes humanity's shining ring-citadel above Thalassa-IV—honoring zero-G clans who belong to the sky while sending willing agrarian pioneers down to the islands below.",
                    "effects": [
                        {"type": "set_world_var", "var": "ending_chosen", "value": "orbital_citadel"},
                        {"type": "set_world_var", "var": "world_era", "value": "landfall"},
                        {"type": "set_quest_state", "quest": "choose_the_landing", "state": "completed"},
                        {"type": "add_journal_entry", "entry": "ENDING ACHIEVED: The Orbital Citadel (Zero-G Sovereignty)."},
                    ],
                },
                {
                    "id": "ending_iron_liturgy",
                    "label": "[Eternal Drift Ending] Abort the Braking Burn — slingshot past Vespera into endless interstellar night.",
                    "outcome_text": "Thruster Bell 4 goes cold. The blue-green ocean moon shrinks behind the stern into a tear of light as Warden Malak's bells chime for another thousand years of Eternal Drift.",
                    "effects": [
                        {"type": "set_world_var", "var": "ending_chosen", "value": "iron_liturgy"},
                        {"type": "set_world_var", "var": "world_era", "value": "drifting"},
                        {"type": "set_quest_state", "quest": "choose_the_landing", "state": "completed"},
                        {"type": "add_journal_entry", "entry": "ENDING ACHIEVED: The Iron Liturgy (Eternal Drift)."},
                    ],
                },
                {
                    "id": "ending_fractured_descent",
                    "label": "[Emergency Ending] Decouple the Habitat Pods — force an immediate emergency descent before the hull fails!",
                    "outcome_text": "Explosive bolts sever the three rings into burning descent arks! Survivors splash down across distant archipelagos—free at last on living stone, yet divided into rival coastal realms.",
                    "effects": [
                        {"type": "set_world_var", "var": "ending_chosen", "value": "fractured_descent"},
                        {"type": "set_world_var", "var": "world_era", "value": "landfall"},
                        {"type": "set_quest_state", "quest": "choose_the_landing", "state": "completed"},
                        {"type": "add_journal_entry", "entry": "ENDING ACHIEVED: The Fractured Descent."},
                    ],
                },
            ],
        },

        # =====================================================================
        # SOCIAL-STATUS-GATED NPC SIDE QUESTS (BASED ON PLAYER SOCIAL STATUS!)
        # =====================================================================
        # Preserved exact ID `orin_telemetry_confession`
        {
            "id": "orin_telemetry_confession",
            "title": "Orin's Unsealed Telemetry Wafer",
            "kind": "npc_side_quest",
            "npc_id": "preceptor_orin",
            "location_id": "fusion_spine_monastery",
            "priority": 85,
            "repeatable": False,
            "prompt": "Because you earned Orin's Trust and demonstrated high Tech Literacy, he hands you an unsealed telemetry wafer.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "npc_stat_gte", "npc": "preceptor_orin", "axis": "trust", "value": 40},
                    {"type": "npc_stat_gte", "npc": "preceptor_orin", "axis": "tech_literacy", "value": 55},
                ],
            },
            "choices": [
                {
                    "id": "read_braking_plan",
                    "label": "Decode the ship's true trajectory on the Spine console",
                    "outcome_text": "Ouroboros-9 isn't drifting forever—Orin and Hull Queen Nyx are braking toward a green ocean moon!",
                    "effects": [
                        {"type": "discover_lore", "lore_id": "truth_deliberate_braking"},
                        {"type": "give_item", "item": "deceleration_telemetry_chip"},
                    ],
                }
            ],
        },
        {
            "id": "bren_hidden_terrace_oath",
            "title": "Bren's Heirloom Seed Plow",
            "kind": "npc_side_quest",
            "npc_id": "yeoman_bren",
            "location_id": "sunken_granary",
            "priority": 78,
            "repeatable": False,
            "prompt": "Your deep Solidarity with Yeoman Bren moves him to unlock a buried granary chest containing a forgotten Founder rail blueprint and heritage barley.",
            "condition": {"type": "npc_stat_gte", "npc": "yeoman_bren", "axis": "solidarity", "value": 45},
            "choices": [
                {
                    "id": "accept_granary_cache",
                    "label": "Inspect the buried rail sketch and accept the Golden Barley Sheaf",
                    "outcome_text": "The charred sketch proves maglev tracks run directly behind the Valley granary—controlled by Sunlamp #3!",
                    "effects": [
                        {"type": "discover_lore", "lore_id": "hidden_tram_blueprint"},
                        {"type": "give_item", "item": "golden_barley_sheaf"},
                        {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "loyalty", "delta": 20, "reason": "Trusted with Valley family relics", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "nyx_star_oath_mission",
            "title": "Nyx's Outer-Shield Run",
            "kind": "npc_side_quest",
            "npc_id": "hull_queen_nyx",
            "location_id": "gantry_tether_bazaar",
            "priority": 76,
            "repeatable": False,
            "prompt": "Impressed by your Loyalty and calm nerve in zero-G, Nyx invites you onto the unlit forward Whipple shield to recover a Founder-era optical capacitor.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "npc_stat_gte", "npc": "hull_queen_nyx", "axis": "loyalty", "value": 25},
                    {"type": "npc_stat_lte", "npc": "hull_queen_nyx", "axis": "fear", "value": 15},
                ],
            },
            "choices": [
                {
                    "id": "claim_capacitor",
                    "label": "Clip onto the high tether and haul in the micrometeorite alloy & ignition cell",
                    "outcome_text": "Starlight flashes across your visor as you reel in a pristine alloy core—earning full clan respect across Gantry-7.",
                    "effects": [
                        {"type": "give_item", "item": "micrometeor_alloy_ingot"},
                        {"type": "give_item", "item": "skiff_ignition_cell"},
                        {"type": "add_world_var_int", "var": "hull_integrity", "delta": 8},
                        {"type": "change_npc_stat", "npc": "hull_queen_nyx", "axis": "trust", "delta": 20, "reason": "Completed the forward Whipple run", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "malak_fear_extortion",
            "title": "The Inquisitor's Midnight Summons",
            "kind": "npc_side_quest",
            "npc_id": "warden_malak",
            "location_id": "fusion_spine_monastery",
            "priority": 74,
            "repeatable": False,
            "prompt": "Warden Malak's Fear of losing control has reached a breaking point; his guards corner you beside the titanium nave, demanding you hand over any heresy you've uncovered.",
            "condition": {"type": "npc_stat_gte", "npc": "warden_malak", "axis": "fear", "value": 40},
            "choices": [
                {
                    "id": "defy_malak_publicly",
                    "label": "Stand firm before the novices and denounce Malak's intimidation",
                    "outcome_text": "Several young acolytes step between you and Malak's staff; the Inquisitor's grip on the Spine weakens visibly.",
                    "effects": [
                        {"type": "change_npc_stat", "npc": "novice_talia", "axis": "solidarity", "delta": 25, "reason": "Stood up to Warden Malak in the Sanctum", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "warden_malak", "axis": "loyalty", "delta": -25, "reason": "Defied the Inquisition publicly", "propagate_ripples": True},
                    ],
                },
                {
                    "id": "strike_dark_bargain",
                    "label": "Offer Malak false telemetry to buy time for the braking burns",
                    "outcome_text": "Malak clutches the falsified wafer greedily, pulling his patrols off the Ossuary and Thruster Bell 4.",
                    "effects": [
                        {"type": "change_npc_stat", "npc": "warden_malak", "axis": "fear", "delta": -15, "reason": "Distracted with decoys", "propagate_ripples": False},
                        {"type": "add_world_var_int", "var": "braking_progress", "delta": 8},
                    ],
                },
            ],
        },
        {
            "id": "talia_heirs_locker",
            "title": "The Chief Engineer's Locker",
            "kind": "npc_side_quest",
            "npc_id": "novice_talia",
            "location_id": "cryo_reliquary",
            "priority": 75,
            "repeatable": False,
            "prompt": "Now that Dr. Elena Vance recognized Talia's silver hexagon, Talia asks you to open Chief Engineer Mara's sealed emergency locker inside the Reliquary.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "secret_revealed", "from_npc": "dr_elena_vance", "to_npc": "novice_talia"},
                    {"type": "npc_stat_gte", "npc": "novice_talia", "axis": "trust", "value": 30},
                ],
            },
            "choices": [
                {
                    "id": "open_mara_locker",
                    "label": "Press the silver hexagon to the recessed panel and retrieve the Founder Shunt Regulator",
                    "outcome_text": "Inside lies a mint-condition ceramic Coolant Shunt Regulator and Mara's farewell note: 'Keep the Fourth Bell singing true.'",
                    "effects": [
                        {"type": "give_item", "item": "coolant_shunt_regulator"},
                        {"type": "discover_lore", "lore_id": "thruster_harmonic_placard"},
                        {"type": "change_npc_stat", "npc": "novice_talia", "axis": "loyalty", "delta": 25, "reason": "Claimed her ancestor's engineering legacy", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "kess_broker_syndicate_favor",
            "title": "Broker Kess's Cross-Ring Favor",
            "kind": "npc_side_quest",
            "npc_id": "broker_kess",
            "location_id": "bulkhead_junction_gamma",
            "priority": 70,
            "repeatable": False,
            "prompt": "Your high Trust with Broker Kess unlocks her private supply cabinet—she asks you to deliver smuggled air-filter cartridges to either the starving Valley or the dusty Hull Clans.",
            "condition": {"type": "npc_stat_gte", "npc": "broker_kess", "axis": "trust", "value": 25},
            "choices": [
                {
                    "id": "deliver_to_valley",
                    "label": "Send the cartridges down to Ring I's barley terraces",
                    "outcome_text": "Clean air and fresh pumps lift the Valley's morale overnight.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "air_recycler_purity", "delta": 10},
                        {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "solidarity", "delta": 20, "reason": "Delivered contraband relief filters", "propagate_ripples": True},
                        {"type": "give_item", "item": "smuggled_filter_cartridge"},
                    ],
                },
                {
                    "id": "deliver_to_hull",
                    "label": "Route the cartridges up to Gantry-7's oxygen banks",
                    "outcome_text": "Tether crews cheer as fresh O2 tanks hiss full across the bazaar.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "air_recycler_purity", "delta": 10},
                        {"type": "change_npc_stat", "npc": "hull_queen_nyx", "axis": "loyalty", "delta": 20, "reason": "Supplied fresh oxygen cartridges to Gantry-7", "propagate_ripples": True},
                        {"type": "give_item", "item": "smuggled_filter_cartridge"},
                    ],
                },
            ],
        },
        {
            "id": "lin_and_riko_sibling_bond",
            "title": "Two Views of the Sky",
            "kind": "npc_side_quest",
            "npc_id": "stargazer_lin",
            "location_id": "star_glass_observatory",
            "priority": 68,
            "repeatable": False,
            "prompt": "Stargazer Lin and her brother Tinker Riko argue fiercely—Lin longs to stand beneath real clouds, while Riko fears losing the weightless freedom of Gantry-7.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "npc_stat_gte", "npc": "stargazer_lin", "axis": "trust", "value": 30},
                    {"type": "npc_stat_gte", "npc": "tinker_riko", "axis": "loyalty", "value": 25},
                ],
            },
            "choices": [
                {
                    "id": "promise_both_homes",
                    "label": "Promise to build a future where shuttles link Thalassa's shores to a living orbital ring",
                    "outcome_text": "Both siblings smile through the star-glass reflection, pledging their full technical genius to your mission.",
                    "effects": [
                        {"type": "change_npc_stat", "npc": "stargazer_lin", "axis": "solidarity", "delta": 25, "reason": "Bridged sky and surface dreams", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "tinker_riko", "axis": "solidarity", "delta": 25, "reason": "Protected zero-G heritage", "propagate_ripples": True},
                        {"type": "give_item", "item": "radio_beacon_transponder"},
                    ],
                }
            ],
        },

        # =====================================================================
        # WORLD-STATE-DRIVEN CRISIS & EVOLUTION STORYLETS!
        # =====================================================================
        {
            "id": "world_crisis_valley_drought",
            "title": "[World Crisis] The Cracking Terraces",
            "kind": "world_event",
            "npc_id": "sluice_maren",
            "location_id": "terrace_aqueducts",
            "priority": 98,
            "repeatable": False,
            "prompt": "STATE ALERT: Valley Irrigation Pressure has fallen critically low (<= 35)! Upper barley crops are turning brittle and Drop-Shaft hydraulic dogs threaten to lock.",
            "condition": {"type": "world_var_lte", "var": "agrarian_water_pressure", "value": 35},
            "choices": [
                {
                    "id": "emergency_cistern_bleed",
                    "label": "Open the emergency Aqueduct bypass with Maren to save the lower terraces",
                    "outcome_text": "Cool water rushes down the parched stone steps, buying precious days while slightly warming the Spine return loop.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "agrarian_water_pressure", "delta": 20},
                        {"type": "add_world_var_int", "var": "reactor_heat", "delta": 8},
                        {"type": "change_npc_stat", "npc": "sluice_maren", "axis": "solidarity", "delta": 20, "reason": "Averted full terrace famine", "propagate_ripples": True},
                    ],
                },
                {
                    "id": "ration_and_preserve_shafts",
                    "label": "Prioritize Drop-Shaft counterweight tanks so inter-ring transit stays open",
                    "outcome_text": "The elevators keep humming across gravities, though Valley elders curse your cold pragmatism.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "valley_harvest_yield", "delta": -10},
                        {"type": "change_npc_stat", "npc": "courier_jace", "axis": "loyalty", "delta": 25, "reason": "Kept Drop-Shafts alive during drought", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "trust", "delta": -15, "reason": "Put elevators ahead of barley", "propagate_ripples": True},
                    ],
                },
            ],
        },
        {
            "id": "world_crisis_spine_meltdown",
            "title": "[World Crisis] Crimson Conduits of the Spine",
            "kind": "world_event",
            "npc_id": "preceptor_orin",
            "location_id": "fusion_spine_monastery",
            "priority": 99,
            "repeatable": False,
            "prompt": "STATE ALERT: Fusion Spine Thermal Load has spiked dangerously (>= 65)! Violet plasma conduits pulse crimson and panic spreads among the novices.",
            "condition": {"type": "world_var_gte", "var": "reactor_heat", "value": 65},
            "choices": [
                {
                    "id": "manual_radiator_vent",
                    "label": "Manually crank the emergency outer-hull radiator louvers",
                    "outcome_text": "Blinding heat dumps into deep space! Spine temperatures plunge safely, though the hull creaks under thermal shock.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "reactor_heat", "delta": -22},
                        {"type": "add_world_var_int", "var": "hull_integrity", "delta": -8},
                        {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "trust", "delta": 20, "reason": "Prevented containment breach", "propagate_ripples": True},
                    ],
                },
                {
                    "id": "draw_ballast_chill",
                    "label": "Draw chilled coolant from the Hydro-Ballast Cisterns",
                    "outcome_text": "Reactor pressure stabilizes smoothly at the cost of lower Valley canal levels.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "reactor_heat", "delta": -20},
                        {"type": "add_world_var_int", "var": "agrarian_water_pressure", "delta": -10},
                        {"type": "change_npc_stat", "npc": "gauge_ollo", "axis": "tech_literacy", "delta": 15, "reason": "Used emergency ballast cooling", "propagate_ripples": False},
                    ],
                },
            ],
        },
        {
            "id": "world_crisis_hull_micrometeor",
            "title": "[World Crisis] Iron Rain on Gantry-7",
            "kind": "world_event",
            "npc_id": "tinker_riko",
            "location_id": "gantry_tether_bazaar",
            "priority": 97,
            "repeatable": False,
            "prompt": "STATE ALERT: Outer Hull Integrity dropped below 55! A Vespera debris ribbon hammers the Whipple shields with sparks like silver sleet.",
            "condition": {"type": "world_var_lte", "var": "hull_integrity", "value": 55},
            "choices": [
                {
                    "id": "weld_shield_plates",
                    "label": "Clip onto the tether and weld salvaged plates over the breached baffles",
                    "outcome_text": "Sparks flare against deep space as you seal the torn shields, earning roaring cheers from the Hull Clans.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "hull_integrity", "delta": 20},
                        {"type": "change_npc_stat", "npc": "tinker_riko", "axis": "trust", "delta": 20, "reason": "Braved iron rain to save Gantry-7", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "world_event_conservatory_festival",
            "title": "[World Evolution] Festival of the First Green Shoot",
            "kind": "silent_quest_followup",
            "npc_id": "botanist_hale",
            "location_id": "shattered_conservatory",
            "priority": 82,
            "repeatable": False,
            "prompt": "Following your silent awakening of the Shattered Conservatory, farmers, novices, and curious hull scavengers gather beneath living Earth pine boughs to breathe real woodland air.",
            "condition": {"type": "world_var_eq", "var": "conservatory_bloomed", "value": True},
            "choices": [
                {
                    "id": "distribute_seedlings",
                    "label": "Share heritage Earth clover pots across all three rings",
                    "outcome_text": "Even sterile titanium halls in the Spine and zero-G lamps on Gantry-7 gain tiny emerald sprigs of Earth.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "air_recycler_purity", "delta": 10},
                        {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "solidarity", "delta": 15, "reason": "Shared the Conservatory bloom", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "hull_queen_nyx", "axis": "solidarity", "delta": 15, "reason": "Brought living greenery to Ring III", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "world_event_founder_tram_maiden_run",
            "title": "[Silent Quest Follow-Up] Maiden Voyage of Tram 01",
            "kind": "silent_quest_followup",
            "npc_id": "courier_jace",
            "location_id": "founder_tram_station",
            "priority": 86,
            "repeatable": False,
            "prompt": "Inside the spotless 22nd-century railcar you summoned behind the granary, glowing route maps show direct maglev spurs to every ring—and a sealed spur climbing to Command Spindle Alpha!",
            "condition": {"type": "world_var_eq", "var": "founder_tram_unlocked", "value": True},
            "choices": [
                {
                    "id": "inspect_launch_plaque",
                    "label": "Read the Lunar Slipway Dedication Plaque and log the Command Spindle spur",
                    "outcome_text": "2194 CE — Destination: Thalassa-IV. Eight hundred years of myth vanish in a single line of stamped titanium.",
                    "effects": [
                        {"type": "discover_lore", "lore_id": "vesper_launch_plaque"},
                        {"type": "discover_lore", "lore_id": "bridge_keyhole_manual"},
                        {"type": "add_world_var_int", "var": "braking_progress", "delta": 5},
                    ],
                }
            ],
        },
        {
            "id": "world_event_vance_meets_rings",
            "title": "[Silent Quest Follow-Up] The Woman From 2194",
            "kind": "silent_quest_followup",
            "npc_id": "dr_elena_vance",
            "location_id": "cryo_reliquary",
            "priority": 84,
            "repeatable": False,
            "prompt": "Dr. Elena Vance studies Ouroboros-9's patchwork repairs with tears in her eyes—amazed that three fractured cultures kept her ship alive for eight centuries.",
            "condition": {"type": "world_var_eq", "var": "cryo_saint_awake", "value": True},
            "choices": [
                {
                    "id": "escort_vance_to_observatory",
                    "label": "Brief Dr. Vance on all three rings and enlist her to prepare the Bridge",
                    "outcome_text": "Vance hands you her Founder astrogation key and pledges to help reconcile the Valley, Spine, and Hull.",
                    "effects": [
                        {"type": "set_world_var", "var": "bridge_unlocked", "value": True},
                        {"type": "give_item", "item": "helmsman_voice_core"},
                        {"type": "change_npc_stat", "npc": "dr_elena_vance", "axis": "trust", "delta": 25, "reason": "Guided a living Founder into Year 812", "propagate_ripples": True},
                    ],
                }
            ],
        },

        # =====================================================================
        # REPEATABLE SYSTEMIC RING OPERATIONS (70+ HOUR SANDBOX DEPTH!)
        # =====================================================================
        {
            "id": "repeat_valley_irrigation_shift",
            "title": "Ring Operation: Terrace Sluice Maintenance",
            "kind": "npc_side_quest",
            "npc_id": "sluice_maren",
            "location_id": "terrace_aqueducts",
            "priority": 30,
            "repeatable": True,
            "prompt": "Help Sluice-Daughter Maren clear silt from the upper aqueduct gates and balance water flow to the barley terraces.",
            "condition": {"type": "at_location", "location": "terrace_aqueducts"},
            "choices": [
                {
                    "id": "clear_sluice_gates",
                    "label": "Scrub the bronze grates and tune the canal head (+Water Pressure, +Harvest, +Valley Solidarity)",
                    "outcome_text": "Clean water brims across the terraced stones; farmers wave from the upper curve.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "agrarian_water_pressure", "delta": 6},
                        {"type": "add_world_var_int", "var": "valley_harvest_yield", "delta": 5},
                        {"type": "change_npc_stat", "npc": "sluice_maren", "axis": "solidarity", "delta": 5, "reason": "Maintained Ring I aqueducts", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "repeat_spine_thermal_calibration",
            "title": "Ring Operation: Spine Conduit Balancing",
            "kind": "npc_side_quest",
            "npc_id": "novice_talia",
            "location_id": "fusion_spine_monastery",
            "priority": 30,
            "repeatable": True,
            "prompt": "Assist the Spine acolytes in bleeding excess plasma heat through the magnetic containment louvers.",
            "condition": {"type": "at_location", "location": "fusion_spine_monastery"},
            "choices": [
                {
                    "id": "bleed_thermal_coils",
                    "label": "Calibrate the coolant shunts (-Reactor Heat, +Tech Literacy, +Spine Trust)",
                    "outcome_text": "The humming titanium nave cools by three degrees as novices whisper quiet approval.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "reactor_heat", "delta": -7},
                        {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "tech_literacy", "delta": 5, "reason": "Calibrated Spine thermal conduits", "propagate_ripples": True},
                        {"type": "give_item", "item": "refined_coolant_vial"},
                    ],
                }
            ],
        },
        {
            "id": "repeat_hull_salvage_sortie",
            "title": "Ring Operation: Zero-G Micrometeorite Salvage",
            "kind": "npc_side_quest",
            "npc_id": "tinker_riko",
            "location_id": "outer_hull_catwalk",
            "priority": 30,
            "repeatable": True,
            "prompt": "Clip your magnetic tether along the outer Whipple shields to harvest nickel-iron ore and patch pitting.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "at_location", "location": "outer_hull_catwalk"},
                    {"type": "has_item", "item": "magnetic_tether"},
                ],
            },
            "choices": [
                {
                    "id": "harvest_hull_ore",
                    "label": "Run a zero-G salvage sweep (+Hull Integrity, +Micrometeor Alloy, +Hull Loyalty)",
                    "outcome_text": "You reel in gleaming ore fragments under the starfield and weld two hairline cracks along the girder.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "hull_integrity", "delta": 6},
                        {"type": "give_item", "item": "micrometeor_alloy_ingot"},
                        {"type": "change_npc_stat", "npc": "tinker_riko", "axis": "loyalty", "delta": 5, "reason": "Ran outer-hull repair & salvage sweep", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "repeat_gamma_barter_exchange",
            "title": "Ring Operation: Lock-Market Cross-Ring Dispatch",
            "kind": "npc_side_quest",
            "npc_id": "broker_kess",
            "location_id": "bulkhead_junction_gamma",
            "priority": 28,
            "repeatable": True,
            "prompt": "Coordinate air-scrubber filters, barley sacks, and spare gaskets moving between the three rings at Junction Gamma.",
            "condition": {"type": "at_location", "location": "bulkhead_junction_gamma"},
            "choices": [
                {
                    "id": "balance_ring_manifests",
                    "label": "Balance cross-ring supply tallies (+Air Purity, +Broker Trust)",
                    "outcome_text": "Smooth barter keeps all three decks breathing easier until the next shift bell.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "air_recycler_purity", "delta": 5},
                        {"type": "change_npc_stat", "npc": "broker_kess", "axis": "trust", "delta": 5, "reason": "Kept Junction Gamma trade balanced", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "repeat_observatory_drift_log",
            "title": "Ring Operation: Vespera Astrogation Sweep",
            "kind": "npc_side_quest",
            "npc_id": "stargazer_lin",
            "location_id": "star_glass_observatory",
            "priority": 28,
            "repeatable": True,
            "prompt": "Measure the angular diameter of Thalassa-IV and refine braking burn timings with Stargazer Lin.",
            "condition": {"type": "at_location", "location": "star_glass_observatory"},
            "choices": [
                {
                    "id": "log_delta_v_correction",
                    "label": "Plot fine braking corrections (+Braking Progress, +Lin Tech Literacy)",
                    "outcome_text": "The blue-green crescent grows measurably sharper across the quartz grid.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "braking_progress", "delta": 5},
                        {"type": "change_npc_stat", "npc": "stargazer_lin", "axis": "tech_literacy", "delta": 5, "reason": "Refined Thalassa-IV braking ephemeris", "propagate_ripples": True},
                    ],
                }
            ],
        },
    ]
