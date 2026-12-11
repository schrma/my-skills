# Multi-Platform Research Skill 🔍

**Version:** 1.0.0  
**Status:** ✅ Ready to use  
**Purpose:** Research trends across X.com, LinkedIn, and YouTube

## Quick Start

### 1. Basic Usage

```bash
# Search for homeserver trends across all platforms
python scripts/research.py --topics homeserver docker selfhosted
```

### 2. With Options

```bash
# Search YouTube only with custom results limit
python scripts/research.py \
  --topics "obsidian tutorial" \
  --platforms youtube \
  --max-results 20 \
  --category "obsidian"
```

### 3. YouTube API Setup

For YouTube searches (highly recommended - it's FREE!):

```bash
# 1. Get your YouTube API key from:
# https://console.developers.google.com/

# 2. Set environment variable
export YOUTUBE_API_KEY="your-api-key-here"

# 3. Or update config.json:
echo '{"youtube_api_key": "your-key-here"}' > config.json
```

## Features

✅ **Search X.com** - Find trending posts via search engine  
✅ **Search LinkedIn** - Discover professional insights  
✅ **Search YouTube** - Get video trends with real API data  
✅ **Obsidian Export** - Save results as structured markdown  
✅ **Zero Cost** - Completely free (X.com/LinkedIn via search, YouTube API free tier)  
✅ **Reusable** - Run anytime with different topics  

## Examples

### Example 1: Infrastructure Trends

```bash
python scripts/research.py \
  --topics homeserver docker kubernetes selfhosted \
  --platforms x linkedin youtube \
  --category infrastructure \
  --max-results 15
```

Output:
- `research_2026-03-17_infrastructure.md` - Formatted report
- `research_2026-03-17_infrastructure_raw_data.json` - Raw data

### Example 2: Knowledge Management Trends

```bash
python scripts/research.py \
  --topics obsidian pkm notetaking vault \
  --platforms youtube \
  --category obsidian
```

### Example 3: AI & Open Source

```bash
python scripts/research.py \
  --topics "opensource AI" "machine learning" LLM huggingface \
  --platforms x linkedin youtube \
  --max-results 20 \
  --category ai-trends
```

## Output

Reports are saved in: `/a0/usr/projects/medien_research/research_reports/`

### Files Generated

```
research_2026-03-17_infrastructure.md          # Formatted Obsidian markdown
research_2026-03-17_infrastructure_raw_data.json # Raw search results
```

### Markdown Structure

```markdown
# Trend Research Report

**Date:** 2026-03-17 22:13:06
**Category:** infrastructure
**Topics:** homeserver, docker, kubernetes
**Platforms:** x, linkedin, youtube

#homeserver #docker #kubernetes #trends #research

## Executive Summary
...

## 🐦 X.com Trends
...

## 💼 LinkedIn Insights
...

## 🎥 YouTube Content
...

## 📊 Key Findings
...
```

## Platform Details

### X.com Research
- **Method:** Search engine queries (`site:x.com`)
- **Cost:** FREE
- **Speed:** Fast
- **Data:** Public posts, engagement metrics
- **Latency:** 24-48 hours (search indexing)

### LinkedIn Research
- **Method:** Search engine queries (`site:linkedin.com`)
- **Cost:** FREE
- **Speed:** Fast
- **Data:** Public posts, company updates
- **Latency:** Variable

### YouTube Research
- **Method:** YouTube Data API v3
- **Cost:** FREE (10,000 quota units/day)
- **Speed:** Real-time
- **Data:** Videos, metadata, engagement
- **Limitations:** Requires API key

## Configuration

Edit `config.json` to customize:

```json
{
  "youtube_api_key": "your-api-key",
  "default_max_results": 10,
  "output_directory": "/a0/usr/projects/medien_research/research_reports",
  "platforms": {
    "x_com": { "enabled": true },
    "linkedin": { "enabled": true },
    "youtube": { "enabled": true }
  }
}
```

## Troubleshooting

### No results found
- Try different keywords
- Expand date range
- Check query syntax

### YouTube API not working
- Verify API key is correct
- Check YouTube API v3 is enabled in Google Console
- Ensure quota not exceeded (10k units/day)

### Search engine returning sparse results
- Normal - depends on search indexing
- Wait 24-48 hours for new content to be indexed
- Try broader search terms

## Advanced Usage

### Run with Custom Config

```bash
python scripts/research.py \
  --topics homeserver \
  --config /path/to/custom_config.json
```

### Combine with Agent Zero Scheduler

Schedule automatic daily research:

```bash
# Use Agent Zero scheduler:create_scheduled_task
name: "Daily Trend Research"
schedule: "0 9 * * *"  # 9 AM daily
prompt: "Run multi-platform research for homeserver, obsidian, ai-trends"
```

## Integration with Obsidian

1. Save reports to your Obsidian vault folder
2. Use Obsidian's tagging system (auto-created tags)
3. Create backlinks between related notes
4. Build knowledge network from findings

## Cost Breakdown

| Platform | Monthly Cost | Setup Time |
|----------|-------------|------------|
| X.com | FREE | Instant |
| LinkedIn | FREE | Instant |
| YouTube | FREE* | 10 min |
| **Total** | **FREE** | **~15 min** |

*YouTube: 10,000 quota units/day free tier (more than enough for research)

## Next Steps

- [ ] Set up YouTube API key
- [ ] Test with sample searches
- [ ] Review generated reports in Obsidian
- [ ] Create scheduled tasks for weekly research
- [ ] Build knowledge vault with findings

## Support

For issues or questions:
1. Check SKILL.md for detailed documentation
2. Review generated markdown output
3. Consult raw JSON data for details
4. Adjust search queries as needed

---

**Happy researching!** 🚀
