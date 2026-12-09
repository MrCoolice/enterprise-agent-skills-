# 🚀 Enterprise Agent Skills

<p align="center">
  <b>Production-grade, modular Agent Skills for Google Antigravity, Claude Code, Cursor, and AI Coding Agents.</b><br>
  <i>Enterprise SecOps • Proxmox & OPNsense Infrastructure • Modern Web Engineering • Autonomous NOC</i>
</p>

<p align="center">
  <a href="#-english">🇬🇧 English</a> •
  <a href="#-deutsch">🇩🇪 Deutsch</a> •
  <a href="#-türkçe">🇹🇷 Türkçe</a> • <a href="COMMANDS.md">🎮 <b>Commands & Prompt Cheat Sheet</b></a>
</p>

---

<p align="center">
  📖 <b>Comprehensive Deep-Dive Guide / Detaylı Mimari Rehber / Ausführlicher Architektur-Leitfaden:</b><br>
  👉 <a href="https://golgesiber.com/yazi/yapay-zeka-ajanlari-ile-sistem-yonetimi"><b>https://golgesiber.com/yazi/yapay-zeka-ajanlari-ile-sistem-yonetimi</b></a><br><br>
  🛡️ <b>Kurumsal Altyapı ve Sistem Mimarisi Rehberleri:</b> <a href="https://golgesiber.com"><b>GölgeSiber Teknik Makaleler</b></a><br>
  📖 <b>OPNsense 2026 Kılavuzu:</b> <a href="https://golgesiber.com/kitap/opnsense-2026"><b>OPNsense Kitap ve Dokümantasyon</b></a>
</p>

---

## 🇬🇧 English

### 1. What is this repository? (WHAT)
**Enterprise Agent Skills** is an open-source, modular collection of **66 battle-tested agent skills** engineered for autonomous AI agents (**Google Antigravity**, **Claude Code**, **Cursor**, and CLI-based LLMs). 

Instead of dumping massive, monolithic prompts into your AI chats, an **Agent Skill** is a structured, on-demand operational playbook (`SKILL.md`). It provides the AI agent with domain-specific knowledge, exact command execution recipes, safety boundaries, and validation checklists only when the specific task is triggered.

This repository covers 6 core operational pillars:
1. **Perimeter SecOps & Networking:** OPNsense 7-layer audits, Cloudflare Zero Trust / WAF, UniFi Wi-Fi, network troubleshooting.
2. **Virtualization & Storage:** Proxmox VE 8, ZFS pools, SSD TBW protection, Proxmox Backup Server (PBS) deduplication.
3. **Application Layer & Containers:** Hardened Docker Compose, systemd sandboxing, Nextcloud occ lifecycle.
4. **Autonomous NOC & Alerting:** Uptime Kuma monitoring, GoAccess log analytics, Telegram interactive NOC bots.
5. **Code & Web Engineering:** 6-phase source code vulnerability audits, Next.js 16 / React 19 / Core Web Vitals optimization.
6. **Publishing & Growth:** Editorial technical architecture diagrams, B5 book typesetting, SEO/llms.txt engines.

### 2. Why use Agent Skills? (WHY)
When using standard LLM prompts for mission-critical infrastructure, three major failure points occur:
* **Context Window Pollution:** Pasting 2,000 lines of firewall rules and Linux guidelines exhausts the model's token budget and degrades reasoning performance.
* **Hallucinations & Risk of Destruction:** A generic AI might propose destructive commands (e.g. `rm -rf`, uncontrolled firewall restarts, or breaking ZFS pools) without checking state.
* **Lack of Repeatable Standards:** Every engineer receives slightly different outputs depending on how they frame their prompt.

**How Agent Skills solve this:**
* 🎯 **Dynamic Skill Discovery:** The agent loads *only* the relevant skill when needed (e.g. calling `opnsense-proxmox-secops` only when inspecting firewall files).
* 🛡️ **Read-Only-First Guardrails:** Skills enforce strict pre-flight safety checks (e.g. static XML analysis before any real change, least-privilege credentials).
* ⚡ **CLI-First & Zero-Dependency:** 90% of these skills require no third-party plugins or complex setups—they leverage native CLI tools (`pvesh`, `qm`, `docker`, `curl`, `git`, `python`).

### 3. How to install and use? (HOW)

#### Global Installation (Recommended for Antigravity & Claude Code)
Installs skills globally so they are available across all your workspaces and conversations:

**Windows (PowerShell):**
```powershell
# Clone the repository
git clone https://github.com/MrCoolice/enterprise-agent-skills-.git

# Copy skills to your Antigravity global configuration
Copy-Item -Recurse -Force .\enterprise-agent-skills-\skills\* "$HOME\.gemini\config\skills\"
```

**Linux / macOS (Bash):**
```bash
# Clone the repository
git clone https://github.com/MrCoolice/enterprise-agent-skills-.git

# Copy skills to global configuration
mkdir -p ~/.gemini/config/skills
cp -r enterprise-agent-skills-/skills/* ~/.gemini/config/skills/
```

#### Option B: Single Skill Download (Download Only What You Need)
If you only want one specific skill (e.g. `opnsense-proxmox-secops`), you don't need to clone the entire repo:

**Windows (PowerShell):**
```powershell
$skill = "opnsense-proxmox-secops"
New-Item -ItemType Directory -Force -Path "$HOME\.gemini\config\skills\$skill"
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/MrCoolice/enterprise-agent-skills-/main/skills/$skill/SKILL.md" -OutFile "$HOME\.gemini\config\skills\$skill\SKILL.md"
```

