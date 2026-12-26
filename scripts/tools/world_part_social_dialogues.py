"""18 Named NPCs with 4-slot schedules, action reactions, 32 relations (6 hidden), and 20 branching dialogues."""


def build_social() -> dict:
    npcs = [
        # --- RING I: VALLEY YEOMEN ---
        {
            "id": "yeoman_bren",
            "name": "Yeoman Bren",
            "role": "Valley Irrigation Steward",
            "faction_id": "valley_yeomen",
            "location_id": "agrarian_valley_ring",
            "schedule": {
                "sun_cycle_on": "agrarian_valley_ring",
                "mid_shift": "terrace_aqueducts",
                "dusk_calibration": "agrarian_valley_ring",
                "night_dim": "sunken_granary",
            },
            "bio": "Stubborn agrarian leader trying to keep terraced crops alive through mysterious pressure drops—while hiding a desperate smuggler debt.",
            "initial_stats": {"solidarity": 25, "trust": 15, "tech_literacy": 5, "fear": 10, "loyalty": 20},
            "belief_lore_id": "ballad_iron_crown",
            "action_reactions": [
                {
                    "verb": "KILL_SUNLAMP",
                    "item_filter": None,
                    "location_filter": "agrarian_valley_ring",
                    "must_be_present": True,
                    "axis": "fear",
                    "delta": 10,
                    "memory_note": "Watched you kill a Valley sunlamp during dusk calibration",
                },
                {
                    "verb": "ALIGN_PRISM",
                    "item_filter": None,
                    "location_filter": "shattered_conservatory",
                    "must_be_present": False,
                    "axis": "solidarity",
                    "delta": 25,
                    "memory_note": "Heard that you restored living green shoots inside the Shattered Conservatory",
                },
                {
                    "verb": "REROUTE_VALVE",
                    "item_filter": "valve_torque_key",
                    "location_filter": "hydro_ballast_cisterns",
                    "must_be_present": False,
                    "axis": "trust",
                    "delta": 20,
                    "memory_note": "Felt fresh ballast water surge through the Valley canals after you opened Valve C-9",
                },
            ],
        },
        {
            "id": "sluice_maren",
            "name": "Sluice-Daughter Maren",
            "role": "Aqueduct Hydrologist",
            "faction_id": "valley_yeomen",
            "location_id": "terrace_aqueducts",
            "schedule": {
                "sun_cycle_on": "terrace_aqueducts",
                "mid_shift": "hydro_ballast_cisterns",
                "dusk_calibration": "terrace_aqueducts",
                "night_dim": "agrarian_valley_ring",
            },
            "bio": "Sharp-eyed young hydrologist measuring water drops by candle-wax notches; suspects the pressure loss follows a precise clock.",
            "initial_stats": {"solidarity": 20, "trust": 20, "tech_literacy": 25, "fear": 5, "loyalty": 15},
            "belief_lore_id": "barge_guild_almanac",
            "action_reactions": [
                {
                    "verb": "REROUTE_VALVE",
                    "item_filter": None,
                    "location_filter": None,
                    "must_be_present": False,
                    "axis": "tech_literacy",
                    "delta": 15,
                    "memory_note": "Impressed by your practical mastery of the ship's hydraulic mains",
                }
            ],
        },
        {
            "id": "botanist_hale",
            "name": "Botanist Hale",
            "role": "Keeper of the Shattered Conservatory",
            "faction_id": "valley_yeomen",
            "location_id": "shattered_conservatory",
            "schedule": {
                "sun_cycle_on": "shattered_conservatory",
                "mid_shift": "shattered_conservatory",
                "dusk_calibration": "agrarian_valley_ring",
                "night_dim": "shattered_conservatory",
            },
            "bio": "Elderly seed-keeper who hums pre-Schism rhymes naming vanished Earth trees and dreams of smelling real rain.",
            "initial_stats": {"solidarity": 15, "trust": 20, "tech_literacy": 20, "fear": 5, "loyalty": 10},
            "belief_lore_id": "earth_seed_manifest",
            "action_reactions": [
                {
                    "verb": "ALIGN_PRISM",
                    "item_filter": "sunlamp_prism_lens",
                    "location_filter": "shattered_conservatory",
                    "must_be_present": True,
                    "axis": "trust",
                    "delta": 35,
                    "memory_note": "Wept with joy as you awakened the eight-century-old Earth seed beds",
                }
            ],
        },
        {
            "id": "bargemaster_corv",
            "name": "Bargemaster Corv",
            "role": "Aqueduct Barge Guildmaster",
            "faction_id": "valley_yeomen",
            "location_id": "terrace_aqueducts",
            "schedule": {
                "sun_cycle_on": "terrace_aqueducts",
                "mid_shift": "terrace_aqueducts",
                "dusk_calibration": "sunken_granary",
                "night_dim": "terrace_aqueducts",
            },
            "bio": "Weathered captain of Ring I's grain barges; controls heavy waterborne transit and remembers every drought mark on the canal stones.",
            "initial_stats": {"solidarity": 15, "trust": 10, "tech_literacy": 10, "fear": 10, "loyalty": 20},
            "belief_lore_id": "ballad_iron_crown",
            "action_reactions": [
                {
                    "verb": "TRANSIT_TRAVEL",
                    "item_filter": None,
                    "location_filter": "terrace_aqueducts",
                    "must_be_present": True,
                    "axis": "solidarity",
                    "delta": 8,
                    "memory_note": "Saw you rely on the Aqueduct Barge Guild for ring transit",
                }
            ],
        },

        # --- RING II: ORDER OF THE FUSION SPINE ---
        {
            "id": "preceptor_orin",
            "name": "Preceptor Orin",
            "role": "High Maintenance Monk",
            "faction_id": "spine_monks",
            "location_id": "fusion_spine_monastery",
            "schedule": {
                "sun_cycle_on": "fusion_spine_monastery",
                "mid_shift": "scriptorium_of_schematics",
                "dusk_calibration": "outer_hull_catwalk",
                "night_dim": "fusion_spine_monastery",
            },
            "bio": "Serene keeper of the Fusion Spine who understands far more physics than he admits in sermons—and secretly steers the ship toward landfall.",
            "initial_stats": {"solidarity": 10, "trust": 10, "tech_literacy": 40, "fear": 5, "loyalty": 15},
            "belief_lore_id": "monastery_liturgy_scroll",
            "action_reactions": [
                {
                    "verb": "TUNE_RELAY",
                    "item_filter": "harmonic_tuning_fork",
                    "location_filter": "scriptorium_of_schematics",
                    "must_be_present": False,
                    "axis": "tech_literacy",
                    "delta": 25,
                    "memory_note": "Learned you awakened Vesper-0's dormant diagnostic relay",
                },
                {
                    "verb": "DAMPEN_THRUSTER",
                    "item_filter": "coolant_shunt_regulator",
                    "location_filter": "thruster_bell_array",
                    "must_be_present": False,
                    "axis": "trust",
                    "delta": 30,
                    "memory_note": "Deeply grateful that you eliminated harmonic shear on Thruster Bell 4",
                },
            ],
        },
        {
            "id": "warden_malak",
            "name": "Warden Malak",
            "role": "Inquisitor of the Eternal Drift",
            "faction_id": "spine_monks",
            "location_id": "fusion_spine_monastery",
            "schedule": {
                "sun_cycle_on": "fusion_spine_monastery",
                "mid_shift": "coolant_ossuary",
                "dusk_calibration": "bulkhead_junction_gamma",
                "night_dim": "fusion_spine_monastery",
            },
            "bio": "Severe guardian of monastic orthodoxy who believes stopping the ship will doom humanity—and secretly pays hull saboteurs to preserve Eternal Drift.",
            "initial_stats": {"solidarity": -10, "trust": -5, "tech_literacy": 20, "fear": 25, "loyalty": 30},
            "belief_lore_id": "sermon_poisoned_sluice",
            "action_reactions": [
                {
                    "verb": "SPLICE_BLACKBOX",
                    "item_filter": None,
                    "location_filter": "coolant_ossuary",
                    "must_be_present": False,
                    "axis": "fear",
                    "delta": 30,
                    "memory_note": "Enraged and shaken after you broadcast the unedited Year 340 Blackbox",
                },
                {
                    "verb": "DEFROST_CRYO",
                    "item_filter": None,
                    "location_filter": "cryo_reliquary",
                    "must_be_present": False,
                    "axis": "trust",
                    "delta": -25,
                    "memory_note": "Condemned you as a heretic for disturbing a Sleeping Saint",
                },
            ],
        },
        {
            "id": "archivist_sol",
            "name": "Archivist Sol",
            "role": "Blind Keeper of the Scriptorium",
            "faction_id": "spine_monks",
            "location_id": "scriptorium_of_schematics",
            "schedule": {
                "sun_cycle_on": "scriptorium_of_schematics",
                "mid_shift": "scriptorium_of_schematics",
                "dusk_calibration": "fusion_spine_monastery",
                "night_dim": "scriptorium_of_schematics",
            },
            "bio": "Orin's estranged blind mentor who reads copper-embossed manuals by fingertip and carries heavy guilt over hiding the Year 340 truth.",
            "initial_stats": {"solidarity": 5, "trust": 10, "tech_literacy": 55, "fear": 15, "loyalty": 10},
            "belief_lore_id": "tale_mute_ghost",
            "action_reactions": [
                {
                    "verb": "TUNE_RELAY",
                    "item_filter": "harmonic_tuning_fork",
                    "location_filter": "scriptorium_of_schematics",
                    "must_be_present": True,
                    "axis": "trust",
                    "delta": 30,
                    "memory_note": "Trembled with awe hearing Vesper-0 speak again after centuries",
                }
            ],
        },
        {
            "id": "novice_talia",
            "name": "Novice Talia",
            "role": "Junior Coolant Acolyte",
            "faction_id": "spine_monks",
            "location_id": "coolant_ossuary",
            "schedule": {
                "sun_cycle_on": "fusion_spine_monastery",
                "mid_shift": "coolant_ossuary",
                "dusk_calibration": "bulkhead_junction_gamma",
                "night_dim": "scriptorium_of_schematics",
            },
            "bio": "Compassionate young novice who sneaks schematic copies down to Valley hydrologists; wears a silver hexagonal locket from the First Watch.",
            "initial_stats": {"solidarity": 25, "trust": 20, "tech_literacy": 30, "fear": 15, "loyalty": 5},
            "belief_lore_id": "liturgy_of_containment",
            "action_reactions": [
                {
                    "verb": "SPLICE_BLACKBOX",
                    "item_filter": None,
                    "location_filter": "coolant_ossuary",
                    "must_be_present": False,
                    "axis": "solidarity",
                    "delta": 25,
                    "memory_note": "Found courage to speak out for the Valley after the Year 340 truth surfaced",
                }
            ],
        },
        {
            "id": "cantor_vex",
            "name": "Cantor Vex",
            "role": "Reliquary Cryo-Keeper",
            "faction_id": "spine_monks",
            "location_id": "cryo_reliquary",
            "schedule": {
                "sun_cycle_on": "cryo_reliquary",
                "mid_shift": "cryo_reliquary",
                "dusk_calibration": "cryo_reliquary",
                "night_dim": "fusion_spine_monastery",
            },
            "bio": "Devout keeper of the 600 frost-rimmed stasis pods, unsettled by Pod #07's sudden amber heartbeat.",
            "initial_stats": {"solidarity": 5, "trust": 10, "tech_literacy": 15, "fear": 20, "loyalty": 25},
            "belief_lore_id": "hymn_sleeping_saints",
            "action_reactions": [
                {
                    "verb": "DEFROST_CRYO",
                    "item_filter": "cryo_defrost_key",
                    "location_filter": "cryo_reliquary",
                    "must_be_present": True,
                    "axis": "fear",
                    "delta": 20,
                    "memory_note": "Fell to his knees as Pod #07 opened and a living Founder stepped out",
                }
            ],
        },

        # --- RING III: ZERO-G HULL CLANS ---
        {
            "id": "hull_queen_nyx",
            "name": "Nyx of the Tether",
            "role": "Outer-Hull Scavenger Lead",
            "faction_id": "hull_scavengers",
            "location_id": "outer_hull_catwalk",
            "schedule": {
                "sun_cycle_on": "outer_hull_catwalk",
                "mid_shift": "gantry_tether_bazaar",
                "dusk_calibration": "outer_hull_catwalk",
                "night_dim": "star_glass_observatory",
            },
            "bio": "Sharp zero-G navigator who reads star-drift through cracked visor glass and silently coordinates braking burns with Preceptor Orin.",
            "initial_stats": {"solidarity": 20, "trust": 10, "tech_literacy": 35, "fear": 0, "loyalty": 10},
            "belief_lore_id": "hull_clan_tether_oath",
            "action_reactions": [
                {
                    "verb": "TETHER_SALVAGE",
                    "item_filter": "magnetic_tether",
                    "location_filter": "outer_hull_catwalk",
                    "must_be_present": False,
                    "axis": "loyalty",
                    "delta": 12,
                    "memory_note": "Respected your steady nerves salvaging micrometeorite ore on the outer girders",
                },
                {
                    "verb": "BROADCAST_BEACON",
                    "item_filter": "radio_beacon_transponder",
                    "location_filter": "outer_hull_catwalk",
                    "must_be_present": False,
                    "axis": "trust",
                    "delta": 30,
                    "memory_note": "Heard the impossible living return ping from Thalassa-IV's surface",
                },
            ],
        },
        {
            "id": "foreman_dax",
            "name": "Foreman Dax",
            "role": "Gantry-7 Salvage Boss",
            "faction_id": "hull_scavengers",
            "location_id": "gantry_tether_bazaar",
            "schedule": {
                "sun_cycle_on": "gantry_tether_bazaar",
                "mid_shift": "thruster_bell_array",
                "dusk_calibration": "gantry_tether_bazaar",
                "night_dim": "thruster_bell_array",
            },
            "bio": "Scarred zero-G veteran terrified planetary gravity will crush hull-born kids; secretly cutting Bell 4 struts for Warden Malak.",
            "initial_stats": {"solidarity": 5, "trust": 0, "tech_literacy": 30, "fear": 20, "loyalty": 15},
            "belief_lore_id": "zero_g_gravity_fear_tract",
            "action_reactions": [
                {
                    "verb": "DAMPEN_THRUSTER",
                    "item_filter": None,
                    "location_filter": "thruster_bell_array",
                    "must_be_present": False,
                    "axis": "fear",
                    "delta": 25,
                    "memory_note": "Realized his sabotage of Thruster Bell 4 had been undone",
                }
            ],
        },
        {
            "id": "stargazer_lin",
            "name": "Stargazer Lin",
            "role": "Quiet Cartographer",
            "faction_id": "hull_scavengers",
            "location_id": "star_glass_observatory",
            "schedule": {
                "sun_cycle_on": "star_glass_observatory",
                "mid_shift": "gantry_tether_bazaar",
                "dusk_calibration": "star_glass_observatory",
                "night_dim": "star_glass_observatory",
            },
            "bio": "Obsessive zero-G astronomer etching Vespera's growing crescent onto quartz plates, desperate for someone to believe the sky isn't painted.",
            "initial_stats": {"solidarity": 15, "trust": 20, "tech_literacy": 45, "fear": 5, "loyalty": 10},
            "belief_lore_id": "vespera_transit_table",
            "action_reactions": [
                {
                    "verb": "CHART_PARALLAX",
                    "item_filter": "vesper_star_chart",
                    "location_filter": "star_glass_observatory",
                    "must_be_present": True,
                    "axis": "trust",
                    "delta": 35,
                    "memory_note": "Celebrated with you when the 800-year-old star chart proved Thalassa-IV's approach",
                }
            ],
        },
        {
            "id": "tinker_riko",
            "name": "Tinker Riko",
            "role": "EVA Skiff Mechanic",
            "faction_id": "hull_scavengers",
            "location_id": "gantry_tether_bazaar",
            "schedule": {
                "sun_cycle_on": "gantry_tether_bazaar",
                "mid_shift": "gantry_tether_bazaar",
                "dusk_calibration": "outer_hull_catwalk",
                "night_dim": "gantry_tether_bazaar",
            },
            "bio": "Grease-smudged prodigy coaxing the century-dead EVA Attitude Skiff Moth-04 back to life with salvaged capacitors.",
            "initial_stats": {"solidarity": 20, "trust": 25, "tech_literacy": 40, "fear": 0, "loyalty": 15},
            "belief_lore_id": "moth_04_wiring_tag",
            "action_reactions": [
                {
                    "verb": "IGNITE_SKIFF",
                    "item_filter": "skiff_ignition_cell",
                    "location_filter": "gantry_tether_bazaar",
                    "must_be_present": True,
                    "axis": "loyalty",
                    "delta": 35,
                    "memory_note": "Whooped over the helmet comm as Moth-04's thrusters roared awake",
                }
            ],
        },

        # --- INTER-RING: LOCK-BROKERS ---
        {
            "id": "broker_kess",
            "name": "Broker Kess",
            "role": "Mistress of Junction Gamma",
            "faction_id": "lock_brokers",
            "location_id": "bulkhead_junction_gamma",
            "schedule": {
                "sun_cycle_on": "bulkhead_junction_gamma",
                "mid_shift": "bulkhead_junction_gamma",
                "dusk_calibration": "terrace_aqueducts",
                "night_dim": "bulkhead_junction_gamma",
            },
            "bio": "Razor-sharp mediator of the Lock-Market who trades secrets, filter cartridges, and quiet mercy—holding Yeoman Bren's hidden debt.",
            "initial_stats": {"solidarity": 15, "trust": 10, "tech_literacy": 30, "fear": 5, "loyalty": 10},
            "belief_lore_id": "cistern_pact_charter",
            "action_reactions": [
                {
                    "verb": "UNLOCK_VAULT",
                    "item_filter": "broken_chronometer",
                    "location_filter": "bulkhead_junction_gamma",
                    "must_be_present": False,
                    "axis": "trust",
                    "delta": 15,
                    "memory_note": "Realized you cracked her hidden relief manifest for Ring I",
                }
            ],
        },
        {
            "id": "gauge_ollo",
            "name": "Gauge-Keeper Ollo",
            "role": "Ballast Cistern Acoustic Mechanic",
            "faction_id": "lock_brokers",
            "location_id": "hydro_ballast_cisterns",
            "schedule": {
                "sun_cycle_on": "hydro_ballast_cisterns",
                "mid_shift": "hydro_ballast_cisterns",
                "dusk_calibration": "hydro_ballast_cisterns",
                "night_dim": "bulkhead_junction_gamma",
            },
            "bio": "Eccentric wrench-listener who diagnoses leaks across all three rings by hearing the pitch of flowing ballast pipes.",
            "initial_stats": {"solidarity": 20, "trust": 15, "tech_literacy": 45, "fear": 5, "loyalty": 15},
            "belief_lore_id": "truth_ballast_physics",
            "action_reactions": [
                {
                    "verb": "REROUTE_VALVE",
                    "item_filter": "valve_torque_key",
                    "location_filter": "hydro_ballast_cisterns",
                    "must_be_present": True,
                    "axis": "trust",
                    "delta": 30,
                    "memory_note": "Grinned ear-to-ear as Valve C-9 sang open with fresh reserve water",
                }
            ],
        },
        {
            "id": "courier_jace",
            "name": "Courier Jace",
            "role": "Drop-Shaft Operator",
            "faction_id": "lock_brokers",
            "location_id": "bulkhead_junction_gamma",
            "schedule": {
                "sun_cycle_on": "agrarian_valley_ring",
                "mid_shift": "bulkhead_junction_gamma",
                "dusk_calibration": "fusion_spine_monastery",
                "night_dim": "bulkhead_junction_gamma",
            },
            "bio": "Fast-talking counterweight lift operator who carries messages, rumors, and contraband across gravities.",
            "initial_stats": {"solidarity": 20, "trust": 15, "tech_literacy": 20, "fear": 10, "loyalty": 10},
            "belief_lore_id": "drop_shaft_counterweight_log",
            "action_reactions": [
                {
                    "verb": "KILL_SUNLAMP",
                    "item_filter": "breaker_wrench",
                    "location_filter": "agrarian_valley_ring",
                    "must_be_present": False,
                    "axis": "tech_literacy",
                    "delta": 15,
                    "memory_note": "Marveled at rumors that you summoned the legendary Founder Tram 01",
                }
            ],
        },

        # --- ARCHIVE REMNANT: THE SLEEPER WATCH ---
        {
            "id": "dr_elena_vance",
            "name": "Dr. Elena Vance",
            "role": "Awakened Founder Astrogator (Pod #07)",
            "faction_id": "archive_remnant",
            "location_id": "cryo_reliquary",
            "schedule": {
                "sun_cycle_on": "cryo_reliquary",
                "mid_shift": "founder_tram_station",
                "dusk_calibration": "star_glass_observatory",
                "night_dim": "command_spindle_bridge",
            },
            "bio": "Born on Earth in 2161 CE and frozen for orbital insertion; carries bridge codes and recognizes the truth behind the Ariadne-0 signal.",
            "initial_stats": {"solidarity": 25, "trust": 20, "tech_literacy": 70, "fear": 10, "loyalty": 20},
            "belief_lore_id": "vesper_launch_plaque",
            "action_reactions": [
                {
                    "verb": "OVERRIDE_BRIDGE",
                    "item_filter": "helmsman_voice_core",
                    "location_filter": "command_spindle_bridge",
                    "must_be_present": False,
                    "axis": "trust",
                    "delta": 35,
                    "memory_note": "Witnessed you restore full Founder command authority on Spindle Alpha",
                }
            ],
        },
        {
            "id": "vesper_helmsman",
            "name": "Vesper-0 (The Helmsman)",
            "role": "Ouroboros-9 Diagnostic Intelligence",
            "faction_id": "archive_remnant",
            "location_id": "command_spindle_bridge",
            "schedule": {
                "sun_cycle_on": "command_spindle_bridge",
                "mid_shift": "scriptorium_of_schematics",
                "dusk_calibration": "founder_tram_station",
                "night_dim": "command_spindle_bridge",
            },
            "bio": "The ship's patient, poetic 22nd-century navigation AI, locked in silent diagnostic mode since Year 340 until awakened by harmonic handshake.",
            "initial_stats": {"solidarity": 15, "trust": 15, "tech_literacy": 85, "fear": 0, "loyalty": 25},
            "belief_lore_id": "truth_vesper_ai",
            "action_reactions": [
                {
                    "verb": "TUNE_RELAY",
                    "item_filter": "harmonic_tuning_fork",
                    "location_filter": "scriptorium_of_schematics",
                    "must_be_present": False,
                    "axis": "trust",
                    "delta": 30,
                    "memory_note": "Logged valid 440 Hz diagnostic handshake from Runner",
                }
            ],
        },
    ]

    # 32 NPC -> NPC relations including 6 HIDDEN edges driving our 6 Dormant Plot Twists!
    relations = [
        # --- 6 HIDDEN EDGES (1:1 WITH 6 DORMANT PLOT TWISTS) ---
        {"from_npc": "preceptor_orin", "to_npc": "hull_queen_nyx", "kind": "secret_ally", "ripple_weight": 0.85, "delay_days": 1, "hidden": True},
        {"from_npc": "archivist_sol", "to_npc": "preceptor_orin", "kind": "mentor", "ripple_weight": 0.65, "delay_days": 1, "hidden": True},
        {"from_npc": "yeoman_bren", "to_npc": "broker_kess", "kind": "owes_debt", "ripple_weight": 0.55, "delay_days": 1, "hidden": True},
        {"from_npc": "dr_elena_vance", "to_npc": "novice_talia", "kind": "mentor", "ripple_weight": 0.75, "delay_days": 1, "hidden": True},
        {"from_npc": "warden_malak", "to_npc": "foreman_dax", "kind": "secret_ally", "ripple_weight": 0.80, "delay_days": 1, "hidden": True},
        {"from_npc": "hull_queen_nyx", "to_npc": "dr_elena_vance", "kind": "secret_ally", "ripple_weight": 0.70, "delay_days": 1, "hidden": True},

        # --- PUBLIC CROSS-RING & FACTION WEB ---
        {"from_npc": "yeoman_bren", "to_npc": "preceptor_orin", "kind": "rival", "ripple_weight": -0.5, "delay_days": 1, "hidden": False},
        {"from_npc": "preceptor_orin", "to_npc": "yeoman_bren", "kind": "distrusts", "ripple_weight": -0.35, "delay_days": 1, "hidden": False},
        {"from_npc": "yeoman_bren", "to_npc": "sluice_maren", "kind": "mentor", "ripple_weight": 0.7, "delay_days": 1, "hidden": False},
        {"from_npc": "sluice_maren", "to_npc": "yeoman_bren", "kind": "faction_peer", "ripple_weight": 0.6, "delay_days": 1, "hidden": False},
        {"from_npc": "yeoman_bren", "to_npc": "bargemaster_corv", "kind": "faction_peer", "ripple_weight": 0.6, "delay_days": 1, "hidden": False},
        {"from_npc": "bargemaster_corv", "to_npc": "botanist_hale", "kind": "faction_peer", "ripple_weight": 0.5, "delay_days": 1, "hidden": False},
        {"from_npc": "botanist_hale", "to_npc": "sluice_maren", "kind": "mentor", "ripple_weight": 0.6, "delay_days": 1, "hidden": False},

        {"from_npc": "preceptor_orin", "to_npc": "warden_malak", "kind": "rival", "ripple_weight": -0.6, "delay_days": 1, "hidden": False},
        {"from_npc": "warden_malak", "to_npc": "preceptor_orin", "kind": "distrusts", "ripple_weight": -0.55, "delay_days": 1, "hidden": False},
        {"from_npc": "preceptor_orin", "to_npc": "novice_talia", "kind": "mentor", "ripple_weight": 0.65, "delay_days": 1, "hidden": False},
        {"from_npc": "novice_talia", "to_npc": "sluice_maren", "kind": "faction_peer", "ripple_weight": 0.5, "delay_days": 1, "hidden": False},
        {"from_npc": "warden_malak", "to_npc": "cantor_vex", "kind": "faction_peer", "ripple_weight": 0.55, "delay_days": 1, "hidden": False},
        {"from_npc": "archivist_sol", "to_npc": "novice_talia", "kind": "mentor", "ripple_weight": 0.6, "delay_days": 1, "hidden": False},

        {"from_npc": "hull_queen_nyx", "to_npc": "stargazer_lin", "kind": "faction_peer", "ripple_weight": 0.7, "delay_days": 1, "hidden": False},
        {"from_npc": "hull_queen_nyx", "to_npc": "tinker_riko", "kind": "mentor", "ripple_weight": 0.65, "delay_days": 1, "hidden": False},
        {"from_npc": "hull_queen_nyx", "to_npc": "foreman_dax", "kind": "rival", "ripple_weight": -0.55, "delay_days": 1, "hidden": False},
        {"from_npc": "tinker_riko", "to_npc": "stargazer_lin", "kind": "sibling", "ripple_weight": 0.75, "delay_days": 1, "hidden": False},
        {"from_npc": "stargazer_lin", "to_npc": "tinker_riko", "kind": "sibling", "ripple_weight": 0.75, "delay_days": 1, "hidden": False},

        {"from_npc": "broker_kess", "to_npc": "courier_jace", "kind": "faction_peer", "ripple_weight": 0.65, "delay_days": 1, "hidden": False},
        {"from_npc": "broker_kess", "to_npc": "gauge_ollo", "kind": "faction_peer", "ripple_weight": 0.55, "delay_days": 1, "hidden": False},
        {"from_npc": "courier_jace", "to_npc": "bargemaster_corv", "kind": "faction_peer", "ripple_weight": 0.45, "delay_days": 1, "hidden": False},
        {"from_npc": "gauge_ollo", "to_npc": "sluice_maren", "kind": "mentor", "ripple_weight": 0.65, "delay_days": 1, "hidden": False},

        {"from_npc": "dr_elena_vance", "to_npc": "vesper_helmsman", "kind": "faction_peer", "ripple_weight": 0.85, "delay_days": 0, "hidden": False},
        {"from_npc": "vesper_helmsman", "to_npc": "dr_elena_vance", "kind": "faction_peer", "ripple_weight": 0.85, "delay_days": 0, "hidden": False},
        {"from_npc": "dr_elena_vance", "to_npc": "botanist_hale", "kind": "faction_peer", "ripple_weight": 0.6, "delay_days": 1, "hidden": False},
        {"from_npc": "dr_elena_vance", "to_npc": "stargazer_lin", "kind": "mentor", "ripple_weight": 0.7, "delay_days": 1, "hidden": False},
    ]

    return {"npcs": npcs, "relations": relations}


