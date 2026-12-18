#!/usr/bin/env python3
"""Python runner and input validator for pmg-notification-fatigue-governance."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "271",
  "slug": "pmg-notification-fatigue-governance",
  "title": "Preventing User Notification Fatigue with Priority and Digest Rules",
  "description": "Establishes product-wide notification governance using urgency tiers, channel routing, smart batching/digests, quiet hours, and opt-out telemetry to protect user attention and retention.",
  "category": "Product Management & Agile",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Current Notification Inventory",
      "detail": "List of existing triggers across Email, Mobile Push, In-App, and Slack/Webhook channels."
    },
    {
      "field": "Engagement & Opt-Out Metrics",
      "detail": "Open/click rates, mute/unsubscribe rates, and OS-level push permission revoke rates."
    },
    {
      "field": "Product Workflows & Personas",
      "detail": "Key user roles (admin vs. daily collaborator) and their tolerance for interruptions."
    },
    {
      "field": "Technical Capabilities",
      "detail": "Availability of digest queuing, timezone/quiet-hours data, and preference storage."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Audit and Prune Existing Triggers",
      "actions": [
        "Catalog every notification by trigger, channel, volume per user/week, click-through rate (CTR), and unsubscribe rate.",
        "Retire or downgrade any non-transactional notification with < 2% CTR or high opt-out correlation."
      ]
    },
    {
      "stepTitle": "Define a 4-Tier Urgency & Channel Matrix",
      "actions": [
        "Classify events into: P0 Critical/Security (immediate push+email, cannot opt out), P1 Action-Required Now (push/in-app), P2 Informational/Social (batched digest/in-app badge), P3 Marketing/Growth (strictly opt-in/unsubscribable).",
        "Ban P2/P3 events from triggering immediate mobile push or SMS."
      ]
    },
    {
      "stepTitle": "Design Smart Batching, Cooldowns, and Quiet Hours",
      "actions": [
        "Collapse rapid-fire events (e.g., 15 comments in 5 minutes) into a single summary notification.",
        "Enforce per-user daily caps, cooldown windows, and local-timezone quiet hours (e.g., 9 PM - 8 AM) for non-P0 alerts."
      ]
    },
    {
      "stepTitle": "Build a Clear Preference Center and Governance Gate",
      "actions": [
        "Group user preferences by meaningful topic (Mentions, Status Changes, Weekly Digests, Product Updates) rather than internal database event names.",
        "Require a Notification Review check in every PRD before any squad can add a new external trigger."
      ]
    },
    {
      "stepTitle": "Monitor Fatigue Guardrails",
      "actions": [
        "Track notifications sent per WAU, global unsubscribe rate, and OS push-revoke rate as release guardrails.",
        "Run periodic experiments testing digest vs. real-time delivery on long-term retention."
      ]
    }
  ],
  "rules": [
    "Interruptibility Rule: Immediate push/SMS is reserved exclusively for events that are both Time-Sensitive (< 1 hour) and Directly Actionable by the recipient.",
    "Batching Window: Group non-urgent collaborative events over a 5-to-15-minute debounce window or daily/weekly digest.",
    "Daily Noise Cap: Limit non-critical external notifications (email + push) per user per day unless explicitly opted into real-time firehose.",
    "PRD Governance Gate: Zero new notification triggers ship without an assigned Priority Tier (P0-P3) and verified opt-out path."
  ],
  "pitfalls": [
    "Letting every feature team add 'just one more email' to boost their own short-term feature metric.",
    "Sending push notifications for vanity milestones or marketing promos, causing users to disable OS notifications permanently.",
    "Exposing 40 confusing checkbox toggles in settings instead of clear topic-level controls.",
    "Ignoring user timezones and blasting digest emails at 3 AM local time."
  ],
  "checklist": [
    "Audited notification inventory with CTR, volume, and prune/downgrade decisions.",
    "4-tier Urgency-to-Channel routing matrix (P0-P3).",
    "Batching, debounce, daily cap, and quiet-hours specification.",
    "Topic-based preference center design and PRD governance checklist."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