**Linux / macOS (curl):**
```bash
skill="opnsense-proxmox-secops"
mkdir -p ~/.gemini/config/skills/$skill
curl -sSL "https://raw.githubusercontent.com/MrCoolice/enterprise-agent-skills-/main/skills/$skill/SKILL.md" -o ~/.gemini/config/skills/$skill/SKILL.md
```

**Or using `degit` (Easiest for npm users):**
```bash
npx degit MrCoolice/enterprise-agent-skills-/skills/opnsense-proxmox-secops ~/.gemini/config/skills/opnsense-proxmox-secops
```

#### How to Trigger in Chat
Once installed, your agent automatically detects and triggers the skills based on user intent. You can also invoke them directly:
* *"Audit my OPNsense config.xml using opnsense-proxmox-secops rules."*
* *"Optimize my Proxmox VE ZFS pool and check SSD TBW endurance using proxmox-ve-ops."*
* *"Perform a 6-phase adversarial code security audit on this API route."*

---

## 🇩🇪 Deutsch

### 1. Was ist dieses Repository? (WAS)
**Enterprise Agent Skills** ist eine quelloffene, modulare Sammlung von **66 praxiserprobten Agent-Fähigkeiten (Skills)**, entwickelt für autonome KI-Coding-Agenten (**Google Antigravity**, **Claude Code**, **Cursor** und LLM-Terminals).

Anstatt riesige, unübersichtliche System-Prompts in den KI-Kontext zu laden, ist ein **Agent Skill** ein strukturiertes, bedarfsgesteuertes Playbook (`SKILL.md`). Es versorgt den KI-Agenten genau dann mit Fachwissen, Befehlsfolgen, Sicherheitsregeln und Checklisten, wenn die jeweilige Aufgabe anfällt.

Das Repository umfasst 6 zentrale Domänen:
1. **Perimeter SecOps & Netzwerke:** 7-Schichten OPNsense Audits, Cloudflare Zero Trust / WAF, UniFi WLAN, 6-stufige Netzwerkanalyse.
2. **Virtualisierung & Storage:** Proxmox VE 8, ZFS-Speicherpools, SSD TBW Schutz, Proxmox Backup Server (PBS) Deduplizierung.
3. **Container & Applikationen:** Gehärtetes Docker Compose auf Debian 13 LXC, systemd-Dienste, Nextcloud occ Wartung.
4. **Autonomes NOC & Monitoring:** Uptime Kuma Überwachung, GoAccess Echtzeit-Logs, Telegram NOC-Bots mit Genehmigungs-Workflow.
5. **Code & Web Engineering:** 6-Phasen Quellcode-Schwachstellenjagd, Next.js 16 / React 19 / Core Web Vitals (Lighthouse 95+).
6. **Publikation & Business:** Technische Architekturdiagramme, B5-Buchsatz, autonome SEO/GEO Content-Engine.

### 2. Warum Agent Skills einsetzen? (WARUM)
Bei der Verwaltung kritischer IT-Infrastrukturen stoßen gewöhnliche KI-Prompts schnell an ihre Grenzen:
* **Überfüllter Kontext:** Das ständige Kopieren von Richtlinien verbraucht wertvolle Tokens und verringert die logische Schärfe des Modells.
* **Halluzinationen & Ausfallrisiken:** Eine ungesicherte KI schlägt womöglich riskante Befehle vor (z. B. ungetestete Neustarts, Überschreiben von Firewall-Regeln).
* **Mangelnde Reproduzierbarkeit:** Ohne feste Standards weichen die Ergebnisse bei jeder Anfrage voneinander ab.

**Die Lösung durch Agent Skills:**
* 🎯 **Modulare Aktivierung:** Der Agent liest nur das Regelwerk, das für das aktuelle Problem relevant ist.
* 🛡️ **Read-Only-First Sicherheitsprinzip:** Zuerst wird der Zustand passiv analysiert (z. B. statische XML-Prüfung), bevor Aktionen vorgeschlagen werden.
* ⚡ **CLI-First & Null-Abhängigkeiten:** 90 % aller Skills laufen direkt mit Standard-CLI-Tools (`pvesh`, `qm`, `docker`, `curl`, `git`, `python`) ohne Zusatzsoftware.

### 3. Wie wird es installiert und genutzt? (WIE)

#### Globale Installation (Antigravity & Claude Code)

**Windows (PowerShell):**
```powershell
git clone https://github.com/MrCoolice/enterprise-agent-skills-.git
Copy-Item -Recurse -Force .\enterprise-agent-skills-\skills\* "$HOME\.gemini\config\skills\"
```

**Linux / macOS (Bash):**
```bash
git clone https://github.com/MrCoolice/enterprise-agent-skills-.git
mkdir -p ~/.gemini/config/skills
cp -r enterprise-agent-skills-/skills/* ~/.gemini/config/skills/
```

#### Option B: Einzelne Fähigkeit herunterladen (Nur das Nötigste)
Wenn Sie nur eine bestimmte Fähigkeit (z. B. `opnsense-proxmox-secops`) benötigen, müssen Sie nicht das gesamte Repository klonen:

**Windows (PowerShell):**
```powershell
$skill = "opnsense-proxmox-secops"
New-Item -ItemType Directory -Force -Path "$HOME\.gemini\config\skills\$skill"
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/MrCoolice/enterprise-agent-skills-/main/skills/$skill/SKILL.md" -OutFile "$HOME\.gemini\config\skills\$skill\SKILL.md"
```

**Linux / macOS (curl):**
```bash
skill="opnsense-proxmox-secops"
mkdir -p ~/.gemini/config/skills/$skill
curl -sSL "https://raw.githubusercontent.com/MrCoolice/enterprise-agent-skills-/main/skills/$skill/SKILL.md" -o ~/.gemini/config/skills/$skill/SKILL.md
```

