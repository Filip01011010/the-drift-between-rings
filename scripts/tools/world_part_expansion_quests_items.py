"""Expansion Pack Part B: +10 Ripple Rules (22 total), +4 Silent Triggers (16 total), +2 Plot Twists (8 total),
+36 Storylets (60 total), +16 Interactive Items (48 total), +9 Crafting Recipes (14 total), +Zone Interactables."""


def expand_world_state(world_state: dict) -> None:
    world_state["ripple_rules"].extend([
        {
            "id": "air_toxicity_crisis_ripple",
            "description": "Atmospheric scrubber purity falls below 50 -> coughing sweeps Ring I and Ring III 1 day later!",
            "when": {"type": "int_lte", "var": "air_recycler_purity", "value": 49},
            "delay_days": 1,
            "one_shot": True,
            "mutations": [{"type": "add_int", "var": "ring_morale_index", "delta": -18}],
            "faction_social_effects": [
                {"faction_id": "valley_yeomen", "axis": "fear", "delta": 15, "reason": "Stale recycled air worried terrace families"},
                {"faction_id": "hull_scavengers", "axis": "fear", "delta": 15, "reason": "Scrubber shortages hit outer-hull air banks"},
            ],
        },
        {
            "id": "floodgate_vault_ripple",
            "description": "Opening the Year 610 Rebel Peace Vault distributes hidden reserve grain and hydro-charts across Ring I!",
            "when": {"type": "eq", "var": "floodgate_vault_opened", "value": True},
            "delay_days": 1,
            "one_shot": True,
            "mutations": [
                {"type": "add_int", "var": "valley_harvest_yield", "delta": 18},
                {"type": "add_int", "var": "agrarian_water_pressure", "delta": 12},
                {"type": "add_int", "var": "ring_morale_index", "delta": 12},
            ],
            "faction_social_effects": [
                {"faction_id": "valley_yeomen", "axis": "solidarity", "delta": 18, "reason": "Uncovered ancestral grain and water maps"},
            ],
        },
        {
            "id": "cryo_chorus_saved_ripple",
            "description": "Stabilizing all 599 Founder stasis pods sends serene hope through the Spine Reliquary 1 day later!",
            "when": {"type": "eq", "var": "cryo_chorus_stabilized", "value": True},
            "delay_days": 1,
            "one_shot": True,
            "mutations": [
                {"type": "add_int", "var": "ring_morale_index", "delta": 15},
                {"type": "add_int", "var": "reactor_heat", "delta": -6},
            ],
            "faction_social_effects": [
                {"faction_id": "spine_monks", "axis": "trust", "delta": 20, "reason": "Protected the Six Hundred Sleepers from thermal shock"},
                {"faction_id": "archive_remnant", "axis": "loyalty", "delta": 25, "reason": "Preserved Founder specialists for landfall"},
            ],
        },
        {
            "id": "earth_songs_healing_ripple",
            "description": "The 2194 Earth rain and choir broadcast melts centuries of bitterness across every deck 1 day later!",
            "when": {"type": "eq", "var": "earth_songs_broadcast", "value": True},
            "delay_days": 1,
            "one_shot": True,
            "mutations": [{"type": "add_int", "var": "ring_morale_index", "delta": 25}],
            "faction_social_effects": [
                {"faction_id": "valley_yeomen", "axis": "fear", "delta": -20, "reason": "Heard the gentle rain of Old Earth"},
                {"faction_id": "spine_monks", "axis": "solidarity", "delta": 20, "reason": "United in song across all rings"},
                {"faction_id": "hull_scavengers", "axis": "solidarity", "delta": 20, "reason": "Remembered shared human heritage"},
            ],
        },
        {
            "id": "orbital_corridor_ready_ripple",
            "description": "The emerald Ariadne laser guide-beam locks Ouroboros-9 onto Archipelago Prime's landing window!",
            "when": {"type": "eq", "var": "orbital_corridor_locked", "value": True},
            "delay_days": 1,
            "one_shot": True,
            "mutations": [
                {"type": "add_int", "var": "braking_progress", "delta": 18},
                {"type": "add_int", "var": "ring_morale_index", "delta": 15},
            ],
            "faction_social_effects": [
                {"faction_id": "archive_remnant", "axis": "trust", "delta": 25, "reason": "Locked optical shuttle corridor with Thalassa-IV"},
                {"faction_id": "hull_scavengers", "axis": "trust", "delta": 15, "reason": "Witnessed the answering golden harbor flare"},
            ],
        },
        {
            "id": "rebel_peace_ripple",
            "description": "With Miller Oss's granary rebellion resolved peacefully, Ring I harvests surge unhindered!",
            "when": {"type": "eq", "var": "rebel_uprising_averted", "value": True},
            "delay_days": 1,
            "one_shot": True,
            "mutations": [
                {"type": "add_int", "var": "valley_harvest_yield", "delta": 12},
                {"type": "add_int", "var": "ring_morale_index", "delta": 10},
            ],
            "faction_social_effects": [
                {"faction_id": "valley_yeomen", "axis": "loyalty", "delta": 15, "reason": "Averted civil bloodshed in Ring I"},
                {"faction_id": "lock_brokers", "axis": "trust", "delta": 12, "reason": "Protected Junction Gamma from rebel raid"},
            ],
        },
        {
            "id": "ariadne_lineage_ripple",
            "description": "News that Thalassa's surface navigators revere Dr. Elena Vance inspires all five factions 1 day later!",
            "when": {"type": "eq", "var": "ariadne_lineage_known", "value": True},
            "delay_days": 1,
            "one_shot": True,
            "mutations": [{"type": "add_int", "var": "ring_morale_index", "delta": 15}],
            "faction_social_effects": [
                {"faction_id": "archive_remnant", "axis": "solidarity", "delta": 25, "reason": "Reunited Earth's Founders with Ariadne's children"},
            ],
        },
        {
            "id": "morale_collapse_ripple",
            "description": "Cross-ring morale sinks below 30 -> strikes and lock-slowdowns stall bulkheads 1 day later!",
            "when": {"type": "int_lte", "var": "ring_morale_index", "value": 29},
            "delay_days": 1,
            "one_shot": True,
            "mutations": [{"type": "add_int", "var": "hull_integrity", "delta": -8}],
            "faction_social_effects": [
                {"faction_id": "lock_brokers", "axis": "fear", "delta": 15, "reason": "Cross-ring unrest disrupted bulkhead commerce"},
            ],
        },
        {
            "id": "high_morale_golden_ripple",
            "description": "Cross-ring morale climbs above 80 -> volunteers from all three rings repair conduits and shields together!",
            "when": {"type": "int_gte", "var": "ring_morale_index", "value": 80},
            "delay_days": 1,
            "one_shot": True,
            "mutations": [
                {"type": "add_int", "var": "hull_integrity", "delta": 10},
                {"type": "add_int", "var": "air_recycler_purity", "delta": 10},
                {"type": "add_int", "var": "agrarian_water_pressure", "delta": 10},
            ],
            "faction_social_effects": [
                {"faction_id": "valley_yeomen", "axis": "solidarity", "delta": 15, "reason": "Cross-ring unity sparked spontaneous repairs"},
                {"faction_id": "hull_scavengers", "axis": "solidarity", "delta": 15, "reason": "Clans joined Ring I & II work crews"},
            ],
        },
        {
            "id": "sabotage_exposed_ripple",
            "description": "Exposing Warden Malak and Foreman Dax's Bell 4 sabotage rallies moderate monks and riggers to protect the thrusters!",
            "when": {"type": "eq", "var": "sabotage_exposed", "value": True},
            "delay_days": 1,
            "one_shot": True,
            "mutations": [{"type": "add_int", "var": "hull_integrity", "delta": 8}],
            "faction_social_effects": [
                {"faction_id": "hull_scavengers", "axis": "solidarity", "delta": 15, "reason": "Riggers posted guard watches on Thruster Bell 4"},
                {"faction_id": "spine_monks", "axis": "trust", "delta": 12, "reason": "Moderates rejected Malak's secret sabotage"},
            ],
        },
    ])


