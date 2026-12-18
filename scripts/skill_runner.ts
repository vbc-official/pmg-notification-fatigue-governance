import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
