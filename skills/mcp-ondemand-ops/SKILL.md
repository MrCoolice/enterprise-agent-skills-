---
name: mcp-ondemand-ops
description: Token tasarrufu icin kapatilan istege bagli (On-Demand) MCP sunucularini (elevenlabs, reddit, prompts-chat, google-stitch, semrush_mcp) gerektiginde acma ve is bitince geri kapatma rehberi.
---

# On-Demand MCP Sunucu Yönetimi

Her sohbette sabit token yükünü düşürmek için sürekli kullanılmayan MCP sunucuları kapalı tutulur ve yalnızca ilgili görev geldiğinde açılır.

## 1. İsteğe Bağlı (Varsayılan KAPALI) Sunucular
| Sunucu | Tür | Ne Zaman Açılır? |
| :--- | :--- | :--- |
| `elevenlabs` | `mcp_config.json` | ElevenLabs API / ses / ajan yönetimi gerektiğinde (200+ araç içerdiği için iş bitince mutlaka kapat). |
| `reddit` | `mcp_config.json` | `reddit-automation` ile canlı Reddit taraması yapılacağında. |
| `prompts-chat` | `mcp_config.json` | Harici prompts.chat kütüphanesinde arama yapılacağında. |
| `google-stitch` | `mcp_config.json` | UI / ekran tasarımı (`frontend-design`) üretileceğinde. |
| `semrush_mcp` | Antigravity Plugin | Haftalık SEO / backlink / keyword denetimi yapılacağında (Plugins Manager üzerinden aç/kapat). |

## 2. Sunucuyu Geçici Olarak Açma (Ajan Adımları)
1. Yedek yapılandırmayı oku:
   `c:\Users\MrCoolice\Nextcloud\.Collectives\🛡️ GölgeSiber Veri Merkezi\.agents\_archive_skills\2026-12-12\mcp_ondemand_backup.json`
2. Yalnızca gereken sunucu bloğunu `C:\Users\MrCoolice\.gemini\config\mcp_config.json` içindeki `mcpServers` altına `edit_file` ile ekle.
3. Kullanıcıya MCP sunucusunu yenilemesi (veya yeni sohbet açması) gerektiğini bildir.
4. `semrush_mcp` gerekiyorsa kullanıcıya **Plugins Manager** üzerinden `Semrush` eklentisini açmasını söyle.

## 3. İş Bitince Kapatma
Görev tamamlandığında eklenen bloğu `C:\Users\MrCoolice\.gemini\config\mcp_config.json` dosyasından tekrar çıkar ki sonraki sohbetlerde token yükü oluşturmasın.