**Oder mit `degit` (Für Node.js-Entwickler):**
```bash
npx degit MrCoolice/enterprise-agent-skills-/skills/opnsense-proxmox-secops ~/.gemini/config/skills/opnsense-proxmox-secops
```

#### Beispiel-Befehle im Chat:
* *"Prüfe meine OPNsense config.xml nach den Regeln von opnsense-proxmox-secops."*
* *"Optimiere mein Proxmox VE ZFS-Setup und prüfe das SSD TBW-Budget mit proxmox-ve-ops."*
* *"Führe ein 6-stufiges Sicherheitsaudit für diesen Next.js API-Endpunkt durch."*

---

## 🇹🇷 Türkçe

### 1. Bu Depo Nedir? (NE)
**Enterprise Agent Skills**, otonom yapay zeka ajanları (**Google Antigravity**, **Claude Code**, **Cursor**) ve komut satırı LLM sistemleri için geliştirilmiş, kurumsal düzeyde **66 modüler ajanik beceri (Agent Skill)** içeren açık kaynaklı bir kütüphanedir.

Yapay zekaya her seferinde yüzlerce satırlık genel kural metinleri (prompt) yapıştırmak yerine, **Agent Skill** mimarisi ajana sadece ihtiyaç anında çağrılan yapılandırılmış bir işletim rehberi (`SKILL.md`) sunar.

Depodaki beceriler 6 ana operasyonel katmanı kapsar:
1. **Çevre Güvenliği ve Ağ (SecOps):** OPNsense 7 katmanlı statik denetim, Cloudflare Zero Trust / WAF, UniFi Wi-Fi, canlı kesinti teşhisi.
2. **Sanallaştırma ve Depolama:** Proxmox VE 8 yönetimi, ZFS havuzları, SSD TBW bütçe koruması, PBS tekilleştirilmiş yedekleme.
3. **Uygulama ve Konteyner:** Debian 13 LXC üzerinde sıkılaştırılmış Docker Compose, systemd servisleri, Nextcloud occ operasyonları.
4. **Otonom NOC ve Alarm:** Uptime Kuma izleme, GoAccess canlı log analitiği, Telegram altyapı botları ve yetkili onay mekanizması.
5. **Kod Güvenliği ve Web Mühendisliği:** 6 aşamalı kaynak kod zaafiyet avcılığı, Next.js 16, React 19, Core Web Vitals (Lighthouse 95+).
6. **Yayıncılık ve Büyüme:** Yayın kalitesinde mimari diyagramlar (SVG/HTML), B5 kitap dizgisi, otonom SEO ve llms.txt motoru.

### 2. Neden Agent Skill Kullanmalısınız? (NİÇİN)
Kritik sunucu ve ağ altyapılarını sıradan sohbet pencereleri üzerinden yönetmeye çalışmak üç temel risk doğurur:
* **Bağlam Kirliliği (Context Bloat):** Bütün kuralları tek bir sohbete yüklemek yapay zekanın dikkat penceresini daraltır ve mantıksal hatalara yol açar.
* **Halüsinasyon ve Kesinti Riski:** Kural sınırları çizilmemiş bir model, sunucuda telafisi güç yıkıcı komutlar önerebilir veya servisleri aniden durdurabilir.
* **Standart Eksikliği:** Her komut isteminde farklı ve öngörülemeyen çıktılar üretilir.

**Agent Skill Mimarisi Bunu Nasıl Çözer:**
* 🎯 **Dinamik Yükleme:** Ajan yalnızca ilgili görevi yürüteceği zaman o beceriyi bağlamına alır.
* 🛡️ **Salt-Okunur Güvenlik Önceliği (Read-Only-First):** Herhangi bir değişiklik yapılmadan önce durum pasif olarak doğrulanır (örneğin OPNsense için önce statik XML analizi).
* ⚡ **Sıfır Bağımlılık (CLI-First):** Becerilerin %90'ı ek eklenti gerektirmeden doğrudan sistem araçlarıyla (`pvesh`, `qm`, `docker`, `curl`, `git`, `python`) çalışır.

### 3. Nasıl Kurulur ve Kullanılır? (NASIL)

#### Genel Kurulum (Antigravity & Claude Code İçin Önerilen)
Becerileri tüm projelerinizde ve sohbetlerinizde kullanılabilir hale getirmek için genel dizine kopyalayın:

**Windows (PowerShell):**
```powershell
# Depoyu klonlayın
git clone https://github.com/MrCoolice/enterprise-agent-skills-.git

# Becerileri Antigravity yapılandırma dizinine aktarın
Copy-Item -Recurse -Force .\enterprise-agent-skills-\skills\* "$HOME\.gemini\config\skills\"
```

**Linux / macOS (Bash):**
```bash
# Depoyu klonlayın
git clone https://github.com/MrCoolice/enterprise-agent-skills-.git

# Becerileri yapılandırma dizinine aktarın
mkdir -p ~/.gemini/config/skills
cp -r enterprise-agent-skills-/skills/* ~/.gemini/config/skills/
```

#### Seçenek B: Tekil Beceri İndirme (Sadece İhtiyacınız Olanı Alın)
Tüm repoyu klonlamak yerine sadece tek bir beceriyi (örneğin `opnsense-proxmox-secops`) kullanmak isterseniz:

**Windows (PowerShell):**
```powershell
$skill = "opnsense-proxmox-secops"
New-Item -ItemType Directory -Force -Path "$HOME\.gemini\config\skills\$skill"
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/MrCoolice/enterprise-agent-skills-/main/skills/$skill/SKILL.md" -OutFile "$HOME\.gemini\config\skills\$skill\SKILL.md"
```

