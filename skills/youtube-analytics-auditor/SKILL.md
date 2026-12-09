---
name: youtube-analytics-auditor
description: Autonomous YouTube Data API v3 and YouTube Studio Analytics auditor for Gece Lore. Fetches live video views, audience retention curves, CTR, traffic sources, Shorts feed swipe-away ratio, and generates strategic weekly performance reports directly to Nextcloud.
---

# YouTube Analytics Auditor (Gece Lore Engine)

This skill enables Antigravity to autonomously audit, extract, and diagnose YouTube video and channel performance metrics using Google YouTube Data API v3 and YouTube Analytics API v2.

---

## 1. Capabilities & Surfaces

1. **Public Metrics & Competitor Benchmarking (Level 1):**
   - Video view count, like count, comment count, tag count.
   - Channel subscriber count, total video count, and historical growth.
   - Competitive gap analysis against niche lore channels (GrimDark Lore, Bedtime Sci-Fi).

2. **Studio Audience & Algorithmic Diagnostics (Level 2):**
   - **Audience Retention Curves:** Identifies the exact second viewers drop off in 10-minute long-form lore videos.
   - **Click-Through Rate (CTR):** Evaluates thumbnail visual contrast and title framing efficiency.
   - **Shorts Feed Funnel:** Measures "Viewed vs Swiped Away" percentage on vertical Shorts/Reels.
   - **Traffic Sources Breakdown:** Categorizes views into Shorts Feed, Suggested Videos, YouTube Search, and Browse Features.

---

## 2. Execution Workflow

### Run Public Audit (API Key)
```bash
python C:\Projects\enterprise-agent-skills\skills\youtube-analytics-auditor\scripts\yt_analytics_engine.py \
  --mode public \
  --channel-id UCsVpVL6p9XXWt47pCGQ6uag \
  --video-ids 9bCwNAln5Kc \
  --report-out "C:\Users\MrCoolice\Nextcloud\.Collectives\GECE LORE YouTube\03_BOLUMLER\HAFTALIK_PERFORMANS_RAPORU.md"
```

### Run Deep Studio Audit (OAuth 2.0 / Studio API)
When `client_secret.json` is provided in the skill directory:
```bash
python C:\Projects\enterprise-agent-skills\skills\youtube-analytics-auditor\scripts\yt_analytics_engine.py \
  --mode studio \
  --channel-id UCsVpVL6p9XXWt47pCGQ6uag \
  --report-out "C:\Users\MrCoolice\Nextcloud\.Collectives\GECE LORE YouTube\03_BOLUMLER\HAFTALIK_PERFORMANS_RAPORU.md"
```

---

## 3. Algorithmic Optimization Thresholds (Gece Lore Standards)

* **Shorts Viewed vs Swiped Away:**
  * Target: `> 70% Viewed`
  * Action if `< 60%`: First 2 seconds hook must have stronger acoustic tension or immediate philosophical question.
* **Long-Form Cold Open Retention (First 30 seconds):**
  * Target: `> 65% Retention`
  * Action if `< 50%`: Shorten intro monologue; lead immediately with the core tragedy or conflict.
* **Thumbnail CTR (Impressions to Clicks):**
  * Target: `> 5.5% CTR`
  * Action if `< 4.0%`: Replace thumbnail with high-contrast character focal point (e.g. glowing eyes, dark atmospheric silhouette) and refine title.

---

## 4. İlk 1.000 Abone / 4.000 Saat Büyüme Protokolü (Alt-Niş + *Double Down* + Yorum Madenciliği)

* **Alt-Niş Kümeleme (Topical Authority):** Yeni kanallarda geniş genel başlıklar yerine dar alt-niş kümeleri hedeflenir; algoritma izleyici profilini hızlı çözer (`@gecelore`: kozmik uyku & karanlık antik mitoloji; `@golgesiber`: gerçek siber saldırı hikâyeleri & telefon gizliliği).
* **Son 28 Gün Kazananını Çoğaltma (*Double Down on Winners*):** Haftalık raporda son 28 günde kanal medyan izlenmesini **`>= 2.0x`** geçen her video **`DOUBLE-DOWN WINNER`** olarak işaretlenir. Yeni alakasız konseptlere atlamak yerine hemen o kazanan videonun **2–3 kardeş bölümü / yan açısı** üretilir.
* **CTR Hacim Şerhi:** Sabit `%7+` CTR yerine CTR mutlaka **gösterim hacmi + AVD + Oturum Katkısı** ile birlikte değerlendirilir (5K gösterimde `%7` normal, 500K soğuk ana sayfa gösteriminde `%4–5` CTR bile yüksek performanstır).
* **Yorumdan Fikir Madenciliği (*Comments-to-Ideas*):** En çok izlenen videoların yorumlarındaki tekrar eden izleyici soruları ve itirazları haftalık rapora **"Organik Talep Kanıtlı 5 Yeni Fikir"** olarak çıkarılır.
