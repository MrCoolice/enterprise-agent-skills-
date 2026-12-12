---
name: ai-seo
description: "AI SEO: Enhance AI citations & recommendations in ChatGPT, Perplexity, AI Overviews; understand content citation criteria &."
metadata:
  version: 2.12.7
---

# AI SEO Quick-Reference

## Reference Routing

| User Questions | Local Reference |
|----------------|-----------------|
| Why can't an agent read our site? | [Agent readiness](references/agent-readiness.md) |
| AI barely shows up in referrals? | [AI attribution](references/ai-attribution.md) |
| AI saying something wrong? | [Answer accuracy](references/answer-accuracy.md) |
| Which vendor does Claude Code pick? | [Agent defaults](references/agent-defaults.md) |
| Why cited but absent from shortlist? | [Citations vs. recommendations](references/citations-vs-recommendations.md) |
| How to structure definitions, comparisons, FAQs? | [Content patterns](references/content-patterns.md) |
| Content types for product pages, docs, etc.? | [Content types](references/content-types.md) |
| Page formats cited by engines? | [Format volatility](references/format-volatility.md) |
| LinkedIn posts, articles, company-page content? | [LinkedIn citations](references/linkedin-ai-citations.md) |
| Multilingual and commerce? | [Multilingual and commerce](references/multilingual-and-commerce.md) |
| OKF bundle requirements? | [Open Knowledge Format](references/okf.md) |
| Prompts to track, topics losing? | [Prompt portfolio](references/prompt-portfolio.md) |
| Platform ranking factors? | [Platform ranking factors](references/platform-ranking-factors.md) |
| AI describing positioning incorrectly? | [Positioning and consensus](references/positioning-and-consensus.md) |
| Video title, captions, chapters, description? | [YouTube citations](references/youtube-ai-citations.md) |

## Before Starting

**Check for product marketing context first:**
- `.agents/product-marketing.md` or `.claude/product-marketing.md` or `product-marketing-context.md`

Gather this context:

1. **Current AI Visibility**
   - Brand appears in AI-generated answers?
   - Checked ChatGPT, Perplexity, Google AI Overviews for key queries?
   - Most important queries?

2. **Content & Domain**
   - Type of content produced?
   - Domain authority / traditional SEO strength?
   - Existing structured data (schema markup)?

3. **Goals**
   - Get cited as a source?
   - Appear in Google AI Overviews?
   - Compete with specific brands?
   - Optimize existing content or create new AI-optimized content?

4. **Competitive Landscape**
   - Top competitors in AI search results?
   - Are they cited where you're not?
   - Wikipedia coverage or presence on review sites?

## How AI Search Works

### The AI Search Landscape

| Platform | How It Works | Source Selection | Check you're in |
|----------|-------------|----------------|-----------------|
| **Google AI Overviews** | Summarizes top-ranking pages | Strong correlation with traditional rankings | Google's index (Search Console) |
| **ChatGPT (with search)** | Searches web, cites sources | Draws from wider range, not just top-ranked | A Bing-based index (Bing Webmaster Tools) |
| **Perplexity** | Always cites sources with links | Favors authoritative, recent, well-structured content | Its own index plus Google's |
| **Gemini** | Google's AI assistant | Pulls from Google index + Knowledge Graph | Google's index (Search Console) |
| **Copilot** | Bing-powered AI search | Bing index + authoritative sources | Bing's index (Bing Webmaster Tools) |
| **Claude** | Brave Search (when enabled) | Training data + Brave search results | Brave's index (search.brave.com; request a crawl at search.brave.com/submit-url) |

**Check the index first.** An engine can't cite a page its search index doesn't hold.

### Key Difference from Traditional SEO

Traditional SEO gets you ranked. AI SEO gets you **cited**.

**Critical stats:**
- AI Overviews appeared on ~48% of queries (BrightEdge, Feb 2026)
- Adding statistics and citations raised visibility by 30–40% (Aggarwal et al., 2023)

### Google's Official Stance vs. Multi-Platform Reality

**Google's position** ([AI features optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)):
- No special markup or files required for AI Overviews or AI Mode
- Don't chunk content for AI — write for people, organize with normal headings and paragraphs
- Don't write separate content for AI — risks "scaled content abuse" spam policy
- Helpful, reliable, people-first content wins — same E-E-A-T standards as regular Search
- Measure in Search Console's Generative AI performance report

**Other AI engines (ChatGPT, Claude, Perplexity, Copilot) behave differently:**
- Reward extractable structure — passages, FAQs, comparison tables, definition blocks
- Parse `llms.txt`, structured pricing pages, and machine-readable files when present
- Cite beyond top-ranked pages, including Reddit, Wikipedia, and review sites

**What this means for the work:**
- Structural patterns help non-Google AI engines. They also don't hurt Google.
- For Google AI Overviews / AI Mode: optimize for people and core Search.
- For ChatGPT/Claude/Perplexity: layer on extractable structure + llms.txt + machine-readable files.

### Query Fan-Out (Google AI Search)

Google's AI features generate **concurrent, related queries** under the hood.

**Note:** For deep examples and extended tables, read `references/full_reference.md`.
