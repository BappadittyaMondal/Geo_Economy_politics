"""
JSON-RPC 2.0 Model Context Protocol (MCP) Server for Geo-Engine.
Implements stdio protocol for tools/list and tools/call, bridging external LLMs
(Claude Desktop, Cursor, Gemini CLI, NotebookLM sidecars) directly to the live engine.
"""

import sys
import json
from typing import Any, Dict, List, Optional

from ..core.models import SummitEvent
from ..core.query_parser import QueryParser
from ..arbitration.synthesizer import SummitSynthesizer
from ..arbitration.persona_narrator import PersonaNarrator
from ..simulation.cascading_engine import CascadingSimulationEngine, SimulationShock
from ..simulation.game_theoretic import GameTheoreticEngine
from ..storage.event_store import EventStore
from ..lenses import LENS_REGISTRY
from ..lenses.geo_economist import GeoEconomistLens
from ..ingestion.telemetry_adapter import MacroTelemetryAdapter
from ..forecasting.resolution_daemon import ForecastResolutionDaemon


class GeoEngineMCPServer:
    """Zero-dependency JSON-RPC 2.0 MCP server executing live geo_engine tools."""

    PROTOCOL_VERSION = "2024-11-05"
    SERVER_NAME = "geo-engine-mcp"
    SERVER_VERSION = "0.1.0"

    TOOLS_MANIFEST = [
        {
            "name": "geo_query",
            "description": "Run full 20-lens forensic geopolitical and geoeconomic analysis on an event or prompt.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "prompt": {
                        "type": "string",
                        "description": "The strategic query or event description to analyze."
                    },
                    "persona": {
                        "type": "string",
                        "enum": list(PersonaNarrator.ARCHETYPES.keys()),
                        "default": "neutral",
                        "description": "Strategic persona projection tradition to apply."
                    },
                    "learn_from_session": {
                        "type": "boolean",
                        "default": False,
                        "description": "Quarantine extracted candidate claims into EventStore safely without auto-promotion."
                    }
                },
                "required": ["prompt"]
            }
        },
        {
            "name": "geo_simulate",
            "description": "Simulate multi-order cascading shock propagation across 20 analytical lenses with non-linear tipping points.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "domain": {
                        "type": "string",
                        "description": "Domain of the initial shock (e.g., petro_logistics, critical_minerals, subsea_cables)."
                    },
                    "severity": {
                        "type": "number",
                        "minimum": 0.0,
                        "maximum": 1.0,
                        "description": "Shock severity magnitude between 0.0 and 1.0."
                    },
                    "description": {
                        "type": "string",
                        "default": "Exogenous Geopolitical Shock Event",
                        "description": "Textual context and parameters of the shock."
                    }
                },
                "required": ["domain", "severity"]
            }
        },
        {
            "name": "geo_red_team",
            "description": "Run 3-turn sequential game-theoretic strategic interaction (Action, Asymmetric Reaction, Domestic Backlash).",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "initiator": {"type": "string", "description": "Initiating state actor (e.g., China, USA)."},
                    "target": {"type": "string", "description": "Target state actor (e.g., India)."},
                    "domain": {"type": "string", "description": "Strategic domain of confrontation."},
                    "severity": {"type": "number", "minimum": 0.0, "maximum": 1.0, "description": "Severity of opening move."},
                    "action": {"type": "string", "description": "Description of initiating move."},
                    "intent": {"type": "string", "default": "", "description": "Declared intent."}
                },
                "required": ["initiator", "target", "domain", "severity", "action"]
            }
        },
        {
            "name": "geo_forecasts",
            "description": "Query calibrated forecasts, run elapsed ForecastResolutionDaemon checks, and compute Brier score validation.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "status": {
                        "type": "string",
                        "enum": ["ALL", "ACTIVE", "RESOLVED"],
                        "default": "ALL",
                        "description": "Filter forecasts by status."
                    },
                    "resolve_elapsed": {
                        "type": "boolean",
                        "default": False,
                        "description": "Check elapsed forecasts and optionally resolve against ground_truth_map via ForecastResolutionDaemon."
                    },
                    "ground_truth_map": {
                        "type": "object",
                        "description": "Optional mapping of forecast_id -> binary outcome (0 or 1) for elapsed Brier resolution."
                    },
                    "current_date": {
                        "type": "string",
                        "description": "Optional YYYY-MM-DD reference cutoff date for elapsed forecast evaluation."
                    }
                }
            }
        },
        {
            "name": "geo_lenses",
            "description": "Inspect the 20 analytical lenses, their primary epistemic tiers, and persona weights.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "persona": {
                        "type": "string",
                        "enum": list(PersonaNarrator.ARCHETYPES.keys()),
                        "default": "neutral",
                        "description": "Persona tradition to retrieve weight multipliers for."
                    }
                }
            }
        },
        {
            "name": "geo_ingest_audit",
            "description": "Ingest structured macroeconomic and geopolitical audit findings into SQLite EventStore.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "default": "FORENSIC_AUDIT_INDIA_1991_2026.md",
                        "description": "File path to the markdown audit document."
                    }
                }
            }
        },
        {
            "name": "geo_recalculate_deflation",
            "description": "Compute double-deflated vs single-deflated manufacturing GVA and calculate the statistical distortion divergence percentage.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "nominal_output": {"type": "number", "description": "Nominal value of gross manufacturing output."},
                    "output_deflator": {"type": "number", "description": "Deflator index for gross output (e.g., 1.02 for 2% inflation)."},
                    "nominal_input": {"type": "number", "description": "Nominal value of intermediate inputs consumed."},
                    "input_deflator": {"type": "number", "description": "Deflator index for inputs (e.g., 0.95 for 5% input deflation)."}
                },
                "required": ["nominal_output", "output_deflator", "nominal_input", "input_deflator"]
            }
        },
        {
            "name": "geo_ingest_media",
            "description": "Extract captions/transcript and ingest verified claims from a YouTube or media URL.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "YouTube or media stream URL to ingest."
                    },
                    "target_lenses": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Optional list of lenses to tag the extracted claims with."
                    }
                },
                "required": ["url"]
            }
        },
        {
            "name": "geo_arbitrate_chronology",
            "description": "Arbitrate conflicting ancient historical timelines and civilizational claims across 4 orthogonal pillars (Astronomy, Archaeology/C-14, Hydro-Geology/Saraswati, Textual/BORI).",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "event_name": {
                        "type": "string",
                        "default": "Mahabharata War Chronology",
                        "description": "Historical event to arbitrate (e.g., 'Mahabharata War Chronology', 'Ramayana Epoch')."
                    }
                }
            }
        },
        {
            "name": "geo_export_report",
            "description": "Export an intelligence report into interactive HTML dashboard, forensic Markdown, and publication-grade PDF with multilingual audio controls.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "event_name": {
                        "type": "string",
                        "default": "BRICS 2026 Summit",
                        "description": "Strategic event or summit to synthesize and export."
                    },
                    "formats": {
                        "type": "array",
                        "items": {"type": "string"},
                        "default": ["html", "md", "pdf"],
                        "description": "Formats to export ('html', 'md', 'pdf')."
                    },
                    "persona": {
                        "type": "string",
                        "default": "neutral",
                        "description": "Strategic persona projection tradition."
                    },
                    "output_dir": {
                        "type": "string",
                        "default": "reports",
                        "description": "Directory where exported files will be written."
                    }
                }
            }
        },
        {
            "name": "geo_learn_conversation",
            "description": "Distill an analytical conversation, Q&A exchange, or audit conclusion into structured ClaimItems and persist them to EventStore long-term memory.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "conversation_text": {
                        "type": "string",
                        "description": "The raw conversation text, analytical summary, or audit conclusion to learn from."
                    },
                    "session_id": {
                        "type": "string",
                        "default": "mcp_chat_learning",
                        "description": "Unique session identifier for the encounter."
                    },
                    "entity_or_subject": {
                        "type": "string",
                        "description": "Optional focal entity or subject (e.g., 'Sinauli Necropolis', 'Galwan Standoff')."
                    },
                    "parent_encounter_id": {
                        "type": "string",
                        "description": "Optional parent encounter ID (e.g., 'ENC-...') for multi-turn longitudinal encounter chaining."
                    }
                },
                "required": ["conversation_text"]
            }
        },
        {
            "name": "geo_verify_evidence",
            "description": "Run Evidence Intelligence & Fact Verification Engine to audit claims, detect statistical manipulation, verify against statutory baselines, and assign one of the 7 formal verdicts.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "The statement, claim, speech excerpt, or article to verify."
                    }
                },
                "required": ["text"]
            }
        },
        {
            "name": "geo_quantum_evaluation",
            "description": "Evaluate quantum information statecraft: multi-vector alignment superposition, Shannon entropy, collapse thresholds, observer disturbance, and Post-Quantum Cryptography (PQC) vulnerability.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "statement": {"type": "string", "default": "Multi-vector strategic alignment", "description": "Scenario statement to evaluate."},
                    "c_west": {"type": "number", "default": 0.45, "description": "Western alignment amplitude."},
                    "c_eurasia": {"type": "number", "default": 0.55, "description": "Eurasian alignment amplitude."},
                    "c_south": {"type": "number", "default": 0.70, "description": "Global South alignment amplitude."},
                    "kinetic_escalation_score": {"type": "number", "default": 0.20, "description": "Kinetic or sanctions escalation score (0.0 to 1.0)."},
                    "collapse_threshold": {"type": "number", "default": 0.75, "description": "Superposition collapse threshold."}
                }
            }
        },
        {
            "name": "geo_chokepoint_sensitivity",
            "description": "Quantify macroeconomic crude oil price shocks (CAD, CPI, OMC under-recoveries) and agrarian nutrient chokepoint vulnerabilities.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "crude_shock_usd": {"type": "number", "default": 20.0, "description": "Brent crude price shock in USD/bbl."},
                    "red_sea_blocked": {"type": "boolean", "default": False, "description": "Whether Red Sea / Bab-el-Mandeb transit is interdicted."},
                    "hormuz_risk": {"type": "number", "default": 0.30, "description": "Strait of Hormuz risk factor (0.0 to 1.0)."},
                    "buffer_months": {"type": "number", "default": 2.5, "description": "Domestic fertilizer buffer stocks in months."}
                }
            }
        },
        {
            "name": "geo_quarantine_learn",
            "description": "Execute governed autonomous safe learning: extract propositions, quarantine in SQLite, cross-verify against EIFVE, and safely promote without codebase mutation.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "text": {"type": "string", "description": "Text to ingest, extract propositions, and learn from."},
                    "source": {"type": "string", "default": "MCP Ingestion", "description": "Source provenance identifier."},
                    "auto_promote": {"type": "boolean", "default": True, "description": "Auto-promote high-confidence verified claims."},
                    "harmonize": {"type": "boolean", "default": False, "description": "Trigger multi-anchor quarantine harmonization pass."}
                },
                "required": ["text"]
            }
        },
        {
            "name": "geo_channel_audit",
            "description": "Checkpointed YouTube @Handle inventory diff, A/B title drift detection, and Phase 467/468 source credibility & splice attribution audit.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "channel_handle": {"type": "string", "description": "YouTube channel handle (e.g., @ThinkSchool)."},
                    "tab_items": {"type": "object", "description": "Optional pre-supplied tab inventory map."},
                    "playlist_items": {"type": "array", "description": "Optional pre-supplied playlist item list."},
                    "max_results": {"type": "integer", "default": 25}
                },
                "required": ["channel_handle"]
            }
        },
        {
            "name": "geo_batch_coherence_audit",
            "description": "Cross-video batch coherence audit detecting unnotified scheme splits, host variance alerts, and guest gender morphology mismatches.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "audits": {"type": "array", "description": "List of media audit dicts with media_id, title, spoken_text, channel_host, reality_score."},
                    "fetch_parliamentary_context": {"type": "boolean", "default": False}
                },
                "required": ["audits"]
            }
        }
    ]


    def __init__(self, store: Optional[EventStore] = None):
        self.store = store or EventStore()

    def handle_request(self, request: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Processes a single JSON-RPC 2.0 request dict and returns the response dict."""
        req_id = request.get("id")
        method = request.get("method")
        params = request.get("params", {})

        # Handle notifications (no id)
        if req_id is None and method == "notifications/initialized":
            return None

        if method == "initialize":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": self.PROTOCOL_VERSION,
                    "capabilities": {
                        "tools": {}
                    },
                    "serverInfo": {
                        "name": self.SERVER_NAME,
                        "version": self.SERVER_VERSION
                    }
                }
            }

        elif method == "tools/list":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "tools": self.TOOLS_MANIFEST
                }
            }

        elif method == "tools/call":
            tool_name = params.get("name")
            arguments = params.get("arguments", {})
            try:
                result_content = self.execute_tool(tool_name, arguments)
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [
                            {
                                "type": "text",
                                "text": json.dumps(result_content, indent=2, default=str)
                            }
                        ]
                    }
                }
            except Exception as e:
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {
                        "code": -32000,
                        "message": f"Tool execution failed: {str(e)}"
                    }
                }

        else:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {
                    "code": -32601,
                    "message": f"Method not found: {method}"
                }
            }

    def execute_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Any:
        """Executes the specified tool with arguments and returns structured Python objects."""
        if tool_name == "geo_query":
            prompt = arguments.get("prompt", "")
            persona = arguments.get("persona", "neutral")
            parsed_query = QueryParser.parse(prompt)
            target_countries = QueryParser.resolve_target_countries(
                parsed_query,
                default_countries=["India", "China", "Russia"],
            )
            host_c = target_countries[0] if target_countries else "India"
            target_event = SummitEvent(
                summit_name=parsed_query.target_summit,
                year=parsed_query.year,
                event_type=parsed_query.event_type,
                host_country=host_c,
                location=host_c,
                member_countries=target_countries,
                focal_date=parsed_query.focal_date,
                communique_text=prompt,
                metadata={"raw_prompt": prompt},
            )
            report = SummitSynthesizer.synthesize_report(
                summit=target_event,
                prioritized_lenses=parsed_query.prioritized_lenses,
                fixture_mode=bool(arguments.get("fixture_mode", False)),
                learn_from_session=bool(arguments.get("learn_from_session", False)),
            )
            persona_view = PersonaNarrator.apply_persona(report, persona_key=persona)
            arb_alerts = [
                a for a in (getattr(report, "epistemic_arbitration_log", None) or [])
                if "[EPISTEMIC_DOWNGRADE]" in a or "[VERIFICATION_GATE]" in a
            ] if report.overall_confidence_score <= 0.45 else []
            disambig_findings = [
                f for l in report.lens_evaluations for f in l.key_findings
                if "[NATURAL HAZARD" in f or "[VERIFICATION" in f or "[SUB-NATIONAL CHOKEPOINT" in f
            ]
            non_t0_findings = [
                f for l in report.lens_evaluations
                if l.primary_epistemic_tier.name != "TIER_0_INSUFFICIENT_EVIDENCE"
                for f in l.key_findings[:2]
                if "Calibration baseline under protocol constraints" not in f
            ]
            ordered_findings = list(dict.fromkeys(
                disambig_findings + arb_alerts + non_t0_findings + [f for l in report.lens_evaluations[:2] for f in l.key_findings[:2]]
            ))[:4]
            p_low = prompt.lower()
            wants_multi_role = bool(
                arguments.get("multi_perspectives")
                or any(r in p_low for r in ("economist", "religious", "areligious", "politician", "historian", "civilisition", "civilization", "all aspect", "all aspects"))
            )
            multi_persp = (
                {
                    pk: PersonaNarrator.apply_persona(report, persona_key=pk).get("executive_takeaway", "")
                    for pk in ("ankit_shah", "sai_deepak", "jaishankar", "sanyal", "meenakshi_jain")
                }
                if wants_multi_role
                else None
            )
            country_ledger_entries = [
                {
                    "country": c.country_name,
                    "narrative": c.public_domestic_narrative[:240],
                    "geopolitical_yield": c.geopolitical_yield[:200],
                    "hard_cash_yield_usd": c.hard_cash_yield_usd,
                    "strategic_autonomy_score": c.strategic_autonomy_score,
                    "provenance": "[HARD_DATA]" if c.hard_cash_yield_usd > 0 else "[INFERRED_BEHAVIORAL]",
                }
                for c in report.country_ledgers
            ]
            out_payload = {
                "query": prompt,
                "summit_name": getattr(report.event, "summit_name", parsed_query.target_summit),
                "secondary_summits": getattr(parsed_query, "secondary_summits", []),
                "temporal_mode": getattr(getattr(report.event, "temporal_mode", None), "value", str(getattr(report.event, "temporal_mode", ""))),
                "event_type": str(target_event.event_type),
                "prioritized_lenses": parsed_query.prioritized_lenses,
                "overall_confidence": report.overall_confidence_score,
                "persona": persona,
                "board_tier": persona_view.get("board_tier", "SECONDARY_BOARD"),
                "board_rosters": PersonaNarrator.get_board_rosters(),
                "country_ledgers_count": len(report.country_ledgers),
                "country_ledgers": country_ledger_entries,
                "strategic_resilience_channels": len(report.strategic_resilience_matrix),
                "negative_space_omissions": report.negative_space_synopsis,
                "civilizational_synthesis": persona_view.get("executive_takeaway") or report.civilizational_synthesis,
                "chanakya_optics": getattr(report, "chanakya_optics", {}),
                "layman_brief": getattr(report, "layman_intuitive_summary", None),
                "persona_recommendations": persona_view.get("strategic_recommendations", []),
                "key_findings": ordered_findings,
            }
            if multi_persp is not None:
                out_payload["multi_perspectives"] = multi_persp
            return out_payload

        elif tool_name == "geo_simulate":
            domain = arguments["domain"]
            severity = float(arguments["severity"])
            description = arguments.get("description", "Exogenous Geopolitical Shock Event")
            shock = SimulationShock(
                shock_id=f"MCP-{domain.upper()}",
                domain=domain,
                severity=severity,
                description=description,
            )
            result = CascadingSimulationEngine.simulate_shock(
                shock,
                behavioral_state=arguments.get("behavioral_state"),
            )
            return {
                "domain": result.shock.domain,
                "severity": result.shock.severity,
                "systemic_vulnerability_index": result.systemic_vulnerability_index,
                "is_tipping_point": result.systemic_phase_transition_risk,
                "critical_resilience_deficit": result.critical_tipping_lenses,
                "order_1_impacts": [i.model_dump() for i in result.order_1_impacts],
                "order_2_impacts": [i.model_dump() for i in result.order_2_impacts],
                "order_3_impacts": [i.model_dump() for i in result.order_3_impacts],
                "strategic_hedges": result.recommended_mitigations,
                "behavioral_feedback": result.behavioral_feedback,
            }

        elif tool_name == "geo_red_team":
            initiator = arguments["initiator"]
            target = arguments["target"]
            domain = arguments["domain"]
            severity = float(arguments["severity"])
            action = arguments["action"]
            intent = arguments.get("intent", "")
            interaction = GameTheoreticEngine.simulate_interaction(
                initiator_name=initiator,
                target_name=target,
                domain=domain,
                severity=severity,
                action_description=action,
                intent=intent,
                macro_stress_context=arguments.get("macro_stress_context"),
                behavioral_state=arguments.get("behavioral_state"),
            )
            return interaction.model_dump()

        elif tool_name == "geo_forecasts":
            status_filter = arguments.get("status", "ALL")
            status = None if status_filter == "ALL" else status_filter
            resolve_elapsed = bool(arguments.get("resolve_elapsed", False))
            current_date = arguments.get("current_date")
            ground_truth_map = arguments.get("ground_truth_map")
            resolution_result = None
            if resolve_elapsed or ground_truth_map:
                resolution_result = ForecastResolutionDaemon.auto_resolve_elapsed(
                    self.store,
                    ground_truth_map=ground_truth_map,
                    current_date=current_date,
                )
            records = self.store.get_forecast_ledger(status=status)
            calibration_summary = ForecastResolutionDaemon.get_ledger_calibration_summary(self.store)
            payload = {
                "status_filter": status_filter,
                "count": len(records),
                "forecasts": records,
                "calibration_summary": calibration_summary,
            }
            if resolution_result is not None:
                payload["resolution_result"] = resolution_result
            return payload

        elif tool_name == "geo_lenses":
            persona = arguments.get("persona", "neutral")
            archetype = PersonaNarrator.ARCHETYPES.get(persona, PersonaNarrator.ARCHETYPES["neutral"])
            lenses_meta = []
            for lens_cls in LENS_REGISTRY:
                name = lens_cls.__name__
                tier_obj = getattr(lens_cls, "PRIMARY_TIER", None)
                primary_tier = tier_obj.name if hasattr(tier_obj, "name") else str(tier_obj or "TIER_1")
                lenses_meta.append({
                    "registry_key": name,
                    "lens_name": getattr(lens_cls, "LENS_NAME", name),
                    "primary_tier": primary_tier,
                    "persona_weight": archetype.get("lens_weights", {}).get(name, 1.0)
                })
            return {
                "persona": persona,
                "persona_description": archetype.get("doctrinal_axis") or archetype.get("name", ""),
                "lens_count": len(lenses_meta),
                "lenses": lenses_meta
            }

        elif tool_name == "geo_ingest_audit":
            path = arguments.get("path", "FORENSIC_AUDIT_INDIA_1991_2026.md")
            claims = MacroTelemetryAdapter.extract_claims_from_audit_markdown(path)
            for claim in claims:
                self.store.record_claim(claim)
            return {
                "status": "SUCCESS",
                "source_file": path,
                "claims_ingested": len(claims),
                "message": f"Successfully ingested {len(claims)} verified claims into SQLite events.db"
            }

        elif tool_name == "geo_recalculate_deflation":
            output_nom = float(arguments["nominal_output"])
            output_def = float(arguments["output_deflator"])
            input_nom = float(arguments["nominal_input"])
            input_def = float(arguments["input_deflator"])
            res = GeoEconomistLens.calculate_double_deflated_gva(
                nominal_output=output_nom,
                output_deflator=output_def,
                nominal_input=input_nom,
                input_deflator=input_def
            )
            return res

        elif tool_name == "geo_ingest_media":
            from ..video import AudioStreamConnector
            url = str(arguments["url"])
            target_lenses = arguments.get("target_lenses")
            res = AudioStreamConnector.ingest_media_url(
                url_or_id=url,
                store=self.store,
                target_lenses=target_lenses
            )
            return res

        elif tool_name == "geo_arbitrate_chronology":
            from ..arbitration.historical_arbiter import MultiPillarChronologyArbiter
            event_name = arguments.get("event_name", "Mahabharata War Chronology")
            report = MultiPillarChronologyArbiter.arbitrate(event_name=event_name)
            return report.to_dict()

        elif tool_name == "geo_export_report":
            event_name = arguments.get("event_name", "BRICS 2026 Summit")
            formats = arguments.get("formats", ["html", "md", "pdf"])
            persona = arguments.get("persona", "neutral")
            output_dir = arguments.get("output_dir", "reports")
            summit = SummitEvent(summit_name=event_name, year=2026)
            report, files = SummitSynthesizer.synthesize_and_export(
                summit,
                export_formats=formats,
                output_dir=output_dir,
                persona=persona
            )
            return {
                "status": "SUCCESS",
                "event_name": event_name,
                "exported_files": files,
                "confidence": round(report.overall_confidence_score * 100, 1)
            }

        elif tool_name == "geo_learn_conversation":
            from ..ingestion.chat_distiller import ChatConversationDistiller
            conversation_text = arguments.get("conversation_text", "")
            session_id = arguments.get("session_id", "mcp_chat_learning")
            entity_or_subject = arguments.get("entity_or_subject")
            parent_encounter_id = arguments.get("parent_encounter_id")
            res = ChatConversationDistiller.distill_and_persist(
                conversation_text=conversation_text,
                session_id=session_id,
                store=self.store,
                entity_or_subject=entity_or_subject,
                parent_encounter_id=parent_encounter_id
            )
            return res

        elif tool_name == "geo_verify_evidence":
            from ..verification import FactVerificationEngine
            text = arguments.get("text", "")
            engine = FactVerificationEngine(self.store)
            report = engine.verify_text(text)
            return report.model_dump()

        elif tool_name == "geo_quantum_evaluation":
            from ..lenses.deep_tech import (
                QuantumInformationSieve,
                QDTWhistleblowerCognitiveStateSieve,
                QuantumHarvestNowDecryptLaterVulnerabilitySieve,
            )
            statement = str(arguments.get("statement", "Multi-vector strategic alignment"))
            st_low = statement.lower()
            c_west = float(arguments.get("c_west", 0.50 if any(w in st_low for w in ("west", "us", "nato")) else 0.45))
            c_eurasia = float(arguments.get("c_eurasia", 0.55 if any(w in st_low for w in ("eurasia", "russia", "china")) else 0.55))
            c_south = float(arguments.get("c_south", 0.75 if any(w in st_low for w in ("india", "south", "bharat")) else 0.70))
            k_score = float(arguments.get("kinetic_escalation_score", 0.80 if any(w in st_low for w in ("war", "collapse", "kinetic", "strike")) else 0.20))
            thresh = float(arguments.get("collapse_threshold", 0.75))
            diag = QuantumInformationSieve.calculate_geopolitical_superposition(
                c_west=c_west,
                c_eurasia=c_eurasia,
                c_south=c_south,
                kinetic_escalation_score=k_score,
                collapse_threshold=thresh,
            )
            _exposed = any(k in st_low for k in ("harvest now", "decrypt later", "hndl", "shor", "rsa-2048", "unmigrated", "exposed"))
            _hardened = any(k in st_low for k in ("ml-kem", "ml-dsa", "kyber", "dilithium", "qkd", "quantum hardened", "lattice migrated"))
            q_day_default = 3.5 if _exposed else (8.0 if _hardened and not _exposed else 6.0)
            mig_default = 15.0 if _exposed else (75.0 if _hardened and not _exposed else 35.0)
            c4_default = 25.0 if _exposed else (80.0 if _hardened and not _exposed else 50.0)
            q_day_yrs = float(arguments.get("q_day_horizon_years", q_day_default))
            pqc_mig_pct = float(arguments.get("pqc_migration_progress_pct", mig_default))
            c4_pqc_pct = float(arguments.get("critical_infrastructure_c4isr_pqc_pct", c4_default))
            pqc = QuantumInformationSieve.evaluate_pqc_sovereignty(
                q_day_horizon_years=q_day_yrs,
                pqc_migration_progress_pct=pqc_mig_pct,
                critical_infrastructure_c4isr_pqc_pct=c4_pqc_pct,
            )
            obs = QuantumInformationSieve.calculate_channel_observer_disturbance(
                surveillance_queries_count=int(arguments.get("surveillance_queries_count", 15 if "leak" in st_low or "surveillance" in st_low else 5)),
                leak_severity_factor=float(arguments.get("leak_severity_factor", 0.65 if "leak" in st_low else 0.40)),
                lambda_rate=float(arguments.get("lambda_rate", 0.08)),
            )
            hndl = QuantumHarvestNowDecryptLaterVulnerabilitySieve.evaluate(
                data_shelf_life_years=float(arguments.get("data_shelf_life_years", 10.0 if _hardened and not _exposed else 25.0)),
                estimated_q_day_years=q_day_yrs,
                pqc_migration_progress=min(1.0, max(0.0, pqc_mig_pct / 100.0)),
                critical_scada_quantum_risk=float(arguments.get("critical_scada_quantum_risk", 0.85 if _exposed else (0.15 if _hardened else 0.70))),
            )
            ord_eval = str(arguments.get("evaluation_order", "DUTY_THEN_FEAR")).strip().upper()
            qdt_order = QDTWhistleblowerCognitiveStateSieve.evaluate(
                psi_duty=float(arguments.get("psi_duty", 0.65)),
                psi_fear=float(arguments.get("psi_fear", 0.45)),
                theta_retaliation_rad=float(arguments.get("theta_retaliation_rad", 1.10)),
                evaluation_order=ord_eval,
            )
            proj_order = QuantumInformationSieve.calculate_non_commutative_projection_order(
                amp_primary=float(arguments.get("amp_primary", 0.70)),
                amp_secondary=float(arguments.get("amp_secondary", 0.55)),
                phase_shift_rad=float(arguments.get("phase_shift_rad", 1.05)),
                order=str(arguments.get("projection_order", "FIRST_THEN_SECOND")),
            )
            return {
                "statement": statement,
                "superposition": diag,
                "pqc_sovereignty": pqc,
                "observer_disturbance": obs,
                "hndl_vulnerability": hndl,
                "qdt_order_non_commutativity": {
                    "cognitive_order": qdt_order,
                    "projection_operator_order": proj_order,
                },
            }

        elif tool_name == "geo_chokepoint_sensitivity":
            from ..lenses.food_security import EnergyFertilizerChokepointSieve
            crude_shock = float(arguments.get("crude_shock_usd", 20.0))
            red_sea = bool(arguments.get("red_sea_blocked", False))
            hormuz = float(arguments.get("hormuz_risk", 0.30))
            buffer_m = float(arguments.get("buffer_months", 2.5))
            macro = EnergyFertilizerChokepointSieve.calculate_energy_macro_sensitivity(
                brent_price_shock_usd=crude_shock
            )
            nutrient = EnergyFertilizerChokepointSieve.calculate_nutrient_chokepoint_vulnerability(
                red_sea_bab_el_mandeb_blocked=red_sea,
                strait_of_hormuz_risk_factor=hormuz,
                domestic_soil_nutrient_buffer_months=buffer_m,
            )
            return {
                "crude_macro_sensitivity": macro,
                "nutrient_chokepoint_vulnerability": nutrient,
            }

        elif tool_name == "geo_quarantine_learn":
            from ..verification.learner import AutonomousLearner
            text = arguments.get("text", "")
            source = arguments.get("source", "MCP Ingestion")
            auto_promote = bool(arguments.get("auto_promote", True))
            harmonize = bool(arguments.get("harmonize", False))
            learner = AutonomousLearner(db_path=self.store.db_path)
            res = learner.learn_from_text(
                raw_text=text,
                source_name=source,
                auto_promote=auto_promote,
            )
            if harmonize:
                res["harmonization"] = learner.auto_harmonize_quarantine()
            return res

        elif tool_name == "geo_channel_audit":
            from ..ingestion import CheckpointedYouTubeChannelIngestor
            from ..verification import EvidentiaryTriangulator
            handle = arguments.get("channel_handle", "")
            ingestor = CheckpointedYouTubeChannelIngestor(event_store=self.store)
            tab_items = arguments.get("tab_items")
            playlist_items = arguments.get("playlist_items")
            if tab_items is not None or playlist_items is not None:
                ingest_res = ingestor.ingest_channel_inventory(
                    channel_handle=handle,
                    tab_items=tab_items,
                    playlist_items=playlist_items,
                )
            else:
                ingest_res = ingestor.fetch_via_youtube_api_v3(
                    channel_handle=handle,
                    max_results=int(arguments.get("max_results", 25)),
                )
            cred = EvidentiaryTriangulator.evaluate_creator_channel_credibility(
                unlisted_playlist_drift=float(ingest_res.get("unlisted_playlist_drift_count", 0)),
                tab_total=max(1.0, float(ingest_res.get("tab_total", 100))),
            )
            return {"ingestion": ingest_res, "credibility": cred}

        elif tool_name == "geo_batch_coherence_audit":
            from ..arbitration.synthesizer import audit_cross_video_batch_integrity
            audits = list(arguments.get("audits") or [])
            fetch_parl = bool(arguments.get("fetch_parliamentary_context", False))
            return audit_cross_video_batch_integrity(
                audits, fetch_parliamentary_context=fetch_parl
            )

        else:
            raise ValueError(f"Unknown tool: {tool_name}")



def run_stdio_server():
    """Runs the MCP server over standard input and standard output."""
    server = GeoEngineMCPServer()
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
            resp = server.handle_request(req)
            if resp is not None:
                sys.stdout.write(json.dumps(resp) + "\n")
                sys.stdout.flush()
        except Exception as e:
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": f"Parse error: {str(e)}"}
            }
            sys.stdout.write(json.dumps(err_resp) + "\n")
            sys.stdout.flush()