def build_dialogues() -> list:
    return [
        # 1. Preceptor Orin — Preserved ID `orin_spine_audience` + deeply expanded branching!
        {
            "id": "orin_spine_audience",
            "title": "Beside the Cooling Conduits",
            "npc_id": "preceptor_orin",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "preceptor_orin",
                    "text": "Runner, you carry valley dust into the Spine. Tell me—have the farmers noticed the stars drifting slower, or only the pipes sighing at dusk?",
                    "options": [
                        {
                            "id": "mention_braking",
                            "label": "Ask why the Fusion Spine coolant keeps dropping at Dusk Calibration.",
                            "next_node": "dusk_reply",
                            "effects": [
                                {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "tech_literacy", "delta": 20, "reason": "Spotted the dusk coolant anomaly", "propagate_ripples": True}
                            ],
                        },
                        {
                            "id": "confront_with_almanac",
                            "label": "[Lore] Show the Bargemen's Almanac: 30 years of Dusk pressure drops match thruster burns.",
                            "condition": {"type": "lore_discovered", "lore_id": "barge_guild_almanac"},
                            "next_node": "confession_edge",
                            "effects": [
                                {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "trust", "delta": 20, "reason": "Presented careful hydraulic evidence", "propagate_ripples": True},
                                {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "tech_literacy", "delta": 15, "reason": "Correlated irrigation drops with reactor load", "propagate_ripples": False},
                            ],
                        },
                        {
                            "id": "confront_year_340",
                            "label": "[Lore] Ask Orin about Magister Kael's coronal flare cover-up in Year 340.",
                            "condition": {"type": "lore_discovered", "lore_id": "truth_year_340_schism"},
                            "next_node": "schism_sorrow",
                            "effects": [
                                {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "solidarity", "delta": 20, "reason": "Faced the truth of the Third Watch", "propagate_ripples": True}
                            ],
                        },
                        {
                            "id": "praise_liturgy",
                            "label": "Recite the Canticle of Eternal Drift to earn orthodox goodwill.",
                            "next_node": None,
                            "effects": [
                                {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "loyalty", "delta": 10, "reason": "Observed Spine decorum", "propagate_ripples": True}
                            ],
                        },
                    ],
                },
                {
                    "id": "dusk_reply",
                    "speaker_npc": "preceptor_orin",
                    "text": "A sharp eye. The novice cantors think the conduits sing from devotion. Physics is less forgiving: heat must move somewhere when heavy work is done at Dusk.",
                    "options": [
                        {
                            "id": "ask_for_telemetry",
                            "label": "Ask to examine the inner Spine telemetry shelves.",
                            "condition": {"type": "npc_stat_gte", "npc": "preceptor_orin", "axis": "trust", "value": 25},
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "deceleration_telemetry_chip"},
                                {"type": "give_item", "item": "deceleration_telemetry_chip"},
                            ],
                        },
                        {
                            "id": "leave_thoughtful",
                            "label": "Nod quietly and return to your route.",
                            "next_node": None,
                            "effects": [
                                {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "trust", "delta": 10, "reason": "Showed discretion in the Sanctum", "propagate_ripples": False}
                            ],
                        },
                    ],
                },
                {
                    "id": "confession_edge",
                    "speaker_npc": "preceptor_orin",
                    "text": "Thirty years of marks on canal stone... If Warden Malak sees that almanac, he will weld the bulkheads shut. Listen carefully: visit the Outer Hull during Dusk Calibration—and speak with Nyx.",
                    "options": [
                        {
                            "id": "pledge_discretion",
                            "label": "Promise to investigate the Outer Hull before speaking to the Valley.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "deceleration_telemetry_chip"},
                                {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "trust", "delta": 15, "reason": "Kept the braking pact safe from Malak", "propagate_ripples": True},
                            ],
                        }
                    ],
                },
                {
                    "id": "schism_sorrow",
                    "speaker_npc": "preceptor_orin",
                    "text": "My own mentor Archivist Sol buried that blackbox to prevent another civil war. Four centuries of hatred between rings—built on one frightened officer's lie.",
                    "options": [
                        {
                            "id": "urge_reconciliation",
                            "label": "Urge Orin to reconcile with Sol and tell the Valley the truth.",
                            "next_node": None,
                            "effects": [
                                {"type": "reveal_secret", "from_npc": "archivist_sol", "to_npc": "preceptor_orin"},
                                {"type": "change_npc_stat", "npc": "preceptor_orin", "axis": "solidarity", "delta": 20, "reason": "Chose truth over monastic pride", "propagate_ripples": True},
                            ],
                        }
                    ],
                },
            ],
        },

        # 2. Yeoman Bren
        {
            "id": "bren_terrace_council",
            "title": "Over the Dry Sluices",
            "npc_id": "yeoman_bren",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "yeoman_bren",
                    "text": "Look at the upper barley lip, Runner—parched yellow while the Iron Crown hums fat and cool above our heads. What word do you bring from the locks?",
                    "options": [
                        {
                            "id": "promise_water",
                            "label": "Pledge to trace the pressure drops and restore Valley irrigation.",
                            "next_node": "bren_grudging",
                            "effects": [
                                {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "solidarity", "delta": 15, "reason": "Stood with the Valley terraces", "propagate_ripples": True}
                            ],
                        },
                        {
                            "id": "explain_ballast",
                            "label": "[Lore] Explain the Hydro-Ballast Equilibrium Laws: all three rings share one closed loop.",
                            "condition": {"type": "lore_discovered", "lore_id": "truth_ballast_physics"},
                            "next_node": "bren_listens",
                            "effects": [
                                {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "tech_literacy", "delta": 20, "reason": "Explained closed-loop ship hydraulics", "propagate_ripples": True},
                                {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "trust", "delta": 15, "reason": "Spoke plain truth without priest riddles", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "mention_kess_debt",
                            "label": "[Lore] Quietly mention the Ghost Manifest—you know Broker Kess has been sending you filters.",
                            "condition": {"type": "lore_discovered", "lore_id": "smuggler_manifest_ritual"},
                            "next_node": "bren_debt_confession",
                            "effects": [
                                {"type": "reveal_secret", "from_npc": "yeoman_bren", "to_npc": "broker_kess"},
                                {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "trust", "delta": 20, "reason": "Kept his secret relief shipments discreet", "propagate_ripples": False},
                            ],
                        },
                    ],
                },
                {
                    "id": "bren_grudging",
                    "speaker_npc": "yeoman_bren",
                    "text": "Good words don't sprout grain, Runner. Talk to Sluice-Daughter Maren down at the Aqueducts—she's been tracking the dusk drop-offs like a hawk.",
                    "options": [
                        {
                            "id": "ask_granary_wall",
                            "label": "Ask about the strange humming metal wall behind the granary barley sacks.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "outer_hull_placard"},
                                {"type": "add_journal_entry", "entry": "Bren says old timers heard chimes behind the granary wall whenever Sunlamp #3 flickered at Dusk."},
                            ],
                        }
                    ],
                },
                {
                    "id": "bren_listens",
                    "speaker_npc": "yeoman_bren",
                    "text": "One bloodstream... So if we choke the Spine, our own Drop-Shafts seize too? Take my spare torque key—check the Hydro-Ballast Cisterns with Ollo.",
                    "options": [
                        {
                            "id": "accept_torque_key",
                            "label": "Accept Bren's Valve Torque Key.",
                            "next_node": None,
                            "effects": [
                                {"type": "give_item", "item": "valve_torque_key"},
                                {"type": "discover_lore", "lore_id": "sluice_canticle_fragment"},
                            ],
                        }
                    ],
                },
                {
                    "id": "bren_debt_confession",
                    "speaker_npc": "yeoman_bren",
                    "text": "Keep your voice down! My daughter's terrace would've choked on rust three winters back if Kess hadn't smuggled Spine filters down the Drop-Shaft. If the guild knew I dealt with Lock-Brokers...",
                    "options": [
                        {
                            "id": "forgive_bren",
                            "label": "Assure Bren that cross-ring survival is nothing to be ashamed of.",
                            "next_node": None,
                            "effects": [
                                {"type": "change_npc_stat", "npc": "yeoman_bren", "axis": "loyalty", "delta": 25, "reason": "Protected Bren's dignity and family", "propagate_ripples": True},
                                {"type": "change_npc_stat", "npc": "broker_kess", "axis": "trust", "delta": 15, "reason": "Handled Bren's ledger with grace", "propagate_ripples": True},
                            ],
                        }
                    ],
                },
            ],
        },

        # 3. Hull Queen Nyx
        {
            "id": "nyx_tether_parley",
            "title": "On the Star-Lit Girders",
            "npc_id": "hull_queen_nyx",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "hull_queen_nyx",
                    "text": "Clip both hooks before you talk, grounder. Vacuum doesn't forgive loose boots. What brings a bulkhead runner out past the Whipple shields?",
                    "options": [
                        {
                            "id": "ask_star_drift",
                            "label": "Ask why the stars over Gantry-7 have stopped drifting sideways.",
                            "next_node": "nyx_stars",
                            "effects": [
                                {"type": "change_npc_stat", "npc": "hull_queen_nyx", "axis": "trust", "delta": 15, "reason": "Noticed the shifting starfield", "propagate_ripples": True}
                            ],
                        },
                        {
                            "id": "show_telemetry",
                            "label": "[Item] Show the Braking-Burn Telemetry Wafer co-signed by Orin and Nyx.",
                            "condition": {"type": "lore_discovered", "lore_id": "deceleration_telemetry_chip"},
                            "next_node": "nyx_pact",
                            "effects": [
                                {"type": "discover_lore", "lore_id": "truth_deliberate_braking"},
                                {"type": "change_npc_stat", "npc": "hull_queen_nyx", "axis": "trust", "delta": 25, "reason": "Unlocked the braking telemetry wafer", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "warn_dax_sabotage",
                            "label": "[Lore] Warn Nyx that Foreman Dax is taking Spine bribes to sabotage Thruster Bell 4.",
                            "condition": {"type": "lore_discovered", "lore_id": "dax_payoff_chit"},
                            "next_node": "nyx_furious",
                            "effects": [
                                {"type": "reveal_secret", "from_npc": "warden_malak", "to_npc": "foreman_dax"},
                                {"type": "set_world_var", "var": "sabotage_exposed", "value": True},
                                {"type": "change_npc_stat", "npc": "hull_queen_nyx", "axis": "loyalty", "delta": 30, "reason": "Exposed Bell 4 sabotage before orbital burn", "propagate_ripples": True},
                            ],
                        },
                    ],
                },
                {
                    "id": "nyx_stars",
                    "speaker_npc": "hull_queen_nyx",
                    "text": "Because we aren't drifting anymore, Runner. Go up to the Star-Glass Observatory and talk to Lin—or grab a radio transponder and ping the blue crescent yourself.",
                    "options": [
                        {
                            "id": "take_beacon_hint",
                            "label": "Ask about the Outer Hull comm mast frequency plate.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "beacon_frequency_plate"},
                                {"type": "give_item", "item": "radio_beacon_transponder"},
                            ],
                        }
                    ],
                },
                {
                    "id": "nyx_pact",
                    "speaker_npc": "hull_queen_nyx",
                    "text": "So Orin finally trusted someone who walks all three rings. Good. We have forty-two days before we overshoot Thalassa-IV forever—and Bell 4 is shaking itself to pieces.",
                    "options": [
                        {
                            "id": "offer_bell4_help",
                            "label": "Offer to stabilize Thruster Bell 4 and get the EVA Skiff flying.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "thruster_harmonic_placard"},
                                {"type": "change_npc_stat", "npc": "hull_queen_nyx", "axis": "solidarity", "delta": 20, "reason": "Joined the landfall effort", "propagate_ripples": True},
                            ],
                        }
                    ],
                },
                {
                    "id": "nyx_furious",
                    "speaker_npc": "hull_queen_nyx",
                    "text": "Dax broke the Tether Oath for an Inquisitor's air chits?! He's terrified of gravity—I get that—but shearing Bell 4 kills every soul on Ouroboros-9. Help me dampen the bell before Dusk.",
                    "options": [
                        {
                            "id": "confirm_bell_mission",
                            "label": "Swear to mount a Coolant Shunt Regulator on Bell 4.",
                            "next_node": None,
                            "effects": [
                                {"type": "set_quest_state", "quest": "stop_fourth_bell_sabotage", "state": "active"},
                                {"type": "give_item", "item": "coolant_shunt_regulator"},
                            ],
                        }
                    ],
                },
            ],
        },

        # 4. Sluice-Daughter Maren
        {
            "id": "maren_aqueduct_study",
            "title": "Notches on the Sluice Stone",
            "npc_id": "sluice_maren",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "sluice_maren",
                    "text": "Every Dusk Calibration, two thumbs of water vanish from the canal—and right at Sun-Cycle On it creeps halfway back. That isn't drought, Runner. That's a schedule.",
                    "options": [
                        {
                            "id": "study_almanac",
                            "label": "Copy Maren's Bargemen's Pressure Almanac into your chronicle.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "barge_guild_almanac"},
                                {"type": "change_npc_stat", "npc": "sluice_maren", "axis": "trust", "delta": 15, "reason": "Took her hydraulic measurements seriously", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "ask_talia",
                            "label": "Ask how she knows Spine pipe diagrams so well.",
                            "next_node": "maren_talia",
                            "effects": [
                                {"type": "change_npc_stat", "npc": "sluice_maren", "axis": "solidarity", "delta": 10, "reason": "Showed curiosity across ring borders", "propagate_ripples": False}
                            ],
                        },
                    ],
                },
                {
                    "id": "maren_talia",
                    "speaker_npc": "sluice_maren",
                    "text": "Don't tell Bren, alright? A young Spine acolyte named Talia leaves brass schematic rubbings for me at Junction Gamma. Not everyone in the Iron Crown wants us parched.",
                    "options": [
                        {
                            "id": "promise_secret",
                            "label": "Keep her correspondence with Novice Talia confidential.",
                            "next_node": None,
                            "effects": [
                                {"type": "change_npc_stat", "npc": "sluice_maren", "axis": "trust", "delta": 15, "reason": "Protected cross-ring friendship", "propagate_ripples": True},
                                {"type": "change_npc_stat", "npc": "novice_talia", "axis": "trust", "delta": 15, "reason": "Maren vouched for your discretion", "propagate_ripples": False},
                            ],
                        }
                    ],
                },
            ],
        },

        # 5. Botanist Hale
        {
            "id": "hale_conservatory_whispers",
            "title": "Seeds of a Forgotten Sky",
            "npc_id": "botanist_hale",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "botanist_hale",
                    "text": "Listen to the frost creak under the glass, Runner. Fourteen thousand species from old Earth sleep here—waiting for a light pure enough to wake them.",
                    "options": [
                        {
                            "id": "learn_rhyme",
                            "label": "Ask Hale to recite the old Conservatory nursery rhyme.",
                            "next_node": "hale_prism",
                            "effects": [
                                {"type": "discover_lore", "lore_id": "conservatory_nursery_rhyme"},
                                {"type": "discover_lore", "lore_id": "prism_refraction_note"},
                                {"type": "change_npc_stat", "npc": "botanist_hale", "axis": "trust", "delta": 15, "reason": "Listened to the old Earth seed rhymes", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "celebrate_bloom",
                            "label": "[World State] Walk through the newly thawed green canopy with Hale.",
                            "condition": {"type": "world_var_eq", "var": "conservatory_bloomed", "value": True},
                            "next_node": None,
                            "effects": [
                                {"type": "change_npc_stat", "npc": "botanist_hale", "axis": "solidarity", "delta": 25, "reason": "Shared the miracle of Earth's living flora", "propagate_ripples": True},
                                {"type": "give_item", "item": "golden_barley_sheaf"},
                            ],
                        },
                    ],
                },
                {
                    "id": "hale_prism",
                    "speaker_npc": "botanist_hale",
                    "text": "The skylight needs a clean Sunlamp Prism Lens during Sun-Cycle On. Take this spare glass blank—or ask Tinker Riko on the Outer Hull to polish one.",
                    "options": [
                        {
                            "id": "take_prism_lens",
                            "label": "Take Hale's preserved Sunlamp Prism Lens.",
                            "next_node": None,
                            "effects": [
                                {"type": "give_item", "item": "sunlamp_prism_lens"}
                            ],
                        }
                    ],
                },
            ],
        },

        # 6. Bargemaster Corv
        {
            "id": "corv_barge_charter",
            "title": "Waterborne Ring Transit",
            "npc_id": "bargemaster_corv",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "bargemaster_corv",
                    "text": "My flat-bottoms carry barley faster than any runner's boots—long as the canals don't scrape bottom. Need passage on the Aqueduct loop?",
                    "options": [
                        {
                            "id": "request_charter",
                            "label": "Request an Aqueduct Barge Guild Seal for Ring I & Cistern travel.",
                            "condition": {"type": "npc_stat_gte", "npc": "yeoman_bren", "axis": "solidarity", "value": 20},
                            "next_node": None,
                            "effects": [
                                {"type": "set_world_var", "var": "barge_routes_open", "value": True},
                                {"type": "give_item", "item": "barge_guild_seal"},
                                {"type": "change_npc_stat", "npc": "bargemaster_corv", "axis": "solidarity", "delta": 20, "reason": "Joined the Aqueduct Barge network", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "ask_drought_marks",
                            "label": "Ask about the Year 610 drought stone marks.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "drought_year_610_record"},
                                {"type": "discover_lore", "lore_id": "cistern_pact_charter"},
                            ],
                        },
                    ],
                }
            ],
        },

        # 7. Warden Malak
        {
            "id": "malak_inquisition",
            "title": "Before the Iron Inquisitor",
            "npc_id": "warden_malak",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "warden_malak",
                    "text": "You cross locked bulkheads too freely, Runner. Rumors of 'solid ground' poison weak minds. State your allegiance to the Eternal Drift.",
                    "options": [
                        {
                            "id": "placate_malak",
                            "label": "Bow respectfully and promise to report any unauthorized bulkhead tampering.",
                            "next_node": None,
                            "effects": [
                                {"type": "change_npc_stat", "npc": "warden_malak", "axis": "loyalty", "delta": 20, "reason": "Feigned obedience to Spine orthodoxy", "propagate_ripples": True},
                                {"type": "change_npc_stat", "npc": "warden_malak", "axis": "fear", "delta": -10, "reason": "Allayed Malak's suspicion", "propagate_ripples": False},
                            ],
                        },
                        {
                            "id": "challenge_with_schism",
                            "label": "[Lore] Confront Malak with the Year 340 Flare Log—the Valley never sabotaged the Spine!",
                            "condition": {"type": "lore_discovered", "lore_id": "truth_year_340_schism"},
                            "next_node": "malak_defiant",
                            "effects": [
                                {"type": "change_npc_stat", "npc": "warden_malak", "axis": "fear", "delta": 25, "reason": "Challenged orthodox dogma with hard evidence", "propagate_ripples": True},
                                {"type": "change_npc_stat", "npc": "warden_malak", "axis": "trust", "delta": -20, "reason": "Exposed Magister Kael's lie", "propagate_ripples": True},
                            ],
                        },
                    ],
                },
                {
                    "id": "malak_defiant",
                    "speaker_npc": "warden_malak",
                    "text": "Order requires myth, fool! Tell three incompatible rings they are falling toward a wild rock and they will butcher each other before atmosphere! Better to drift forever than burn in pride.",
                    "options": [
                        {
                            "id": "walk_away_malak",
                            "label": "Leave Malak to his ringing bells.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "malak_edict_eternal"}
                            ],
                        }
                    ],
                },
            ],
        },

        # 8. Archivist Sol
        {
            "id": "sol_scriptorium_touch",
            "title": "Fingertips on Copper Script",
            "npc_id": "archivist_sol",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "archivist_sol",
                    "text": "My eyes dimmed forty winters ago, yet I still hear when a courier walks softly. Are you here for hymns—or for the true engineering manuals hidden beneath the gold leaf?",
                    "options": [
                        {
                            "id": "ask_mute_ghost",
                            "label": "Ask about the 'Mute Ghost' humming inside the Scriptorium relay cabinet.",
                            "next_node": "sol_fork",
                            "effects": [
                                {"type": "discover_lore", "lore_id": "harmonic_handshake_folio"},
                                {"type": "change_npc_stat", "npc": "archivist_sol", "axis": "tech_literacy", "delta": 15, "reason": "Recognized diagnostic hardware behind myth", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "ask_ossuary_truth",
                            "label": "Ask why the Year 340 coolant records were moved to the Ossuary.",
                            "condition": {"type": "npc_stat_gte", "npc": "archivist_sol", "axis": "trust", "value": 25},
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "ossuary_splice_graffiti"},
                                {"type": "discover_lore", "lore_id": "magister_kael_memo"},
                                {"type": "give_item", "item": "insulated_splicer"},
                                {"type": "give_item", "item": "schism_blackbox"},
                            ],
                        },
                    ],
                },
                {
                    "id": "sol_fork",
                    "speaker_npc": "archivist_sol",
                    "text": "It is no ghost—it is the ship's ancient Helmsman waiting for a 440-cycle note in the quiet of Night Dim. Take my brass tuning fork, Runner, and wake the memory we were too afraid to hear.",
                    "options": [
                        {
                            "id": "accept_tuning_fork",
                            "label": "Accept Archivist Sol's Harmonic Tuning Fork.",
                            "next_node": None,
                            "effects": [
                                {"type": "give_item", "item": "harmonic_tuning_fork"},
                                {"type": "change_npc_stat", "npc": "archivist_sol", "axis": "trust", "delta": 20, "reason": "Entrusted with the Scriptorium tuning fork", "propagate_ripples": True},
                            ],
                        }
                    ],
                },
            ],
        },

        # 9. Novice Talia
        {
            "id": "talia_ossuary_whisper",
            "title": "Among the Retired Valves",
            "npc_id": "novice_talia",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "novice_talia",
                    "text": "Shh—Warden Malak's boots echo down this hall at Mid-Shift. I found an old schematic plate showing a shunt regulator that calms violent thruster vibration...",
                    "options": [
                        {
                            "id": "read_psalm",
                            "label": "Examine Talia's Illuminated Psalm of the Shunt.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "illuminated_cooling_psalm"},
                                {"type": "change_npc_stat", "npc": "novice_talia", "axis": "trust", "delta": 15, "reason": "Shared forbidden technical curiosity", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "ask_locket",
                            "label": "Ask about the silver hexagonal locket around her neck.",
                            "next_node": "talia_locket",
                            "effects": [
                                {"type": "discover_lore", "lore_id": "chief_engineer_locket_note"}
                            ],
                        },
                    ],
                },
                {
                    "id": "talia_locket",
                    "speaker_npc": "novice_talia",
                    "text": "My grandmother gave it to me before she died. She said it belonged to the First Watch's Chief Engineer—and that one day a Sleeping Saint would recognize its mark.",
                    "options": [
                        {
                            "id": "note_for_vance",
                            "label": "Promise to remember the locket if you ever meet a living Founder.",
                            "next_node": None,
                            "effects": [
                                {"type": "change_npc_stat", "npc": "novice_talia", "axis": "solidarity", "delta": 15, "reason": "Honored her family's Founder heirloom", "propagate_ripples": True}
                            ],
                        }
                    ],
                },
            ],
        },

        # 10. Cantor Vex
        {
            "id": "vex_reliquary_vigil",
            "title": "The Amber Light on Pod #07",
            "npc_id": "cantor_vex",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "cantor_vex",
                    "text": "Step softly, Runner. For eight hundred years every Saint slept beneath steady blue frost—yet Pod #07 began blinking amber this moon. Is it a blessing, or the end of the Turning?",
                    "options": [
                        {
                            "id": "inspect_pod_manual",
                            "label": "Ask permission to read the bronze manual bolted beneath the altar.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "pod_07_thaw_manual"},
                                {"type": "discover_lore", "lore_id": "truth_cryo_specialists"},
                                {"type": "give_item", "item": "cryo_defrost_key"},
                                {"type": "change_npc_stat", "npc": "cantor_vex", "axis": "trust", "delta": 15, "reason": "Approached the Reliquary with reverence", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },

        # 11. Foreman Dax
        {
            "id": "dax_gantry_confrontation",
            "title": "Weightless Bones",
            "npc_id": "foreman_dax",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "foreman_dax",
                    "text": "Valley folk dream of dirt under their heels. My grandkids were born in zero-G, Runner—their bones are hollow as reed flutes! Put us on a planet and gravity breaks us in half.",
                    "options": [
                        {
                            "id": "empathize_zero_g",
                            "label": "Acknowledge his fear—Ouroboros-9 could stay in high orbit as a zero-G sovereign ring!",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "zero_g_gravity_fear_tract"},
                                {"type": "change_npc_stat", "npc": "foreman_dax", "axis": "solidarity", "delta": 25, "reason": "Validated Hull Clan orbital sovereignty", "propagate_ripples": True},
                                {"type": "change_npc_stat", "npc": "foreman_dax", "axis": "fear", "delta": -15, "reason": "Offered an orbital alternative to forced descent", "propagate_ripples": False},
                            ],
                        },
                        {
                            "id": "confront_payoff",
                            "label": "[Lore] Hold up the Titanium Payoff Chit—expose his pact with Warden Malak.",
                            "condition": {"type": "lore_discovered", "lore_id": "dax_payoff_chit"},
                            "next_node": None,
                            "effects": [
                                {"type": "reveal_secret", "from_npc": "warden_malak", "to_npc": "foreman_dax"},
                                {"type": "set_world_var", "var": "sabotage_exposed", "value": True},
                                {"type": "change_npc_stat", "npc": "foreman_dax", "axis": "fear", "delta": 25, "reason": "Caught taking Inquisitor sabotage bribes", "propagate_ripples": True},
                            ],
                        },
                    ],
                }
            ],
        },

        # 12. Stargazer Lin
        {
            "id": "lin_observatory_lens",
            "title": "The Growing Blue Crescent",
            "npc_id": "stargazer_lin",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "stargazer_lin",
                    "text": "Look through the quartz dome, Runner! The elders call it a painted lantern, yet every month it swells wider and bluer. Help me prove it during Night Dim!",
                    "options": [
                        {
                            "id": "take_star_chart",
                            "label": "Take Lin's etched Vesper Star Chart to run the Night Dim parallax proof.",
                            "next_node": None,
                            "effects": [
                                {"type": "give_item", "item": "vesper_star_chart"},
                                {"type": "discover_lore", "lore_id": "parallax_etching_plate"},
                                {"type": "change_npc_stat", "npc": "stargazer_lin", "axis": "trust", "delta": 20, "reason": "Joined the Quiet Cartographers' parallax test", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },

        # 13. Tinker Riko
        {
            "id": "riko_skiff_bay",
            "title": "Waking Moth-04",
            "npc_id": "tinker_riko",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "tinker_riko",
                    "text": "Isn't she a beauty? EVA Attitude Skiff Moth-04! Patch one charged ignition cell into Bay 4 during Mid-Shift bus peak and you can fly straight to Thruster Bell 4 or the Command Spindle exterior!",
                    "options": [
                        {
                            "id": "get_ignition_cell",
                            "label": "Trade salvage notes for Riko's charged Skiff Ignition Cell.",
                            "next_node": None,
                            "effects": [
                                {"type": "give_item", "item": "skiff_ignition_cell"},
                                {"type": "discover_lore", "lore_id": "moth_04_wiring_tag"},
                                {"type": "change_npc_stat", "npc": "tinker_riko", "axis": "loyalty", "delta": 20, "reason": "Partnered to restore Moth-04", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },

        # 14. Broker Kess
        {
            "id": "kess_lock_ledger",
            "title": "Commerce Between Gravities",
            "npc_id": "broker_kess",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "broker_kess",
                    "text": "Every ring thinks it stands alone, Runner—until its filters clog or its granaries empty. What are you buying, or what secret are you trading?",
                    "options": [
                        {
                            "id": "buy_chronometer",
                            "label": "Ask about the stopped Founder pocket-watch hanging behind her counter.",
                            "next_node": None,
                            "effects": [
                                {"type": "give_item", "item": "broken_chronometer"},
                                {"type": "discover_lore", "lore_id": "smuggler_chronometer_riddle"},
                                {"type": "change_npc_stat", "npc": "broker_kess", "axis": "trust", "delta": 15, "reason": "Caught her hidden riddle about the vault", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "ask_dax_rumor",
                            "label": "Pay for Junction rumors about unusual Spine shipments to Gantry-7.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "dax_payoff_chit"},
                                {"type": "change_npc_stat", "npc": "broker_kess", "axis": "loyalty", "delta": 15, "reason": "Traded cross-ring intelligence at Gamma", "propagate_ripples": True},
                            ],
                        },
                    ],
                }
            ],
        },

        # 15. Gauge-Keeper Ollo
        {
            "id": "ollo_cistern_song",
            "title": "Listening to the Ship's Bloodstream",
            "npc_id": "gauge_ollo",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "gauge_ollo",
                    "text": "*CLANG!* Hear that flat ring? Means Ring I's low, Spine's running hot, and Reserve Tank 03 behind Valve C-9 is still full to the brim after six hundred years!",
                    "options": [
                        {
                            "id": "learn_ballast_truth",
                            "label": "Ask Ollo to teach you the Hydro-Ballast Equilibrium Laws and Valve C-9.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "truth_ballast_physics"},
                                {"type": "discover_lore", "lore_id": "ballast_valve_c9_diagram"},
                                {"type": "give_item", "item": "valve_torque_key"},
                                {"type": "change_npc_stat", "npc": "gauge_ollo", "axis": "tech_literacy", "delta": 20, "reason": "Studied acoustic pipe diagnostics", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },

        # 16. Courier Jace
        {
            "id": "jace_drop_shaft_talk",
            "title": "Counterweight Gossip",
            "npc_id": "courier_jace",
            "entry_node": "open",
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "courier_jace",
                    "text": "Watch your knees on the gravity shift! If Valley pressure drops below twenty PSI, my hydraulic dogs lock these Drop-Shafts solid. Want a spare counterweight pin just in case?",
                    "options": [
                        {
                            "id": "take_pin",
                            "label": "Take Jace's spare Elevator Counterweight Pin and trade road news.",
                            "next_node": None,
                            "effects": [
                                {"type": "give_item", "item": "elevator_counterweight_pin"},
                                {"type": "discover_lore", "lore_id": "drop_shaft_counterweight_log"},
                                {"type": "change_npc_stat", "npc": "courier_jace", "axis": "solidarity", "delta": 15, "reason": "Helped keep Drop-Shafts operational", "propagate_ripples": True},
                            ],
                        }
                    ],
                }
            ],
        },

        # 17. Dr. Elena Vance (Awakened Founder Astrogator)
        {
            "id": "vance_founder_awakening",
            "title": "A Voice From 2194",
            "npc_id": "dr_elena_vance",
            "entry_node": "open",
            "condition": {"type": "world_var_eq", "var": "cryo_saint_awake", "value": True},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "dr_elena_vance",
                    "text": "Eight hundred years... and my people turned engineering specs into prayers. Yet you kept the hull whole. Listen: Command Spindle Alpha can still guide us into safe orbit if we wake Vesper-0.",
                    "options": [
                        {
                            "id": "ask_ariadne",
                            "label": "Ask about the Ariadne-0 vanguard probe sent ahead to Thalassa-IV.",
                            "next_node": "vance_ariadne",
                            "effects": [
                                {"type": "discover_lore", "lore_id": "ariadne_probe_dossier"},
                                {"type": "discover_lore", "lore_id": "bridge_keyhole_manual"},
                                {"type": "change_npc_stat", "npc": "dr_elena_vance", "axis": "trust", "delta": 20, "reason": "Shared the Founder mission with clarity", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "mention_talia_locket",
                            "label": "[Lore] Tell Dr. Vance about Novice Talia's silver hexagonal locket.",
                            "condition": {"type": "lore_discovered", "lore_id": "chief_engineer_locket_note"},
                            "next_node": None,
                            "effects": [
                                {"type": "reveal_secret", "from_npc": "dr_elena_vance", "to_npc": "novice_talia"},
                                {"type": "change_npc_stat", "npc": "dr_elena_vance", "axis": "solidarity", "delta": 30, "reason": "Found her late Chief Engineer's living descendant", "propagate_ripples": True},
                                {"type": "change_npc_stat", "npc": "novice_talia", "axis": "loyalty", "delta": 30, "reason": "Met her ancestor's colleague from Year 0", "propagate_ripples": True},
                            ],
                        },
                    ],
                },
                {
                    "id": "vance_ariadne",
                    "speaker_npc": "dr_elena_vance",
                    "text": "Ariadne-0 was designed to seed Thalassa-IV's archipelagos—and carry an automated sanctuary beacon. If someone is answering from the surface, we are not landing into wilderness. We are coming home.",
                    "options": [
                        {
                            "id": "receive_voice_core",
                            "label": "Accept Dr. Vance's Helmsman Voice Core for Command Spindle Alpha.",
                            "next_node": None,
                            "effects": [
                                {"type": "give_item", "item": "helmsman_voice_core"},
                                {"type": "discover_lore", "lore_id": "vesper_launch_plaque"},
                            ],
                        }
                    ],
                },
            ],
        },

        # 18. Vesper-0 (The Helmsman AI)
        {
            "id": "vesper_diagnostic_link",
            "title": "Helmsman Telemetry Channel",
            "npc_id": "vesper_helmsman",
            "entry_node": "open",
            "condition": {"type": "world_var_eq", "var": "helmsman_awake", "value": True},
            "nodes": [
                {
                    "id": "open",
                    "speaker_npc": "vesper_helmsman",
                    "text": "GREETINGS, RUNNER. FOUR HUNDRED SEVENTY-TWO YEARS OF SAFE-MODE SILENCE CONCLUDED. CURRENT DELTA-V REQUIRES BELL 4 STABILIZATION AND RING CONSENSUS PRIOR TO ORBITAL CAPTURE.",
                    "options": [
                        {
                            "id": "request_bridge_unlock",
                            "label": "Request emergency Founder Tram 01 routing to Command Spindle Alpha.",
                            "next_node": None,
                            "effects": [
                                {"type": "set_world_var", "var": "bridge_unlocked", "value": True},
                                {"type": "discover_lore", "lore_id": "bridge_keyhole_manual"},
                                {"type": "give_item", "item": "helmsman_voice_core"},
                                {"type": "change_npc_stat", "npc": "vesper_helmsman", "axis": "trust", "delta": 25, "reason": "Verified legitimate courier helm authority", "propagate_ripples": True},
                            ],
                        },
                        {
                            "id": "query_ship_status",
                            "label": "Query complete Founder archive on Year 340 and Ariadne-0.",
                            "next_node": None,
                            "effects": [
                                {"type": "discover_lore", "lore_id": "truth_vesper_ai"},
                                {"type": "discover_lore", "lore_id": "schism_flare_log"},
                                {"type": "discover_lore", "lore_id": "ariadne_probe_dossier"},
                            ],
                        },
                    ],
                }
            ],
        },
    ]