**Linux / macOS (curl):**
```bash
skill="opnsense-proxmox-secops"
mkdir -p ~/.gemini/config/skills/$skill
curl -sSL "https://raw.githubusercontent.com/MrCoolice/enterprise-agent-skills-/main/skills/$skill/SKILL.md" -o ~/.gemini/config/skills/$skill/SKILL.md
```

**Veya `degit` ile (Tek Komutla Klasör Çekme):**
```bash
npx degit MrCoolice/enterprise-agent-skills-/skills/opnsense-proxmox-secops ~/.gemini/config/skills/opnsense-proxmox-secops
```

#### Sohbette Nasıl Kullanılır?
Kurulum tamamlandıktan sonra ajana doğrudan görevinizi söylemeniz yeterlidir:
* *"opnsense-proxmox-secops becerisini kullanarak paylaştığım config.xml dosyasını 7 katmanlı denetle."*
* *"proxmox-ve-ops kurallarına göre ZFS depolama havuzunun SSD TBW sağlığını analiz et."*
* *"Bu API endpointi üzerinde code-security-audit kurallarıyla 6 fazlı zaafiyet taraması yap."*

---

## 📋 66 Skills Directory / Beceri Dizini / Fähigkeiten-Katalog

| Skill Name | 🇬🇧 English Description | 🇩🇪 Deutsche Beschreibung | 🇹🇷 Türkçe Açıklama |
| :--- | :--- | :--- | :--- |
| **`opnsense-proxmox-secops`** | 7-layer static security audits for OPNsense, VLAN/DMZ segmentation, and WireGuard hardening. | 7-Schichten OPNsense Sicherheitsaudit, VLAN/DMZ-Segmentierung und WireGuard-Härtung. | OPNsense 7 katmanlı statik güvenlik denetimi, VLAN/DMZ segmentasyonu ve WireGuard sıkılaştırma. |
| **`proxmox-ve-ops`** | Proxmox VE VM/LXC lifecycle, ZFS pool protection, SSD TBW budgets, and PBS deduplicated backups. | Proxmox VE VM/LXC Lifecycle, ZFS-Speicherpools, SSD TBW Schutz und PBS Backup-Deduplizierung. | Proxmox VE VM/LXC yaşam döngüsü, ZFS depolama havuzları, SSD TBW koruması ve PBS tekilleştirilmiş yedekleme. |
| **`cloudflare-edge-proxy-secops`** | Cloudflare Edge WAF rules, Zero Trust tunnels (cloudflared), NPMplus proxy hosts, and CrowdSec. | Cloudflare Edge WAF, Zero Trust Tunnel (cloudflared), NPMplus Reverse-Proxy und CrowdSec. | Cloudflare WAF kuralları, Zero Trust tünelleri (cloudflared), NPMplus ters proxy ve CrowdSec entegrasyonu. |
| **`homelab-network-troubleshoot`** | 6-step live network & service diagnostics across VLANs, DNS, OPNsense, and reverse proxies. | 6-stufige Live-Netzwerk- und Dienstdiagnose für VLANs, DNS, OPNsense und Reverse-Proxies. | Canlı ağ, DNS, 502/504 servis kesintileri ve UniFi/VLAN trafiği için 6 adımlı canlı teşhis. |
| **`unifi-wifi-hotspot-ops`** | UniFi OS Server AP management, RF channel and roaming tuning, and captive guest portal engineering. | UniFi OS AP-Verwaltung, RF-Kanal- und Roaming-Optimierung und Gäste-Captive-Portal. | UniFi Controller AP yönetimi, RF kanal ve dolaşım optimizasyonu, 5651 uyumlu misafir portalı. |
| **`docker-linux-deploy-ops`** | Docker Compose hardening on Debian LXC/VM, systemd unit generation, and zero-downtime deploys. | Docker Compose Härtung auf Debian LXC/VM, systemd-Dienste und Zero-Downtime-Deployment. | Debian 13 LXC/VM Docker Compose sıkılaştırma, systemd servisleri ve sıfır kesintili dağıtım. |
| **`observability-monitoring-ops`** | Uptime Kuma monitors, GoAccess real-time log analytics, Grafana/Prometheus, and blameless postmortems. | Uptime Kuma Monitoring, GoAccess Log-Analytik, Grafana/Prometheus und Postmortem-Analysen. | Uptime Kuma izleme, GoAccess gerçek zamanlı log analitiği, Grafana/Prometheus ve postmortem (RCA). |
| **`nextcloud-selfhosted-ops`** | Self-hosted Nextcloud occ maintenance, PHP/Redis/APCu caching tuning, and OnlyOffice integration. | Nextcloud occ Wartungsbefehle, PHP/Redis/APCu Performance-Tuning und OnlyOffice Integration. | Nextcloud occ bakım komutları, PHP/Redis/APCu optimizasyonu ve OnlyOffice entegrasyonu. |
| **`code-security-audit`** | Adversarial 6-phase source-code security audit and vulnerability hunting across fullstack apps. | 6-Phasen Quellcode-Sicherheitsaudit und Schwachstellensuche für Fullstack-Anwendungen. | Next.js, FastAPI, PHP ve Python kod tabanları için 6 fazlı kaynak kod zaafiyet avcılığı. |
| **`web-quality-modern-guidance`** | Modern web engineering, Core Web Vitals optimization, Next.js 16, React 19, and Lighthouse 95+. | Moderne Webentwicklung, Core Web Vitals Optimierung, Next.js 16, React 19 und Lighthouse 95+. | Next.js 16, React 19, Prisma, Tailwind, Core Web Vitals (LCP/INP/CLS) ve Lighthouse 95+ optimizasyonu. |
| **`frontend-design`** | Distinctive, production-grade frontend design ideation, design-tokens, and accessibility audits. | Hochwertiges Frontend-Design, Design-Tokens, Barrierefreiheit und umfassende UX-Audits. | Üst düzey kullanıcı arayüzü tasarımı, tasarım tokenleri, erişilebilirlik ve UX denetimleri. |
| **`editorial-web-design-studio`** | Anti-AI-slop art direction, DESIGN.md systems, Web Audio micro-sounds, and interaction design. | Anti-AI-Slop Art Direction, DESIGN.md Systeme, Web Audio Mikro-Sounds und Interaktionsdesign. | Anti-AI-slop sanat yönetimi, mikro ses efektleri (Web Audio), animasyonlar ve marka tasarımı. |
| **`editorial-architecture-diagrams`** | Publication-grade technical architecture diagrams, print-ready SVG/PNG figures, and HTML topologies. | Publikationsreife Architekturdiagramme, druckfertige SVG/PNG-Abbildungen und HTML-Topologien. | Yayın kalitesinde ağ mimarisi şemaları, baskıya hazır SVG/PNG figürleri ve HTML topolojileri. |
| **`technical-book-publishing`** | Technical book authoring, cross-reference governance, and B5 print/PDF/EPUB typesetting. | Verfassen von Fachbüchern, Querverweis-Prüfung und B5-Druck/PDF/EPUB-Satz. | Teknik kitap yazımı, çapraz referans denetimi ve B5 baskı/PDF/EPUB profesyonel dizgisi. |
| **`telegram-bot-alerting-ops`** | Python/Bash NOC alerting bots, ZED/OOM watchers, inline approval dialogs, and alert cooldowns. | Python/Bash NOC-Alerting-Bots, ZED/OOM Watcher, interaktive Genehmigungen und Alarm-Cooldowns. | Telegram NOC alarm botları, ZED/OOM takipçileri, inline yetkili onay mekanizması ve cooldown yönetimi. |
| **`whatsapp-bot-gateway-ops`** | Dual-mode WhatsApp gateway engineering (Baileys engine and Meta Cloud API) with HMAC webhooks. | Dual-Mode WhatsApp Gateway Entwicklung (Baileys Engine & Meta Cloud API) mit HMAC Webhooks. | Çift modlu WhatsApp bot ağ geçidi mühendisliği (Baileys ve Meta Cloud API) ve HMAC webhook güvenliği. |
| **`wordpress-woocommerce-ops`** | Safe WP-CLI operations as www-data, HPOS performance tuning, PHP 8.4-FPM, and custom plugin hardening. | Sichere WP-CLI Befehle als www-data, HPOS Performance-Tuning, PHP 8.4-FPM und Plugin-Härtung. | Güvenli www-data WP-CLI komutları, HPOS performans optimizasyonu, PHP 8.4-FPM ve eklenti sıkılaştırma. |
| **`matomo-analytics-ops`** | Self-hosted Matomo analytics Reporting API queries, JS tracking, and KVKK/GDPR privacy compliance. | Matomo Analytics Reporting API Abfragen, JS-Tracking und DSGVO/KVKK Datenschutz-Audits. | Self-hosted Matomo analitik Reporting API sorguları, JS izleme ve KVKK/GDPR gizlilik uyumluluğu. |
| **`video-director-engine`** | Code-rendered programmatic videos (Remotion), shot recipes, ElevenLabs TTS/SFX, and FFmpeg audio gating. | Code-gerendertes Video (Remotion), Schnitt-Rezepte, ElevenLabs TTS/SFX und FFmpeg Audio-Mastering. | Kodla video üretimi (Remotion), çekim tarifleri, ElevenLabs seslendirme ve FFmpeg ses mühendisliği. |
| **`native-pptx-presentations`** | Native PowerPoint (.pptx) deck generation from Markdown/PDF into corporate shapes, charts, and speaker notes. | Generierung nativer PowerPoint (.pptx) Folien aus Markdown/PDF mit Firmenvorlagen und Diagrammen. | Markdown/PDF kaynaklarından native düzenlenebilir PowerPoint (.pptx) sunum ve slayt üretimi. |
| **`quiz-word-game-master`** | Interactive HTML5 Canvas games, state machines, Web Audio FX, haptic feedback, and retention mechanics. | Interaktive HTML5 Canvas Spiele, State Machines, Web Audio FX, Haptik und Retention-Mechaniken. | İnteraktif HTML5 Canvas oyunları, durum makineleri, Web Audio efektleri ve mobil tutundurma mekaniği. |
| **`seo-content-master`** | Autonomous SEO/GEO content and audit engine, Wikidata entities, and llms.txt generation. | Autonome SEO/GEO Content-Engine, Wikidata Entitäten, PAS/BAB Copywriting und llms.txt Erstellung. | Otonom Türkçe ve küresel SEO içerik motoru, Wikidata varlıkları, PAS/BAB metinleri ve llms.txt üretimi. |
| **`social-media-growth`** | Multi-agent social media growth factory for Instagram, LinkedIn, and YouTube (60/25/15 rhythm). | Multi-Agenten Social Media Wachstumsfabrik für Instagram, LinkedIn und YouTube (60/25/15 Rhythmus). | Instagram, LinkedIn ve YouTube için çoklu ajan sosyal medya ve büyüme fabrikası. |
| **`founder-gtm-growth-council`** | Solo-founder idea validation, MVP scoping, value pricing psychology, and GTM launch roadmaps. | Ideenvalidierung für Solo-Gründer, MVP-Scoping, wertbasierte Preisgestaltung und GTM-Launch. | Fikir doğrulama, MVP kapsam belirleme, değer tabanlı fiyatlandırma ve GTM lansman stratejisi. |
| **`str-revenue-listing-master`** | Short-term rental revenue management, competitor rate benchmarking, and OTA parity. | Kurzzeitmiete-Ertragsmanagement, Mitbewerber-Preisanalyse und OTA-Provisionsparität. | Kısa dönem kiralama gelir yönetimi, rakip gecelik fiyat kıyaslama ve OTA komisyon paritesi. |
| **`steam-library-assistant`** | Steam library analysis, playtime statistics, co-op matching, and local disk transfer workflows. | Steam-Bibliotheksanalyse, Spielzeit-Statistiken, Co-Op-Matching und Festplatten-Spieletransfer. | Steam kütüphane analizi, oynama istatistikleri ve yerel sürücüler arası oyun taşıma otomasyonu. |

