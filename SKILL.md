---
name: pmg-notification-fatigue-governance
description: >-
  Use when: Multiple product squads are shipping emails, push alerts, and in-app banners independently, overwhelming users. Establishes product-wide notification governance using urgency tiers, channel routing, smart batching/digests, quiet hours, and opt-out telemetry to protect user attention and retention. Produces: Audited notification inventory with CTR, volume, and prune/downgrade decisions. | Kích hoạt khi cần: Kiểm soát quá tải thông báo bằng quy tắc ưu tiên và gom nhóm Digest - Thiết lập khung quản trị thông báo toàn sản phẩm dựa trên cấp độ khẩn cấp, điều hướng kênh gửi, gom nhóm thông minh, khung giờ yên tĩnh và đo lường tỷ lệ tắt thông báo để bảo vệ sự chú ý của người dùng..
---

# Preventing User Notification Fatigue with Priority and Digest Rules (Kiểm soát quá tải thông báo bằng quy tắc ưu tiên và gom nhóm Digest)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Product Management & Agile | **Repository:** `vbc-official/pmg-notification-fatigue-governance`
> **VI Summary:** Thiết lập khung quản trị thông báo toàn sản phẩm dựa trên cấp độ khẩn cấp, điều hướng kênh gửi, gom nhóm thông minh, khung giờ yên tĩnh và đo lường tỷ lệ tắt thông báo để bảo vệ sự chú ý của người dùng.

## 1. When to Use / Khi nào kích hoạt
- Multiple product squads are shipping emails, push alerts, and in-app banners independently, overwhelming users.
- Unsubscribe rates, notification opt-outs, or mute actions are spiking.
- Designing a unified notification preference center and digest engine.
- Auditing an existing notification catalog to eliminate low-value noise.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- User attention is a shared, scarce resource: every squad's notification competes with every other squad's.
- Route by urgency and actionability: interrupt immediately only for time-sensitive, user-actionable events.
- Default to smart batching and digests for high-frequency activity rather than 1-to-1 pings.
- Give users granular, channel-level control with honest 1-click unsubscribe.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Current Notification Inventory** | List of existing triggers across Email, Mobile Push, In-App, and Slack/Webhook channels. |
| **Engagement & Opt-Out Metrics** | Open/click rates, mute/unsubscribe rates, and OS-level push permission revoke rates. |
| **Product Workflows & Personas** | Key user roles (admin vs. daily collaborator) and their tolerance for interruptions. |
| **Technical Capabilities** | Availability of digest queuing, timezone/quiet-hours data, and preference storage. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Audit and Prune Existing Triggers
  - Catalog every notification by trigger, channel, volume per user/week, click-through rate (CTR), and unsubscribe rate.
  - Retire or downgrade any non-transactional notification with < 2% CTR or high opt-out correlation.

### Step 2: Define a 4-Tier Urgency & Channel Matrix
  - Classify events into: P0 Critical/Security (immediate push+email, cannot opt out), P1 Action-Required Now (push/in-app), P2 Informational/Social (batched digest/in-app badge), P3 Marketing/Growth (strictly opt-in/unsubscribable).
  - Ban P2/P3 events from triggering immediate mobile push or SMS.

### Step 3: Design Smart Batching, Cooldowns, and Quiet Hours
  - Collapse rapid-fire events (e.g., 15 comments in 5 minutes) into a single summary notification.
  - Enforce per-user daily caps, cooldown windows, and local-timezone quiet hours (e.g., 9 PM - 8 AM) for non-P0 alerts.

### Step 4: Build a Clear Preference Center and Governance Gate
  - Group user preferences by meaningful topic (Mentions, Status Changes, Weekly Digests, Product Updates) rather than internal database event names.
  - Require a Notification Review check in every PRD before any squad can add a new external trigger.

### Step 5: Monitor Fatigue Guardrails
  - Track notifications sent per WAU, global unsubscribe rate, and OS push-revoke rate as release guardrails.
  - Run periodic experiments testing digest vs. real-time delivery on long-term retention.

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Interruptibility Rule: Immediate push/SMS is reserved exclusively for events that are both Time-Sensitive (< 1 hour) and Directly Actionable by the recipient.
- Batching Window: Group non-urgent collaborative events over a 5-to-15-minute debounce window or daily/weekly digest.
- Daily Noise Cap: Limit non-critical external notifications (email + push) per user per day unless explicitly opted into real-time firehose.
- PRD Governance Gate: Zero new notification triggers ship without an assigned Priority Tier (P0-P3) and verified opt-out path.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Letting every feature team add 'just one more email' to boost their own short-term feature metric.
- [!] Sending push notifications for vanity milestones or marketing promos, causing users to disable OS notifications permanently.
- [!] Exposing 40 confusing checkbox toggles in settings instead of clear topic-level controls.
- [!] Ignoring user timezones and blasting digest emails at 3 AM local time.

### Verification Checklist
- [ ] Audited notification inventory with CTR, volume, and prune/downgrade decisions.
- [ ] 4-tier Urgency-to-Channel routing matrix (P0-P3).
- [ ] Batching, debounce, daily cap, and quiet-hours specification.
- [ ] Topic-based preference center design and PRD governance checklist.