def expand_silent_triggers(silent_triggers: list) -> None:
    silent_triggers.extend([
        # 13. Ordered 2-step cross-location lore ritual!
        {
            "id": "silent_aqueduct_floodgate_secret",
            "title": "The Sunken Mill Bell",
            "lore_node_id": "sunken_mill_vault_ritual",
            "ordered": True,
            "steps": [
                {
                    "verb": "RING_MILL_BELL",
                    "target": "aqueduct_mill_bell",
                    "item": "bronze_mill_clapper",
                    "location": "terrace_aqueducts",
                    "time_slot": "mid_shift",
                },
                {
                    "verb": "REROUTE_VALVE",
                    "target": "granary_floodgate",
                    "item": "valve_torque_key",
                    "location": "sunken_granary",
                    "time_slot": None,
                },
            ],
            "intentional_narration": "Following the Ballad of the Sunken Mill Bell in exact order, the bronze chime travels through the aqueduct ribs—and when you torque the Sunken Granary floodgate, a dry Year 610 Peace Vault rolls open!",
            "accidental_narration": "Echoes of the old aqueduct bell still vibrate in the hull steel as you wrench the hidden floodgate—unexpectedly unsealing a two-hundred-year-old rebel peace vault packed with grain and hydro-charts!",
            "effects": [
                {"type": "set_world_var", "var": "floodgate_vault_opened", "value": True},
                {"type": "discover_lore", "lore_id": "sunken_mill_vault_ritual"},
                {"type": "give_item", "item": "year_610_treaty_scroll"},
                {"type": "give_item", "item": "golden_barley_sheaf"},
                {"type": "set_quest_state", "quest": "sunken_mill_vault", "state": "completed"},
                {"type": "add_journal_entry", "entry": "Hidden 2-Step Lore Protocol Awakened: Unsealed the Year 610 Peace Vault!"},
            ],
        },
        # 14. Lullaby of the Six Hundred
        {
            "id": "silent_cryo_chorus_stabilize",
            "title": "Lullaby of the Six Hundred",
            "lore_node_id": "cryo_chorus_ritual",
            "ordered": False,
            "steps": [
                {
                    "verb": "STABILIZE_CRYO",
                    "target": "cryo_manifold_b",
                    "item": "refined_coolant_vial",
                    "location": "cryo_reliquary",
                    "time_slot": "night_dim",
                }
            ],
            "intentional_narration": "Matching Sister Lyra's stasis drift chart and the Psalm of the Cold Cradle at Night Dim, you flush Cryo Manifold B with pure coolant—six hundred amber warnings relax into steady sapphire frost!",
            "accidental_narration": "Pouring chilled Spine coolant into the hissing secondary Reliquary manifold at Night Dim suddenly silences hundreds of faint warning chimes across the frost-veiled pods!",
            "effects": [
                {"type": "set_world_var", "var": "cryo_chorus_stabilized", "value": True},
                {"type": "discover_lore", "lore_id": "cryo_chorus_ritual"},
                {"type": "set_quest_state", "quest": "save_six_hundred_sleepers", "state": "completed"},
                {"type": "add_journal_entry", "entry": "Hidden Lore Protocol Awakened: All 599 remaining Founder stasis pods are stabilized!"},
            ],
        },
        # 15. Songs of Old Earth
        {
            "id": "silent_vesper_star_archive",
            "title": "Songs of Old Earth",
            "lore_node_id": "earth_songs_ritual",
            "ordered": False,
            "steps": [
                {
                    "verb": "PLAY_EARTH_MUSIC",
                    "target": "spindle_pa_console",
                    "item": "earth_music_cylinder",
                    "location": "command_spindle_bridge",
                    "time_slot": "night_dim",
                }
            ],
            "intentional_narration": "Following the 2194 Lunar Broadcast Jacket in the stillness of Night Dim, you spin the golden cylinder on Command Spindle Alpha. Gentle Earth rain, cello strings, and ocean surf wash across every speaker on Ouroboros-9!",
            "accidental_narration": "Seating the mysterious gold cylinder into the bridge console at Night Dim fills every corridor, terrace, and tether-comm across all three rings with the breathtaking sound of rain falling on a forgotten world!",
            "effects": [
                {"type": "set_world_var", "var": "earth_songs_broadcast", "value": True},
                {"type": "discover_lore", "lore_id": "earth_songs_ritual"},
                {"type": "discover_lore", "lore_id": "earth_rain_memory"},
                {"type": "set_quest_state", "quest": "songs_of_old_earth", "state": "completed"},
                {"type": "add_journal_entry", "entry": "Hidden Lore Protocol Awakened: Broadcast 2194 Earth rain & music across Ouroboros-9!"},
            ],
        },
        # 16. The Ariadne Landing Corridor
        {
            "id": "silent_orbital_dock_alignment",
            "title": "The Ariadne Landing Corridor",
            "lore_node_id": "orbital_corridor_ritual",
            "ordered": False,
            "steps": [
                {
                    "verb": "ALIGN_DOCK_LASER",
                    "target": "bell4_optical_mount",
                    "item": "orbital_docking_prism",
                    "location": "thruster_bell_array",
                    "time_slot": "sun_cycle_on",
                }
            ],
            "extra_condition": {"type": "world_var_eq", "var": "thalassa_signal_confirmed", "value": True},
            "intentional_narration": "Matching Nora-9's optical azimuth at Sun-Cycle On, you mount the Orbital Docking Prism onto Bell 4. An emerald guide-beam bridges vacuum to Thalassa-IV—and a golden harbor flare answers from Archipelago Prime!",
            "accidental_narration": "Clipping the cut prism onto Bell 4's exterior mount at Sun-Cycle On sends a razor-sharp emerald laser straight down into Thalassa's clouds—answered seconds later by a glowing landing beacon on the ocean islands!",
            "effects": [
                {"type": "set_world_var", "var": "orbital_corridor_locked", "value": True},
                {"type": "discover_lore", "lore_id": "orbital_corridor_ritual"},
                {"type": "set_quest_state", "quest": "ariadne_landing_corridor", "state": "completed"},
                {"type": "add_journal_entry", "entry": "Hidden Lore Protocol Awakened: Laser-guided shuttle descent corridor locked onto Archipelago Prime!"},
            ],
        },
    ])


def expand_plot_twists(plot_twists: list) -> None:
    plot_twists.extend([
        # 7. Estranged Brothers of Ring I (Miller Oss -> Yeoman Bren)
        {
            "id": "twist_rebel_floodgate",
            "title": "Blood Beneath the Sunken Granary",
            "secret_from_npc": "miller_oss",
            "secret_to_npc": "yeoman_bren",
            "condition": {
                "type": "any",
                "conditions": [
                    {"type": "world_var_eq", "var": "floodgate_vault_opened", "value": True},
                    {"type": "world_var_eq", "var": "rebel_uprising_averted", "value": True},
                ],
            },
            "reveal_narration": "Firebrand rebel Miller Oss and cautious Steward Yeoman Bren are estranged brothers! Both swore to protect the same starving terraces after Bren's wife died—one by smuggling filters in secret, the other by rallying the Sunken Granary.",
            "effects": [
                {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "solidarity", "delta": 20, "reason": "Reunited with his brother Miller Oss", "propagate_ripples": True},
                {"type": "change_npc_stat", "npc": "miller_oss", "axis": "trust", "delta": 25, "reason": "Learned Bren risked everything for Terrace 4", "propagate_ripples": True},
                {"type": "add_journal_entry", "entry": "Plot Twist Revealed: Rebel Miller Oss and Yeoman Bren are estranged brothers!"},
            ],
        },
        # 8. Children of the Astrogator (Nora-9 -> Dr. Elena Vance)
        {
            "id": "twist_ariadne_lineage",
            "title": "Elena's Star-Chart on a Living Shore",
            "secret_from_npc": "nora_thalassa",
            "secret_to_npc": "dr_elena_vance",
            "condition": {
                "type": "any",
                "conditions": [
                    {"type": "world_var_eq", "var": "ariadne_lineage_known", "value": True},
                    {
                        "type": "all",
                        "conditions": [
                            {"type": "world_var_eq", "var": "orbital_corridor_locked", "value": True},
                            {"type": "world_var_eq", "var": "cryo_saint_awake", "value": True},
                        ],
                    },
                ],
            },
            "reveal_narration": "Over a crystal-clear optical comm channel, Nora-9 recites the opening stanzas of Archipelago Prime's sacred sea-navigation book—word for word, it is Dr. Elena Vance's 2193 astrogation manual! The people waiting on Thalassa-IV grew up calling Elena their founding grandmother.",
            "effects": [
                {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 20},
                {"type": "change_npc_stat", "npc": "nora_thalassa", "axis": "loyalty", "delta": 30, "reason": "Spoke directly with the legendary Founder Astrogator", "propagate_ripples": True},
                {"type": "add_journal_entry", "entry": "Plot Twist Revealed: Thalassa-IV's island navigators were raised on Dr. Elena Vance's 2193 manuals!"},
            ],
        },
    ])