---

## 🎮 Command & Trigger Cheat Sheet (Komut ve İstek Sözlüğü)
For the complete list of exact trigger prompts and multi-agent syntax (Google Antigravity, Claude Code, Cursor), see:  
👉 **[COMMANDS.md](COMMANDS.md)** — *Full copy-pasteable prompt triggers for all 66 skills in Turkish, English, and German.*

---

## 🎨 Creative Design, Motion & GameDev Reference Stack (İlham ve Tasarım Kütüphanesi)

The frontend, motion design, and game development skills in this repository (`editorial-web-design-studio`, `quiz-word-game-master`, `video-director-engine`, `web-quality-modern-guidance`) incorporate architectural patterns and animation physics inspired by premier creative benchmarks:

| Resource | Primary Domain | Integrated Skill & Capability |
| :--- | :--- | :--- |
| **[Ponytail](https://github.com/DietrichGebert/ponytail)** | Senior Anti-Overengineering | **`web-quality-modern-guidance`**: The 4-step *Ladder of Laziness* enforcing browser native APIs, existing helpers, and pure CSS before writing any JS. |
| **[Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance)** | Chrome Web Standards | **`web-quality-modern-guidance`**: Official Google Chrome benchmarks for Next.js 16, React 19, strict Core Web Vitals, and Lighthouse 95+. |
| **[NullMotion](https://github.com/blixvip/NullMotion)** | Zero-Dep Motion Curves | **`video-director-engine`** / **`editorial-web-design-studio`**: After Effects precision Bezier & spring physics curves for buttery-smooth SVG/UI micro-animations. |
| **[Brag](https://github.com/latent-spaces/brag)** | Viral Product Launch Demos | **`video-director-engine`**: 30-second high-energy product launch video recipes (`/brag`) with pain hooks, before/after flashes, and -14 LUFS sound mastery. |
| **[Lemo Opuscar](https://github.com/lemomo-ai/lemo-opuscar)** | Cinematic Film Archetypes | **`video-director-engine`**: 99 code-rendered film styles and aesthetic archetypes for programmatic Remotion video storyboards. |
| **[UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** | Design Intelligence & Taste Engine | **`editorial-web-design-studio`** / **`frontend-design`**: Strict 4px/8px rhythm, optical alignment, and fluid clamp typography preventing generic AI-slop. |
| **[Taste Skill (Emil Kowalski)](https://tasteskill.dev)** | Tactile Interaction Design | **`editorial-web-design-studio`**: Spring physics, dampening transitions, micro-haptics, and real-browser polish gates. |
| **[Spec-Kit (SDD)](https://github.com/compnew2006/Spec-Kit-Antigravity-Skills)** | Spec-Driven Development & ADR | **`web-quality-modern-guidance`**: 1-page architectural specification (`SPEC.md` / ADR) approval gate before executing multi-file refactors. |
| **[Google Labs Stitch](https://github.com/google-labs-code/stitch-skills)** | Rapid Wireframe & HTML Converter | **`editorial-web-design-studio`**: Transforming raw HTML wireframes and DOM snippets into typed, accessible Tailwind/shadcn components. |
| **[Luxury UI Suite](https://uiverse.io)** | Premium UI Component Stack | **`editorial-web-design-studio`**: Curated patterns from **Vengeance UI**, **Animate UI** (shadcn motion), **Uiverse.io** (pure CSS), **Forge UI** (GSAP/Motion), and **UI Lora** (universal web/mobile). |
| **[Jiro.build](https://jiro.build)** | AI-Ready Component Prompts | **`editorial-web-design-studio`** / **`frontend-design`**: Modular Bento Grids, glassmorphic pricing tables, and copy-paste Tailwind section architectures. |
| **[Reelfolio.io](https://reelfolio.io)** | Animated Showreels & Mockups | **`video-director-engine`**: Transforming static screenshots into high-impact 3D device showreels and launch teasers (1080x1920 & 1920x1080). |
| **[60fps.design](https://60fps.design)** | Buttery-Smooth 60 FPS Physics | **`quiz-word-game-master`**: Spring physics (`cubic-bezier`), card flip 3D transforms, haptic shake feedback, and particle bursts. |
| **[Inspora.design](https://inspora.design)** | Bespoke Editorial Art Direction | **`editorial-web-design-studio`**: Anti-AI-slop typography, bold asymmetrical layouts, and high-contrast dark theme aesthetics. |

---

## ⚡ Optional MCP Integrations / Optionale MCP Server / Opsiyonel MCP Sunucuları

| Skill | Optional MCP Server | 🇬🇧 Capability Unlocked | 🇩🇪 Freigeschaltete Funktion | 🇹🇷 Sağladığı Ekstra Yetenek |
| :--- | :--- | :--- | :--- | :--- |
| **`seo-content-master`** | **Firecrawl MCP**<br>**Perplexity PAI MCP**<br>**GSC MCP** | Dynamic JS DOM scraping, live SERP citation audits, and Google Search Console quick-wins. | Dynamisches JS-Scraping, Live-SERP-Zitierungsprüfung und Google Search Console Optimierung. | Dinamik JS sitelerini kazıma, canlı SERP kaynak teyidi ve GSC 4-15. sıra sıçrama denetimi. |
| **`code-security-audit`** | **OWASP Cheat Sheet Matrix**<br>**Sherlock OSINT** | Enterprise defensive baseline (SSRF, JWT, SQLi) and username threat surface mapping. | Enterprise Sicherheitsleitfaden (SSRF, JWT, SQLi) und Identitäts-Angriffsflächen-Audit. | OWASP savunma matrisi (SSRF, JWT, SQLi) ve 400+ sitede kullanıcı adı sızıntı haritalama. |
| **`unifi-wifi-hotspot-ops`** | **UniFi Network MCP**<br>**Wifite2 Audit Engine** | AP telemetry, captive portal logs, and WPA3/PMF & WPS disable security verification. | AP-Telemetrie, Captive-Portal-Logs und WPA3/PMF & WPS Sicherheitsüberprüfung. | AP telemetrisi, 5651 portal logları, WPA3/PMF ve WPS kapalılık güvenlik doğrulaması. |
| **`editorial-web-design-studio`**<br>**`frontend-design`** | **Chrome DevTools MCP**<br>**Mobbin MCP** | Live computed CSS extraction, network waterfall audits, and access to 600k+ UI screens. | Auslesen von Live-CSS-Werten, Netzwerk-Wasserfall-Audits und Zugriff auf 600.000+ UI-Screens. | Canlı sitelerden hesaplanmış CSS alma, ağ şelale denetimi ve 600 bin+ gerçek ekran tasarımı. |
| **`str-revenue-listing-master`** | **Airbnb / OpenBNB MCP** | Competitor nightly-rate extraction and occupancy benchmarking. | Automatische Preis- und Belegungsanalyse von Mitbewerbern. | Rakip gecelik fiyat ve doluluk oranı kıyaslama. |
| **`steam-library-assistant`** | **Steam Web API MCP** | Direct library queries, playtime analytics, and friends co-op matching. | Direkte Bibliotheksabfragen, Spielzeitstatistiken und Co-Op-Matching. | Doğrudan kütüphane sorgulama, oynama istatistikleri ve arkadaş eşleştirme. |
| **`observability-monitoring-ops`** | **Prometheus / Grafana MCP** | Real-time PromQL querying and dashboard panel inspections. | Echtzeit-PromQL-Abfragen und Dashboard-Inspektionen. | Gerçek zamanlı PromQL sorgulama ve canlı gösterge paneli denetimi. |

---

## 🔒 Privacy & Sanitization Guarantee
This repository has been strictly sanitized:
* **No private IP addresses:** Subnets use standard RFC 1918 templates (`10.10.10.x`, `192.168.1.x`).
* **No private domains:** Replaced with standardized `.example.com` placeholders.
* **No secrets, tokens, or credentials:** All sensitive API keys and bots have been decoupled.

## 📄 License
Released under the [MIT License](LICENSE).

| `reddit-automation` | Growth & Community Marketing | 1.6M install help-first Reddit lead discovery, pain-point monitor, and response generator. | reddit leads, reddit monitor, organic growth, find subreddits |
| `backlink-analyzer` | SEO & Domain Authority | Organic backlink profile audit, competitor link gap analysis, and toxic link detector. | backlink audit, competitor backlinks, domain authority, seo links |
| `google-maps-scraper` | Intelligence & Tourism | Google Maps business, hotel, review score, phone number, and location scraper. | google maps scrape, local hotel benchmark, maps reviews |
| `firecrawl-map` | Web & SEO | Fast full-site URL discovery, sitemap generation, and deep architecture crawler. | firecrawl map, sitemap crawl, map website urls |
| `google-maps-platform` | Navigation & API | Google Maps Places, Geocoding, Routes, and live Distance Matrix routing. | google maps route, distance matrix, directions api |
| `design-doc-mermaid` | Architecture & Documentation | 110K+ install enterprise design document & Mermaid architecture, sequence, and ER diagram generator. | mermaid diagram, architecture map, sequence diagram, system design |
| `nodejs-backend-patterns` | Backend & Architecture | Enterprise Node.js / TypeScript async streams, event-loop hygiene, memory leak prevention. | nodejs patterns, event loop, memory leak, async queue |
| `wordpress-pro` | E-Commerce & CMS | Professional WordPress & WooCommerce hook/filter architecture, theme security, and REST API. | wordpress pro, woocommerce theme, wp rest api |
| `wp-playground` | E-Commerce & CMS | Zero-risk in-browser/WASM WordPress test environment for plugin and code testing. | wp playground, test wordpress plugin, wasm wp |
| `turkish-anti-ai-skill` | Content & Localization | Anti-AI translation filter; removes robotic phrasing for authentic, natural Turkish content. | turkish anti ai, dogal turkce, ceviriden arindir |
| `typegpu` | Media & GPU Compute | WebGPU and TypeGPU TypeScript reactive shaders, particle simulations, and visual compute. | typegpu, webgpu shader, wgsl, gpu particle |
| `debian-linux-triage` | Infrastructure & Linux | Debian & Ubuntu LXC/VM systemd, journalctl, dmesg, and OOM-killer root-cause triage. | debian triage, linux troubleshooting, oom killer, service crash |
| `blender-materials` | 3D & Graphics | Blender Python automated PBR materials, procedural shaders, and neon/metal textures. | blender materials, pbr shader, procedural texture, neon glass |
| `blender-modeling` | 3D & Graphics | Programmatic 3D mesh modeling, primitives, transforms, and scene composition in Blender. | blender modeling, create 3d mesh, blender script |
| `instagram-scraper` | Marketing & Intelligence | Fast Instagram profile, reels, hashtag, and competitor scraper for social growth. | scrape instagram, competitor reels, hashtag audit |
| `design-taste-frontend` | Frontend & UX | Elite UI aesthetic, anti-AI-slop design system, and micro-interactions benchmark. | design taste, anti ai slop, elegant typography |
| `game-feel` | Game Development | Game juice, screen shake, tactile particle feedback, and player retention feel. | game feel, screen shake, game juice, feedback |
| `find-skills` | Meta | On-demand discovery and installation of agent skills via Vercel `skills.sh` ecosystem (`npx skills find`). | `npx skills find`, search skills, discover tool |
| `ai-video-generation` | Media & Creative | Multi-model video generation across 40+ models (Google Veo 3.1, Seedance 2.5, Wan 2.7, Kling v4, Runway). | generate video, text to video, veo, wan, kling |
| `ai-avatar-video` | Media & Creative | AI avatar, digital human, talking head and lipsync generation (P-Video-Avatar, OmniHuman, Fabric). | ai avatar, talking head, lipsync, digital human |

| `seo-audit` | Technical SEO | 267K+ install #1 technical SEO audit, Core Web Vitals, indexability, and ranking factor scanner. | seo audit, technical seo, site health, ranking factors |
| `seo-geo` | Generative Engine Optimization | 58K+ install AI search engine optimization for ChatGPT, Perplexity, and Gemini AI citations. | geo, ai search seo, perplexity citations, chatgpt seo |
| `local-seo` | Local Business & Maps | 5.6K+ install Google Maps, Google Business Profile (GBP), and local citation ranking engine. | local seo, google maps ranking, gbp audit, local citations |
| `seo` | SEO & Organic Growth | 43K+ install #1 SEO architecture, programmatic search intent, and Google ranking engine. | seo audit, programmatic seo, keyword research |
| `link-building` | Link Acquisition | 20K+ install Corey Haines authority backlink acquisition, digital PR, and outreach playbook. | link building, backlink outreach, unlinked mentions |
| `link-prospecting` | SEO & Intelligence | 7.7K+ install automated high-DA guest post, resource page, and competitor link finder. | link prospecting, guest post targets, authority links |
| `blender-asset-cinema` | 3D & Cinema | Photorealistic Blender 5.3 (OptiX) pipeline using Poly Haven/Sketchfab MCP assets, AgX, and live `look` QA (forbids primitive-cube modeling). | blender cinema, poly haven, sketchfab, agx, 3d animation |
| `remotion-motion-cinema` | Motion Graphics & Maps | Vox/Johnny Harris documentary & viral Shorts motion graphics in Remotion (`MapLibre 3D`, `CesiumJS 3D`, tactile parchment highlights, infinite loops). | remotion cinema, 3d map flyover, maplibre, cesiumjs, kinetic typography |
| `official-archive-media` | Documentary Media & Licensing | Verified Public Domain (DOJ/FBI/NASA/Wikimedia/Met CC0) + Pixabay 4K stock hunter with `SOURCES_LICENSE.json`, 2026 clip quotas, and mandatory Vision QA. | public domain archive, pixabay 4k, sources license, vision qa |
| `youtube-virality-gate` | YouTube Retention & QA | Pre-production 8-gate `SHIP / FIX / KILL` virality audit combining MrBeast 1/3/6-min pivots, Paddy Galloway CCN, But/Therefore flow, and local Turkish `script_retention_linter.py`. | virality gate, retention linter, mrbeast rules, ship fix kill |
| `local-foley-music-studio` | Local RTX Audio & Foley | Zero-cost ($0) RTX 4070 video-to-SFX Foley (`MMAudio`) and `-14 LUFS / -1.5 dBTP` broadcast mastering with mandatory spectrogram QA. | foley sfx, mmaudio, video to sound, -14 lufs mastering |
| `comic-animation-studio` | Stylized Comic Animation | Zero-cost ($0) RTX 4070 comic/Spider-Verse/DC Noir animation pipeline (`FLUX.1 Kontext` character lock -> SDXL -> `Wan 2.2` -> `RealESRGAN Anime 4x` -> `MMAudio` -> Gemini Flash TTS). | spider-verse animation, flux kontext, comic animation, realESRGAN 4x |

> **2026 Token Efficiency Update:** All `SKILL.md` YAML descriptions have been compressed (`-36.2%` per-turn context overhead) and large skill bodies split into on-demand `references/full_reference.md` files (`-29.8%` total token footprint) using local Ollama (`qwen2.5-coder:14b`).

---

## 📚 Resmi Dokümantasyon ve Kaynaklar (Official Documentation & Knowledge Base)

Kurumsal altyapı, ağ güvenliği, sanallaştırma mimarileri ve otonom sistem yönetimi hakkında detaylı Türkçe teknik dokümantasyon ve canlı rehberler:

* 🛡️ Kurumsal Altyapı ve Sistem Mimarisi Rehberleri: [GölgeSiber Teknik Makaleler](https://golgesiber.com)
* 📖 OPNsense 2026 Kılavuzu: [OPNsense Kitap ve Dokümantasyon](https://golgesiber.com/kitap/opnsense-2026)
* ⚡ Yapay Zeka Ajanları ile Sistem Yönetimi: [Detaylı Mimari Rehber](https://golgesiber.com/yazi/yapay-zeka-ajanlari-ile-sistem-yonetimi)
* 🌐 Tüm Makaleler ve Teknik Hub: [GölgeSiber Makale Arşivi](https://golgesiber.com/yazi)