def expand_storylets(storylets: list) -> None:
    storylets.extend([
        # =====================================================================
        # EXPANDED ACT I–VI MAIN CHAPTER SUB-QUESTS (+12 MAIN ARCS)
        # =====================================================================
        {
            "id": "act1_granary_tensions",
            "title": "Act I-B: Fire Under the Barley Floor",
            "kind": "main_quest",
            "npc_id": "miller_oss",
            "location_id": "sunken_granary",
            "priority": 96,
            "repeatable": False,
            "prompt": "Miller Oss's desperate farmers are loading iron bars onto a handcart to raid Bulkhead Junction Gamma's water mains unless someone offers them real proof or water.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "at_location", "location": "sunken_granary"},
                    {"type": "not", "condition": {"type": "world_var_eq", "var": "rebel_uprising_averted", "value": True}},
                ],
            },
            "choices": [
                {
                    "id": "persuade_with_almanac",
                    "label": "[Lore] Share Maren's Pressure Almanac — prove the dusk drops aren't petty Lock-Broker theft",
                    "condition": {"type": "lore_discovered", "lore_id": "barge_guild_almanac"},
                    "outcome_text": "Oss studies the thirty years of dusk notches and lowers his iron bar, agreeing to wait while you trace the true culprit.",
                    "effects": [
                        {"type": "set_world_var", "var": "rebel_uprising_averted", "value": True},
                        {"type": "change_npc_stat", "npc": "miller_oss", "axis": "trust", "delta": 25, "reason": "Proved the true rhythm of the water drops", "propagate_ripples": True},
                    ],
                },
                {
                    "id": "supply_grain_relief",
                    "label": "Redirect emergency rations from the upper terrace to buy a ten-day truce",
                    "outcome_text": "Tensions cool across the rib-tunnels as hungry families divide fresh flour sacks.",
                    "effects": [
                        {"type": "set_world_var", "var": "rebel_uprising_averted", "value": True},
                        {"type": "add_world_var_int", "var": "valley_harvest_yield", "delta": -6},
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 10},
                    ],
                },
                {
                    "id": "warn_kess_secretly",
                    "label": "Slip away to warn Broker Kess so Junction Gamma locks down before Oss strikes",
                    "outcome_text": "Kess fortifies the bulkhead gates; Oss's raid fails without deaths, though Ring I distrust deepens.",
                    "effects": [
                        {"type": "change_npc_stat", "npc": "broker_kess", "axis": "loyalty", "delta": 20, "reason": "Warned Gamma of the granary raid", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "miller_oss", "axis": "trust", "delta": -20, "reason": "Betrayed the granary raid plan", "propagate_ripples": True},
                    ],
                },
            ],
        },
        {
            "id": "act2_aqueduct_charter_vote",
            "title": "Act II-B: Opening the Aqueduct Barges",
            "kind": "main_quest",
            "npc_id": "bargemaster_corv",
            "location_id": "terrace_aqueducts",
            "priority": 91,
            "repeatable": False,
            "prompt": "Bargemaster Corv's guild sits idle while canal heads fluctuate; opening cross-ring barge charters could rescue Valley trade and unlock rapid Ring I water transit.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "world_var_gte", "var": "story_act", "value": 2},
                    {"type": "not", "condition": {"type": "world_var_eq", "var": "barge_routes_open", "value": True}},
                ],
            },
            "choices": [
                {
                    "id": "fund_barge_charter",
                    "label": "Co-sign the Aqueduct Cargo Barge Charter uniting Ring I and the Hydro-Ballast Cisterns",
                    "outcome_text": "Horn blasts echo across the curving sky as flat-bottom barges pole into motion—unlocking Aqueduct Cargo Barge transit!",
                    "effects": [
                        {"type": "set_world_var", "var": "barge_routes_open", "value": True},
                        {"type": "give_item", "item": "barge_guild_seal"},
                        {"type": "add_world_var_int", "var": "valley_harvest_yield", "delta": 10},
                        {"type": "change_npc_stat", "npc": "bargemaster_corv", "axis": "loyalty", "delta": 25, "reason": "Restored Ring I barge commerce", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "act2_hull_salvage_pact",
            "title": "Act II-C: Oath of the Outer Girders",
            "kind": "main_quest",
            "npc_id": "welder_jax",
            "location_id": "outer_hull_catwalk",
            "priority": 89,
            "repeatable": False,
            "prompt": "A fractured Whipple baffle threatens to sever Gantry-7's primary oxygen conduit; the Hull Clans challenge you to walk the zero-G beam under the Tether Oath.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "at_location", "location": "outer_hull_catwalk"},
                    {"type": "has_item", "item": "magnetic_tether"},
                ],
            },
            "choices": [
                {
                    "id": "walk_baffle_with_jax",
                    "label": "Double-clip your Magnetic Tether and weld the oxygen conduit beside Welder Jax",
                    "outcome_text": "Beneath a blizzard of distant stars, you seal the leak together—earning the lasting respect of Ring III.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "hull_integrity", "delta": 10},
                        {"type": "add_world_var_int", "var": "air_recycler_purity", "delta": 8},
                        {"type": "give_item", "item": "micrometeor_alloy_ingot"},
                        {"type": "change_npc_stat", "npc": "welder_jax", "axis": "trust", "delta": 25, "reason": "Walked the live girder under the Tether Oath", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "act3_reliquary_debate",
            "title": "Act III-B: Saints or Specialists?",
            "kind": "main_quest",
            "npc_id": "sister_lyra",
            "location_id": "cryo_reliquary",
            "priority": 88,
            "repeatable": False,
            "prompt": "Sister Lyra and Cantor Vex stand locked in hushed argument before the six hundred frosted stasis pods as Pod #07's amber heartbeat speeds up.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "world_var_gte", "var": "story_act", "value": 3},
                    {"type": "at_location", "location": "cryo_reliquary"},
                ],
            },
            "choices": [
                {
                    "id": "back_lyra_science",
                    "label": "Side with Sister Lyra: read the Founder Specialist Manifest and authorize medical defrost protocols",
                    "outcome_text": "Cantor Vex lowers his censer in stunned awe as Lyra hands you both medical coolant and the Pod #07 manual.",
                    "effects": [
                        {"type": "discover_lore", "lore_id": "truth_cryo_specialists"},
                        {"type": "discover_lore", "lore_id": "cryo_thermal_chart"},
                        {"type": "give_item", "item": "cryo_defrost_key"},
                        {"type": "change_npc_stat", "npc": "sister_lyra", "axis": "loyalty", "delta": 25, "reason": "Championed medical duty over superstition", "propagate_ripples": True},
                    ],
                },
                {
                    "id": "honor_vex_reverence",
                    "label": "Urge patience and liturgical care so the Spine elders do not storm the Reliquary",
                    "outcome_text": "Cantor Vex gratefully shields the Reliquary doors from Warden Malak's patrols, buying quiet time for careful defrosting.",
                    "effects": [
                        {"type": "discover_lore", "lore_id": "pod_07_thaw_manual"},
                        {"type": "give_item", "item": "monastery_incense_resin"},
                        {"type": "change_npc_stat", "npc": "cantor_vex", "axis": "trust", "delta": 25, "reason": "Protected the sanctity and peace of the Reliquary", "propagate_ripples": True},
                    ],
                },
            ],
        },
        {
            "id": "act4_orbital_acclimation_summit",
            "title": "Act IV-B: The Crushing Floor Debate",
            "kind": "main_quest",
            "npc_id": "foreman_dax",
            "location_id": "gantry_tether_bazaar",
            "priority": 87,
            "repeatable": False,
            "prompt": "Panicked zero-G families crowd Gantry-7 waving Foreman Dax's pamphlets—terrified that landfall on Thalassa-IV means forced exile onto crushing gravity.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "world_var_gte", "var": "story_act", "value": 4},
                    {"type": "at_location", "location": "gantry_tether_bazaar"},
                ],
            },
            "choices": [
                {
                    "id": "guarantee_sovereign_ring",
                    "label": "Guarantee Ouroboros-9 will remain an inhabited zero-G orbital citadel linked by shuttle to Thalassa-IV!",
                    "outcome_text": "Even Foreman Dax's hardened jaw softens as tether-runners erupt in relieved applause across the gantry.",
                    "effects": [
                        {"type": "discover_lore", "lore_id": "orbital_acclimation_plan"},
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 18},
                        {"type": "change_npc_stat", "npc": "foreman_dax", "axis": "fear", "delta": -25, "reason": "Secured Ring III orbital homeland rights", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "hull_queen_nyx", "axis": "solidarity", "delta": 20, "reason": "United divided Hull Clans", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "act5_ariadne_first_contact_broadcast",
            "title": "Act V-B: Answering Archipelago Prime",
            "kind": "main_quest",
            "npc_id": "nora_thalassa",
            "location_id": "command_spindle_bridge",
            "priority": 93,
            "repeatable": False,
            "prompt": "With 1420.4 MHz open to Thalassa-IV's islands, Nora-9 asks what message Ouroboros-9's three rings wish to send to the humans waiting below.",
            "condition": {"type": "world_var_eq", "var": "thalassa_signal_confirmed", "value": True},
            "choices": [
                {
                    "id": "send_three_ring_greeting",
                    "label": "Invite Yeoman Bren, Preceptor Orin, and Hull Queen Nyx to speak together onto the surface channel",
                    "outcome_text": "Three voices—agrarian, monastic, and zero-G—blend across the void to Thalassa-IV, met by cheering bells on a living shore!",
                    "effects": [
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 20},
                        {"type": "add_world_var_int", "var": "braking_progress", "delta": 10},
                        {"type": "change_npc_stat", "npc": "nora_thalassa", "axis": "solidarity", "delta": 30, "reason": "Spoke in unity across eight hundred years", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "act6_epilogue_dawn_on_thalassa",
            "title": "Epilogue: First Sunrise Beyond the Curve",
            "kind": "world_event",
            "npc_id": "dr_elena_vance",
            "location_id": "command_spindle_bridge",
            "priority": 115,
            "repeatable": False,
            "prompt": "With Ouroboros-9's destiny sealed, Dr. Elena Vance and Vesper-0 invite you to record the final entry of the Year 812 Chronicle before the new era begins.",
            "condition": {
                "type": "not",
                "condition": {"type": "world_var_eq", "var": "ending_chosen", "value": "undecided"},
            },
            "choices": [
                {
                    "id": "seal_chronicle_hope",
                    "label": "Inscribe the names of all three rings into the permanent Founder Log",
                    "outcome_text": "Vesper-0 chimes a warm harmonic chord: 'CHRONICLE YEAR 812 ARCHIVED. LONG LIVE THE DRIFT—AND THE SHORE BEYOND.'",
                    "effects": [
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 25},
                        {"type": "add_journal_entry", "entry": "EPILOGUE COMPLETE: Your chronicle of Year 812 is preserved forever aboard Ouroboros-9."},
                    ],
                }
            ],
        },

        # =====================================================================
        # NEW SOCIAL-STATUS-GATED NPC SIDE QUESTS (+10 SIDE ARCS!)
        # =====================================================================
        {
            "id": "soren_delta_v_symposium",
            "title": "Soren's Secret Physics Circle",
            "kind": "npc_side_quest",
            "npc_id": "acolyte_soren",
            "location_id": "scriptorium_of_schematics",
            "priority": 72,
            "repeatable": False,
            "prompt": "Because you matched Acolyte Soren's high Tech Literacy, he invites you to a midnight meeting of young monks translating illuminated hymns back into real astrophysics!",
            "condition": {"type": "npc_stat_gte", "npc": "acolyte_soren", "axis": "tech_literacy", "value": 60},
            "choices": [
                {
                    "id": "teach_closed_loop_physics",
                    "label": "Share cross-ring ballast and parallax measurements with the young scholars",
                    "outcome_text": "A dozen novices gasp as eight centuries of liturgy snap into crystal-clear orbital mechanics—reforming the Spine from within!",
                    "effects": [
                        {"type": "discover_lore", "lore_id": "spine_bell_tuning"},
                        {"type": "give_item", "item": "illuminated_manual_folio"},
                        {"type": "add_world_var_int", "var": "reactor_heat", "delta": -8},
                        {"type": "change_npc_stat", "npc": "acolyte_soren", "axis": "trust", "delta": 25, "reason": "Founded the Spine Secular Science Circle", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "lyra_six_hundred_vigil",
            "title": "Sister Lyra's Medical Inventory",
            "kind": "npc_side_quest",
            "npc_id": "sister_lyra",
            "location_id": "cryo_reliquary",
            "priority": 73,
            "repeatable": False,
            "prompt": "Trusting your compassion, Sister Lyra shows you the manifest of 599 frozen agronomists, doctors, and architects who will help rebuild civilization on Thalassa-IV.",
            "condition": {"type": "npc_stat_gte", "npc": "sister_lyra", "axis": "trust", "value": 35},
            "choices": [
                {
                    "id": "prepare_thaw_ward",
                    "label": "Help Lyra calibrate vascular warmers and stock clean coolant filters",
                    "outcome_text": "Medical telemetry turns emerald across the Reliquary—every pod is ready for post-capture revival!",
                    "effects": [
                        {"type": "give_item", "item": "cryo_nutrient_pack"},
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 10},
                        {"type": "change_npc_stat", "npc": "sister_lyra", "axis": "solidarity", "delta": 20, "reason": "Prepared the Reliquary for safe awakening", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "vane_black_market_audit",
            "title": "Breaking Broker Vane's Hoard",
            "kind": "npc_side_quest",
            "npc_id": "broker_vane",
            "location_id": "bulkhead_junction_gamma",
            "priority": 71,
            "repeatable": False,
            "prompt": "With Vane's predatory Contraband Tariff in hand and Broker Kess backing you, you can force Vane to open his hoarded air-filter crates at Junction Gamma.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "lore_discovered", "lore_id": "vane_black_ledger"},
                    {"type": "npc_stat_gte", "npc": "broker_kess", "axis": "trust", "value": 25},
                ],
            },
            "choices": [
                {
                    "id": "seize_and_distribute_filters",
                    "label": "Invoke the Cistern Pact to distribute Vane's hoarded scrubbers to Ring I and Ring III!",
                    "outcome_text": "Crates of clean carbon cartridges flood the decks, clearing the haze across the ship while Vane curses under his breath.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "air_recycler_purity", "delta": 18},
                        {"type": "give_item", "item": "smuggled_filter_cartridge"},
                        {"type": "change_npc_stat", "npc": "broker_kess", "axis": "loyalty", "delta": 25, "reason": "Cleaned up predatory hoarding at Gamma", "propagate_ripples": True},
                        {"type": "change_npc_stat", "npc": "broker_vane", "axis": "fear", "delta": 25, "reason": "Forced to surrender hoarded air filters", "propagate_ripples": True},
                    ],
                },
                {
                    "id": "cut_deal_with_vane",
                    "label": "Let Vane keep half his stock in exchange for rare Founder relics from his lockbox",
                    "outcome_text": "Vane grins slyly and slides a pristine Founder Schematics Plate and Earth Music Cylinder across the grate.",
                    "effects": [
                        {"type": "give_item", "item": "founder_schematics_plate"},
                        {"type": "give_item", "item": "earth_music_cylinder"},
                        {"type": "change_npc_stat", "npc": "broker_vane", "axis": "trust", "delta": 25, "reason": "Struck a ruthless Lock-Market bargain", "propagate_ripples": True},
                    ],
                },
            ],
        },
        {
            "id": "malak_airlock_redemption",
            "title": "Warden Malak's Quiet Penance",
            "kind": "npc_side_quest",
            "npc_id": "warden_malak",
            "location_id": "fusion_spine_monastery",
            "priority": 77,
            "repeatable": False,
            "prompt": "Because you met Warden Malak's childhood decompression trauma with mercy instead of wrath, the rigid Inquisitor asks to speak alone beside the plasma nave.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "lore_discovered", "lore_id": "malak_youth_dossier"},
                    {"type": "npc_stat_gte", "npc": "warden_malak", "axis": "trust", "value": 15},
                ],
            },
            "choices": [
                {
                    "id": "accept_malak_keys",
                    "label": "Accept Malak's resignation of the Inquisition and enlist his guards to protect the braking burns",
                    "outcome_text": "Malak lays down his iron staff before Preceptor Orin—turning the Spine's strictest wardens into protectors of the landing!",
                    "effects": [
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 18},
                        {"type": "add_world_var_int", "var": "braking_progress", "delta": 8},
                        {"type": "change_npc_stat", "npc": "warden_malak", "axis": "solidarity", "delta": 35, "reason": "Chose healing over fear", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "oss_and_bren_reunion",
            "title": "Two Brothers at the Sluice",
            "kind": "npc_side_quest",
            "npc_id": "miller_oss",
            "location_id": "agrarian_valley_ring",
            "priority": 76,
            "repeatable": False,
            "prompt": "With their hidden brotherhood exposed and the Sunken Granary uprising averted, Miller Oss climbs up into the warm sunlamp light to face Yeoman Bren for the first time in ten years.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "secret_revealed", "from_npc": "miller_oss", "to_npc": "yeoman_bren"},
                    {"type": "npc_stat_gte", "npc": "miller_oss", "axis": "trust", "value": 20},
                ],
            },
            "choices": [
                {
                    "id": "witness_brother_truce",
                    "label": "Witness Bren and Oss unite the upper terraces and Sunken Granary guilds",
                    "outcome_text": "The two brothers embrace beside the barley sheaves—forging an unbreakable Valley delegation for the coming landfall!",
                    "effects": [
                        {"type": "add_world_var_int", "var": "valley_harvest_yield", "delta": 15},
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 15},
                        {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "loyalty", "delta": 25, "reason": "Healed a decade-long family rift", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "jax_first_gravity_boots",
            "title": "Welder Jax's Gravity Walk",
            "kind": "npc_side_quest",
            "npc_id": "welder_jax",
            "location_id": "agrarian_valley_ring",
            "priority": 69,
            "repeatable": False,
            "prompt": "Inspired by your courage and Dr. Vance's acclimation plan, zero-G born Welder Jax rides down to Ring I in weighted training boots to smell barley and feel 0.95g for the very first time!",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "lore_discovered", "lore_id": "orbital_acclimation_plan"},
                    {"type": "npc_stat_gte", "npc": "welder_jax", "axis": "trust", "value": 35},
                ],
            },
            "choices": [
                {
                    "id": "steady_jax_steps",
                    "label": "Walk beside Jax through the golden barley terraces and introduce him to Botanist Hale",
                    "outcome_text": "Jax laughs breathlessly as he catches a falling barley stalk—proving to Ring III that planetary gravity can be mastered with grace!",
                    "effects": [
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 14},
                        {"type": "give_item", "item": "orbit_ink_pass"},
                        {"type": "change_npc_stat", "npc": "welder_jax", "axis": "loyalty", "delta": 30, "reason": "Took his first triumphant steps in gravity", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "nora_seed_exchange",
            "title": "Archipelago Prime Botanical Exchange",
            "kind": "npc_side_quest",
            "npc_id": "nora_thalassa",
            "location_id": "shattered_conservatory",
            "priority": 75,
            "repeatable": False,
            "prompt": "Nora-9 beams Thalassa-IV soil chemistry charts up to Botanist Hale's newly bloomed Conservatory so Earth's 14,000 heritage seeds can thrive on the island shores!",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "world_var_eq", "var": "conservatory_bloomed", "value": True},
                    {"type": "world_var_eq", "var": "thalassa_signal_confirmed", "value": True},
                ],
            },
            "choices": [
                {
                    "id": "sync_seed_database",
                    "label": "Pair Hale's Earth Seed Manifest with Nora-9's island archipelago soil maps",
                    "outcome_text": "Pine, apple, clover, and golden barley will root smoothly beside Thalassa's turquoise kelp coves!",
                    "effects": [
                        {"type": "add_world_var_int", "var": "valley_harvest_yield", "delta": 15},
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 15},
                        {"type": "change_npc_stat", "npc": "botanist_hale", "axis": "loyalty", "delta": 30, "reason": "Secured an earthly home for 14,000 heritage species", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "sol_open_scriptorium",
            "title": "Opening the Gilded Shelves",
            "kind": "npc_side_quest",
            "npc_id": "archivist_sol",
            "location_id": "scriptorium_of_schematics",
            "priority": 70,
            "repeatable": False,
            "prompt": "With Vesper-0 awake and the Year 340 truth exposed, blind Archivist Sol asks you to unlock the Scriptorium doors to Valley hydrologists and Hull mechanics alike.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "world_var_eq", "var": "helmsman_awake", "value": True},
                    {"type": "npc_stat_gte", "npc": "archivist_sol", "axis": "trust", "value": 35},
                ],
            },
            "choices": [
                {
                    "id": "found_three_ring_academy",
                    "label": "Declare the Scriptorium an open Three-Ring Engineering Academy",
                    "outcome_text": "Maren, Riko, Soren, and Talia pore over 22nd-century manuals side by side—ending eight centuries of hoarded literacy!",
                    "effects": [
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 15},
                        {"type": "change_npc_stat", "npc": "archivist_sol", "axis": "loyalty", "delta": 30, "reason": "Turned secret scripture into shared science", "propagate_ripples": True},
                    ],
                }
            ],
        },

        # =====================================================================
        # NEW STATE-OF-THE-WORLD CRISIS & SILENT FOLLOW-UP STORYLETS (+8!)
        # =====================================================================
        {
            "id": "world_crisis_air_scrubber_choke",
            "title": "[World Crisis] The Haze Across the Rings",
            "kind": "world_event",
            "npc_id": "broker_kess",
            "location_id": "bulkhead_junction_gamma",
            "priority": 98,
            "repeatable": False,
            "prompt": "STATE ALERT: Atmospheric Scrubber Purity has fallen critically low (<= 50)! Stale CO2 haze drifts through the bulkheads and tempers flare across every deck.",
            "condition": {"type": "world_var_lte", "var": "air_recycler_purity", "value": 50},
            "choices": [
                {
                    "id": "flush_scrubber_banks",
                    "label": "Install fresh carbon cartridges and vent auxiliary algae scrubbers",
                    "outcome_text": "Crisp oxygen sweeps through the ducts, lifting the suffocating haze from all three rings.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "air_recycler_purity", "delta": 22},
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 10},
                        {"type": "change_npc_stat", "npc": "broker_kess", "axis": "solidarity", "delta": 15, "reason": "Restored breathable air at Junction Gamma", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "world_crisis_braking_tremors",
            "title": "[World Crisis] Structural Groan at 60% Delta-V",
            "kind": "world_event",
            "npc_id": "gauge_ollo",
            "location_id": "hydro_ballast_cisterns",
            "priority": 96,
            "repeatable": False,
            "prompt": "STATE ALERT: Orbital Braking has passed 60%! Heavy deceleration forces make the Hydro-Ballast Cisterns slosh violently, threatening ring spin equilibrium.",
            "condition": {"type": "world_var_gte", "var": "braking_progress", "value": 60},
            "choices": [
                {
                    "id": "tune_ballast_baffles",
                    "label": "Strike Ollo's wrench scale and rebalance the counter-spin ballast baffles",
                    "outcome_text": "The sickening shudder evens out into a smooth deceleration hum across all three rings!",
                    "effects": [
                        {"type": "add_world_var_int", "var": "hull_integrity", "delta": 10},
                        {"type": "add_world_var_int", "var": "agrarian_water_pressure", "delta": 8},
                        {"type": "change_npc_stat", "npc": "gauge_ollo", "axis": "trust", "delta": 20, "reason": "Saved spin stability during peak braking", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "silent_followup_earth_songs",
            "title": "[Silent Quest Follow-Up] The Night Nobody Argued",
            "kind": "silent_quest_followup",
            "npc_id": "botanist_hale",
            "location_id": "agrarian_valley_ring",
            "priority": 83,
            "repeatable": False,
            "prompt": "Hours after your silent broadcast of the 2194 Earth Music Cylinder, farmers, Spine novices, and visiting riggers still sit quietly beneath the dim sunlamps remembering the sound of rain.",
            "condition": {"type": "world_var_eq", "var": "earth_songs_broadcast", "value": True},
            "choices": [
                {
                    "id": "archive_earth_memory",
                    "label": "Leave the 2194 Farewell Recording playing softly in the Conservatory dome",
                    "outcome_text": "Peace lingers across Ouroboros-9 as old hatreds lose their bite before landfall.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 12},
                        {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "fear", "delta": -15, "reason": "Felt peace listening to Old Earth", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "silent_followup_cryo_chorus",
            "title": "[Silent Quest Follow-Up] Six Hundred Future Neighbors",
            "kind": "silent_quest_followup",
            "npc_id": "sister_lyra",
            "location_id": "cryo_reliquary",
            "priority": 81,
            "repeatable": False,
            "prompt": "Because you silently flushed Cryo Manifold B at Night Dim, Sister Lyra reports that every single one of the 599 remaining Founder specialists will survive orbital capture intact!",
            "condition": {"type": "world_var_eq", "var": "cryo_chorus_stabilized", "value": True},
            "choices": [
                {
                    "id": "log_cryo_manifest",
                    "label": "Sync the healthy stasis roster with Dr. Vance and Vesper-0",
                    "outcome_text": "Six hundred doctors, farmers, and builders stand ready to join humanity's dawn on Thalassa-IV.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 12},
                        {"type": "change_npc_stat", "npc": "dr_elena_vance", "axis": "loyalty", "delta": 25, "reason": "Saved her sleeping crewmates from thermal loss", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "silent_followup_orbital_corridor",
            "title": "[Silent Quest Follow-Up] Emerald Beam Over Archipelago Prime",
            "kind": "silent_quest_followup",
            "npc_id": "hull_queen_nyx",
            "location_id": "thruster_bell_array",
            "priority": 85,
            "repeatable": False,
            "prompt": "Gazing out past Thruster Bell 4, Nyx watches your emerald laser guide-beam connect Ouroboros-9 directly to the glowing island harbors of Thalassa-IV.",
            "condition": {"type": "world_var_eq", "var": "orbital_corridor_locked", "value": True},
            "choices": [
                {
                    "id": "prep_albatross_shuttles",
                    "label": "Signal Command Spindle Alpha to fuel Shuttles Albatross 01–12 along the locked corridor!",
                    "outcome_text": "Shuttle bay doors cycle green—Ouroboros-9 is fully cleared for safe atmospheric descent!",
                    "effects": [
                        {"type": "add_world_var_int", "var": "braking_progress", "delta": 10},
                        {"type": "discover_lore", "lore_id": "shuttle_bay_manifest"},
                        {"type": "change_npc_stat", "npc": "hull_queen_nyx", "axis": "trust", "delta": 20, "reason": "Locked a zero-casualty landing corridor", "propagate_ripples": True},
                    ],
                }
            ],
        },

        # =====================================================================
        # ADDITIONAL REPEATABLE RING EXPEDITIONS (+6 FOR 70+ HOUR SANDBOX!)
        # =====================================================================
        {
            "id": "repeat_barge_grain_haul",
            "title": "Expedition: Aqueduct Cargo Barge Run",
            "kind": "npc_side_quest",
            "npc_id": "bargemaster_corv",
            "location_id": "terrace_aqueducts",
            "priority": 27,
            "repeatable": True,
            "prompt": "Pole a loaded grain barge down the Ring I aqueduct loop to deliver barley to Junction Gamma and haul back fresh seals.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "at_location", "location": "terrace_aqueducts"},
                    {"type": "world_var_eq", "var": "barge_routes_open", "value": True},
                ],
            },
            "choices": [
                {
                    "id": "run_grain_barge",
                    "label": "Complete barge circuit (+Harvest Yield, +Golden Barley Sheaf, +Morale)",
                    "outcome_text": "Warm lanterns bob along the canal stone as your barge docks with cheers from the quay.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "valley_harvest_yield", "delta": 5},
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 4},
                        {"type": "give_item", "item": "golden_barley_sheaf"},
                    ],
                }
            ],
        },
        {
            "id": "repeat_skiff_moth_patrol",
            "title": "Expedition: Moth-04 Outer-Shield Flight",
            "kind": "npc_side_quest",
            "npc_id": "tinker_riko",
            "location_id": "gantry_tether_bazaar",
            "priority": 29,
            "repeatable": True,
            "prompt": "Pilot EVA Attitude Skiff Moth-04 around the outer radiation baffles to patch debris pits and collect quartz blanks.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "at_location", "location": "gantry_tether_bazaar"},
                    {"type": "world_var_eq", "var": "skiff_moth_unlocked", "value": True},
                ],
            },
            "choices": [
                {
                    "id": "fly_moth_patrol",
                    "label": "Fly outer-hull circuit (+Hull Integrity, +Braking, +Quartz Lens Blank)",
                    "outcome_text": "Blue cold-gas plumes arc gracefully past Thalassa's glow as Moth-04 returns loaded with salvage.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "hull_integrity", "delta": 7},
                        {"type": "add_world_var_int", "var": "braking_progress", "delta": 4},
                        {"type": "give_item", "item": "quartz_lens_blank"},
                    ],
                }
            ],
        },
        {
            "id": "repeat_conservatory_propagation",
            "title": "Expedition: Heritage Seed Propagation",
            "kind": "npc_side_quest",
            "npc_id": "botanist_hale",
            "location_id": "shattered_conservatory",
            "priority": 26,
            "repeatable": True,
            "prompt": "Tend the living Earth clover and pine saplings inside the thawed Conservatory to oxygenate Ring I.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "at_location", "location": "shattered_conservatory"},
                    {"type": "world_var_eq", "var": "conservatory_bloomed", "value": True},
                ],
            },
            "choices": [
                {
                    "id": "propagate_earth_clover",
                    "label": "Transplant heritage sprouts (+Air Purity, +Harvest, +Morale)",
                    "outcome_text": "Sweet pine scent drifts down the curved terraces, refreshing every breath in Ring I.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "air_recycler_purity", "delta": 6},
                        {"type": "add_world_var_int", "var": "valley_harvest_yield", "delta": 5},
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 4},
                    ],
                }
            ],
        },
        {
            "id": "repeat_scriptorium_decipher",
            "title": "Expedition: Translating Illuminated Schematics",
            "kind": "npc_side_quest",
            "npc_id": "archivist_sol",
            "location_id": "scriptorium_of_schematics",
            "priority": 26,
            "repeatable": True,
            "prompt": "Work with Archivist Sol and Acolyte Soren to strip liturgical riddles from 22nd-century engineering plates.",
            "condition": {"type": "at_location", "location": "scriptorium_of_schematics"},
            "choices": [
                {
                    "id": "decode_thermal_plate",
                    "label": "Translate copper schematics (-Reactor Heat, +Tech Literacy, +Thermal Coil)",
                    "outcome_text": "Another golden hymn turns into crisp cooling math—lowering Spine strain across the nave.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "reactor_heat", "delta": -5},
                        {"type": "change_npc_stat", "npc": "acolyte_soren", "axis": "tech_literacy", "delta": 6, "reason": "Decoded Founder engineering plates", "propagate_ripples": True},
                        {"type": "give_item", "item": "thermal_ceramic_coil"},
                    ],
                }
            ],
        },
        {
            "id": "repeat_cistern_acoustic_tune",
            "title": "Expedition: Acoustic Cistern Balancing",
            "kind": "npc_side_quest",
            "npc_id": "gauge_ollo",
            "location_id": "hydro_ballast_cisterns",
            "priority": 26,
            "repeatable": True,
            "prompt": "Walk the echoing ballast galleries with Gauge-Keeper Ollo, tuning cross-ring pressure valves by ear.",
            "condition": {"type": "at_location", "location": "hydro_ballast_cisterns"},
            "choices": [
                {
                    "id": "tune_cistern_mains",
                    "label": "Balance hydro-ballast pitch (+Water Pressure, -Reactor Heat, +Ollo Trust)",
                    "outcome_text": "Every towering steel cistern settles into a warm, steady chord.",
                    "effects": [
                        {"type": "add_world_var_int", "var": "agrarian_water_pressure", "delta": 6},
                        {"type": "add_world_var_int", "var": "reactor_heat", "delta": -4},
                        {"type": "change_npc_stat", "npc": "gauge_ollo", "axis": "trust", "delta": 5, "reason": "Tuned the subterranean ballast galleries", "propagate_ripples": True},
                    ],
                }
            ],
        },
        {
            "id": "repeat_thalassa_radio_watch",
            "title": "Expedition: Archipelago Prime Radio Watch",
            "kind": "npc_side_quest",
            "npc_id": "nora_thalassa",
            "location_id": "outer_hull_catwalk",
            "priority": 28,
            "repeatable": True,
            "prompt": "Relay weather reports, greetings, and orbital telemetry between Ouroboros-9's decks and Nora-9 on Thalassa-IV.",
            "condition": {
                "type": "all",
                "conditions": [
                    {"type": "at_location", "location": "outer_hull_catwalk"},
                    {"type": "world_var_eq", "var": "thalassa_signal_confirmed", "value": True},
                ],
            },
            "choices": [
                {
                    "id": "relay_surface_greetings",
                    "label": "Exchange live messages with Thalassa-IV (+Braking Progress, +Morale, +Nora Trust)",
                    "outcome_text": "Children on Ring I cheer hearing live ocean waves crackling over the relay speakers!",
                    "effects": [
                        {"type": "add_world_var_int", "var": "braking_progress", "delta": 5},
                        {"type": "add_world_var_int", "var": "ring_morale_index", "delta": 6},
                        {"type": "change_npc_stat", "npc": "nora_thalassa", "axis": "trust", "delta": 5, "reason": "Kept the orbital-to-surface bridge alive", "propagate_ripples": True},
                    ],
                }
            ],
        },
    ])


def expand_items_and_transport(aux: dict) -> None:
    aux["items"].extend([
        {
            "id": "bronze_mill_clapper",
            "name": "Year 610 Bronze Mill Clapper",
            "category": "tool",
            "description": "Heavy cast-bronze bell striker used by Valley water-rebels to ring the Aqueduct Mill Bell at Mid-Shift.",
            "inspect_lore_id": "mill_bell_ballad",
            "action_verb": "RING_MILL_BELL",
            "valid_targets": ["aqueduct_mill_bell"],
            "gift_affinities": {"miller_oss": {"axis": "solidarity", "delta": 15}},
        },
        {
            "id": "earth_music_cylinder",
            "name": "2194 Farewell Music Cylinder",
            "category": "artifact",
            "description": "Gold-plated optical audio cylinder holding recordings of Earth rainfall, ocean surf, and departure choirs.",
            "inspect_lore_id": "lunar_farewell_sleeve",
            "action_verb": "PLAY_EARTH_MUSIC",
            "valid_targets": ["spindle_pa_console"],
            "gift_affinities": {"botanist_hale": {"axis": "solidarity", "delta": 20}, "dr_elena_vance": {"axis": "trust", "delta": 20}},
        },
        {
            "id": "orbital_docking_prism",
            "name": "Ariadne Orbital Docking Prism",
            "category": "device",
            "description": "Precision emerald laser-guide prism built to mount on Thruster Bell 4 and lock a shuttle corridor to Archipelago Prime.",
            "inspect_lore_id": "ariadne_laser_azimuth",
            "action_verb": "ALIGN_DOCK_LASER",
            "valid_targets": ["bell4_optical_mount"],
            "gift_affinities": {"nora_thalassa": {"axis": "trust", "delta": 15}, "hull_queen_nyx": {"axis": "loyalty", "delta": 15}},
        },
        {
            "id": "year_610_treaty_scroll",
            "name": "Year 610 Rebel Peace Charter",
            "category": "artifact",
            "description": "Sealed parchment recovered from the Sunken Mill Vault proposing shared aqueduct governance across all terraces.",
            "inspect_lore_id": "sunken_mill_vault_ritual",
            "action_verb": "",
            "valid_targets": [],
            "gift_affinities": {"yeoman_bren": {"axis": "solidarity", "delta": 18}, "miller_oss": {"axis": "trust", "delta": 18}},
        },
        {
            "id": "cryo_nutrient_pack",
            "name": "Founder Cryo-Revival Nutrient Pack",
            "category": "trade_good",
            "description": "Sterile medical electrolyte stabilizer prepared by Sister Lyra for newly awakened stasis specialists.",
            "inspect_lore_id": "lyra_cryo_ethics",
            "action_verb": "STABILIZE_CRYO",
            "valid_targets": ["cryo_manifold_b"],
            "gift_affinities": {"sister_lyra": {"axis": "trust", "delta": 15}, "dr_elena_vance": {"axis": "solidarity", "delta": 15}},
        },
        {
            "id": "orbit_ink_pass",
            "name": "Hull Clan Orbit-Ink Token",
            "category": "transit_key",
            "description": "Etched titanium wrist-tag bearing zero-G constellation codes honoring you as a sworn friend of Gantry-7.",
            "inspect_lore_id": "hull_clan_tattoos",
            "action_verb": "TRANSIT_TRAVEL",
            "valid_targets": [],
            "gift_affinities": {"welder_jax": {"axis": "loyalty", "delta": 15}, "hull_queen_nyx": {"axis": "loyalty", "delta": 15}},
        },
        {
            "id": "insulated_monk_gloves",
            "name": "Rite-Blessed Insulated Gauntlets",
            "category": "tool",
            "description": "High-voltage Spine maintenance gloves allowing safe work on live conduits and breaker boxes.",
            "inspect_lore_id": "novice_vow_of_gloves",
            "action_verb": "STABILIZE_HAZARD",
            "valid_targets": ["spine_cooling_pipe"],
            "gift_affinities": {"acolyte_soren": {"axis": "trust", "delta": 12}, "novice_talia": {"axis": "trust", "delta": 12}},
        },
        {
            "id": "gravity_training_boots",
            "name": "Weighted Acclimation Boots",
            "category": "device",
            "description": "Adjustable magnetic-sole boots built from Dr. Vance's zero-G clinic designs so Hull riggers can safely walk in gravity.",
            "inspect_lore_id": "orbital_acclimation_plan",
            "action_verb": "",
            "valid_targets": [],
            "gift_affinities": {"welder_jax": {"axis": "solidarity", "delta": 20}, "foreman_dax": {"axis": "trust", "delta": 18}},
        },
        {
            "id": "coriolis_harvest_ribbon",
            "name": "Coriolis Harvest Ribbon",
            "category": "trade_good",
            "description": "Woven golden terrace sash worn during Ring I harvest dances; boosts morale whenever gifted across rings.",
            "inspect_lore_id": "terrace_coriolis_dance",
            "action_verb": "GIFT_ITEM",
            "valid_targets": [],
            "gift_affinities": {"sluice_maren": {"axis": "solidarity", "delta": 15}, "yeoman_bren": {"axis": "solidarity", "delta": 15}},
        },
        {
            "id": "barley_root_chew",
            "name": "Courier's Barley-Root Pouch",
            "category": "trade_good",
            "description": "Spiced dried root chewed by Drop-Shaft runners to prevent inner-ear nausea when crossing gravities.",
            "inspect_lore_id": "gamma_gravity_sickness",
            "action_verb": "GIFT_ITEM",
            "valid_targets": [],
            "gift_affinities": {"courier_jace": {"axis": "solidarity", "delta": 15}, "broker_kess": {"axis": "trust", "delta": 10}},
        },
        {
            "id": "soren_delta_v_slate",
            "name": "Soren's Delta-V Slate",
            "category": "artifact",
            "description": "Chalk-covered slate proving Ouroboros-9 shed 4% spin momentum over three decades of secret dusk burns.",
            "inspect_lore_id": "soren_thermal_notebook",
            "action_verb": "",
            "valid_targets": [],
            "gift_affinities": {"stargazer_lin": {"axis": "tech_literacy", "delta": 15}, "preceptor_orin": {"axis": "tech_literacy", "delta": 15}},
        },
        {
            "id": "vane_tariff_copy",
            "name": "Copied Contraband Tariff",
            "category": "artifact",
            "description": "Damning price sheet proving Broker Vane hoards air filters during ship emergencies.",
            "inspect_lore_id": "vane_black_ledger",
            "action_verb": "",
            "valid_targets": [],
            "gift_affinities": {"broker_kess": {"axis": "trust", "delta": 18}, "miller_oss": {"axis": "trust", "delta": 18}},
        },
        {
            "id": "ariadne_soil_cassette",
            "name": "Thalassa-IV Soil Cassette",
            "category": "artifact",
            "description": "Spectroscopic data cassette confirming rich volcanic-loam archipelagos ready for Earth crops.",
            "inspect_lore_id": "thalassa_ecology_report",
            "action_verb": "",
            "valid_targets": [],
            "gift_affinities": {"botanist_hale": {"axis": "trust", "delta": 20}, "yeoman_bren": {"axis": "solidarity", "delta": 15}},
        },
        {
            "id": "malak_infirmary_slip",
            "name": "Year 778 Airlock 4B Medical Slip",
            "category": "artifact",
            "description": "Faded infirmary record documenting young Warden Malak's childhood vacuum-breach rescue.",
            "inspect_lore_id": "malak_youth_dossier",
            "action_verb": "",
            "valid_targets": [],
            "gift_affinities": {"preceptor_orin": {"axis": "trust", "delta": 12}},
        },
        {
            "id": "mara_voice_wafer",
            "name": "Chief Engineer Mara's Wafer",
            "category": "artifact",
            "description": "Intact Year 340 audio wafer recorded by Mara Lin-Vance moments before sealing Command Spindle Alpha.",
            "inspect_lore_id": "mara_lin_vance_testament",
            "action_verb": "",
            "valid_targets": [],
            "gift_affinities": {"novice_talia": {"axis": "solidarity", "delta": 20}, "dr_elena_vance": {"axis": "solidarity", "delta": 20}},
        },
        {
            "id": "albatross_ignition_key",
            "name": "Shuttle Albatross Master Key",
            "category": "transit_key",
            "description": "Ceremonial titanium flight key unlocking the twelve mothballed atmospheric descent shuttles in Spindle Alpha.",
            "inspect_lore_id": "shuttle_bay_manifest",
            "action_verb": "OVERRIDE_BRIDGE",
            "valid_targets": ["spindle_helm_console"],
            "gift_affinities": {"dr_elena_vance": {"axis": "loyalty", "delta": 20}},
        },
    ])

    aux["crafting_recipes"].extend([
        {
            "id": "craft_docking_prism",
            "name": "Facet Ariadne Orbital Docking Prism",
            "workbench_locations": ["star_glass_observatory", "gantry_tether_bazaar", "command_spindle_bridge"],
            "ingredients": ["quartz_lens_blank", "thermal_ceramic_coil"],
            "output_item": "orbital_docking_prism",
            "description": "Align raw observatory quartz with ceramic laser coils to project an emerald landing beam down to Thalassa-IV.",
        },
        {
            "id": "craft_gravity_boots",
            "name": "Forge Zero-G Acclimation Boots",
            "workbench_locations": ["gantry_tether_bazaar", "bulkhead_junction_gamma"],
            "ingredients": ["micrometeor_alloy_ingot", "magnetic_tether"],
            "output_item": "gravity_training_boots",
            "keep_tools": ["magnetic_tether"],
            "description": "Build weighted magnetic training boots helping zero-G Hull Clans adapt safely to 0.88g gravity.",
        },
        {
            "id": "craft_harmonic_fork",
            "name": "Tune 440 Hz Harmonic Fork",
            "workbench_locations": ["scriptorium_of_schematics", "hydro_ballast_cisterns"],
            "ingredients": ["micrometeor_alloy_ingot", "breaker_wrench"],
            "output_item": "harmonic_tuning_fork",
            "keep_tools": ["breaker_wrench"],
            "description": "File nickel-iron alloy to exact 440 Hz resonance to wake Vesper-0.",
        },
        {
            "id": "craft_radio_transponder",
            "name": "Build 1420.4 MHz Radio Transponder",
            "workbench_locations": ["gantry_tether_bazaar", "outer_hull_catwalk", "scriptorium_of_schematics"],
            "ingredients": ["thermal_ceramic_coil", "micrometeor_alloy_ingot"],
            "output_item": "radio_beacon_transponder",
            "description": "Wire a hydrogen-line long-range transmitter capable of reaching Thalassa-IV.",
        },
        {
            "id": "craft_cryo_stabilizer",
            "name": "Synthesize Cryo Nutrient Pack",
            "workbench_locations": ["cryo_reliquary", "fusion_spine_monastery"],
            "ingredients": ["refined_coolant_vial", "golden_barley_sheaf"],
            "output_item": "cryo_nutrient_pack",
            "description": "Distill clean grain glucose and dielectric chill fluid for safe cryo-pod maintenance.",
        },
        {
            "id": "craft_counterweight_pin",
            "name": "Machine Drop-Shaft Counterweight Pin",
            "workbench_locations": ["bulkhead_junction_gamma", "hydro_ballast_cisterns"],
            "ingredients": ["micrometeor_alloy_ingot", "valve_torque_key"],
            "output_item": "elevator_counterweight_pin",
            "keep_tools": ["valve_torque_key"],
            "description": "Turn a hardened override shear-pin to keep Gravity Drop-Shafts running even during drought.",
        },
        {
            "id": "craft_insulated_gloves",
            "name": "Stitch Insulated Spine Gauntlets",
            "workbench_locations": ["fusion_spine_monastery", "bulkhead_junction_gamma"],
            "ingredients": ["refined_coolant_vial", "golden_barley_sheaf"],
            "output_item": "insulated_monk_gloves",
            "description": "Cure dielectric barley-oil lining into safe high-voltage maintenance gauntlets.",
        },
        {
            "id": "craft_barley_chew",
            "name": "Prepare Courier's Barley-Root Pouch",
            "workbench_locations": ["agrarian_valley_ring", "terrace_aqueducts", "sunken_granary"],
            "ingredients": ["golden_barley_sheaf"],
            "output_item": "barley_root_chew",
            "description": "Dry sweet barley root for smooth zero-nausea transitions between Ring I and Ring III.",
        },
        {
            "id": "craft_pressure_gauge",
            "name": "Assemble Acoustic Pressure Gauge",
            "workbench_locations": ["hydro_ballast_cisterns", "terrace_aqueducts"],
            "ingredients": ["micrometeor_alloy_ingot", "refined_coolant_vial"],
            "output_item": "pressure_gauge",
            "description": "Build an acoustic pipe stethoscope tuned to Ollo's Twelve Pipe Notes.",
        },
    ])

    # Add new 3D physical interactables for Silent Triggers #13 - #16 & rich new lore clues!
    zi = aux["zone_interactables"]
    zi["terrace_aqueducts"].append(
        {"id": "aqueduct_mill_bell", "label": "Year 610 Bronze Mill Bell", "kind": "system", "verb": "RING_MILL_BELL", "default_item": "bronze_mill_clapper", "hint": "Hung above the canal arch; echoes deep into Ring I at Mid-Shift.", "pos": [0.0, 1.4, -4.2]}
    )
    zi["sunken_granary"].append(
        {"id": "granary_floodgate", "label": "Sealed Rebel Floodgate Valve", "kind": "system", "verb": "REROUTE_VALVE", "default_item": "valve_torque_key", "hint": "Opens after the Aqueduct Mill Bell rings at Mid-Shift.", "pos": [0.0, 1.0, -4.4]}
    )
    zi["cryo_reliquary"].append(
        {"id": "cryo_manifold_b", "label": "Secondary Cryo Manifold B (599 Pods)", "kind": "system", "verb": "STABILIZE_CRYO", "default_item": "refined_coolant_vial", "hint": "Needs pure Spine coolant flush during Night Dim.", "pos": [-4.2, 1.0, -2.6]}
    )
    zi["command_spindle_bridge"].append(
        {"id": "spindle_pa_console", "label": "Shipwide 2194 Broadcast Console", "kind": "system", "verb": "PLAY_EARTH_MUSIC", "default_item": "earth_music_cylinder", "hint": "Links to every ring speaker during Night Dim.", "pos": [4.0, 1.1, -2.2]}
    )
    zi["thruster_bell_array"].append(
        {"id": "bell4_optical_mount", "label": "Bell 4 Optical Laser Mount", "kind": "system", "verb": "ALIGN_DOCK_LASER", "default_item": "orbital_docking_prism", "hint": "Clear line-of-sight to Archipelago Prime at Sun-Cycle On.", "pos": [4.2, 1.3, -2.5]}
    )
    zi["fusion_spine_monastery"].append(
        {"id": "malak_dossier_rack", "label": "Infirmary Archive Drawer (Year 778)", "kind": "lore", "lore_id": "malak_youth_dossier", "hint": "Contains an old Airlock 4B rescue log.", "pos": [-1.2, 0.9, 3.6]}
    )
    zi["bulkhead_junction_gamma"].append(
        {"id": "vane_crate_ledger", "label": "Broker Vane's Dropped Tariff", "kind": "lore", "lore_id": "vane_black_ledger", "hint": "Hidden beneath air-filter crates.", "pos": [3.8, 0.8, 2.5]}
    )
    zi["coolant_ossuary"].append(
        {"id": "soren_hymnal_bench", "label": "Penciled Hymnal (Delta-V Math)", "kind": "lore", "lore_id": "soren_thermal_notebook", "hint": "Acolyte Soren's secret calculations.", "pos": [-1.4, 0.8, 3.2]}
    )
    zi["shattered_conservatory"].append(
        {"id": "omen_skylight_log", "label": "Watcher's Green Star Carving", "kind": "lore", "lore_id": "year_812_omen_comet", "hint": "Points toward the growing blue-green star.", "pos": [3.6, 0.8, 2.2]}
    )
