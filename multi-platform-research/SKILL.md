---
name: multi-platform-research
description: Research trends across YouTube, X.com, and LinkedIn with API integration and Obsidian export
license: MIT
compatibility: opencode
metadata:
  audience: researchers, content creators, trend analysts
  workflow: research, analysis, knowledge management
  platforms: youtube, x-com, linkedin
  output-format: obsidian-markdown
  requires-api-key: youtube
---

# Multi-Platform Trend Research Skill

**Version:** 1.1.0  
**Author:** Agent Zero  
**Last Updated:** 2026-03-18  
**Tags:** research, trends, social-media, automation, obsidian, x-com, youtube, linkedin

## Overview

This skill automates research across multiple social media platforms to gather trends and insights. It searches X.com, LinkedIn, and YouTube for specified topics and formats results as Obsidian markdown files for your knowledge vault.

### What This Skill Does

✅ **Search X.com** - Find trending posts via search engine (site:x.com queries)
✅ **Search LinkedIn** - Discover professional insights via search engine (site:linkedin.com queries)  
✅ **Query YouTube** - Fetch video trends and content using official YouTube API v3
✅ **Format Results** - Organize findings into structured Obsidian markdown
✅ **Save Vault** - Store results in your research project folder
✅ **Generate Report** - Create comprehensive trend reports with links and metadata

## Features

- 🔍 **Multi-platform searching** across X.com, LinkedIn, YouTube
- 📊 **Structured data** with engagement metrics and metadata
- 🏷️ **Obsidian compatible** with tags, links, and callouts
- 📅 **Timestamped** results with dates and sources
- 🔗 **Direct links** to all source posts/videos
- 📈 **Metrics tracking** (likes, views, comments, engagement)
- 🎯 **Topic-based** organization
- 🔄 **Reusable** - run anytime with different search terms

## Input Parameters

When using this skill, provide:

### Required
- **topics** (list): Topics to research (e.g., ["homeserver", "obsidian", "opensource AI"])

### Optional
- **platforms** (list): Which platforms to search. Options: ["x", "linkedin", "youtube"] (default: all)
- **max_results** (int): Max results per platform (default: 10)
- **days_back** (int): Search posts from last N days (default: 7)
- **category** (str): Category name for organizing results (default: "General")
- **youtube_api_key** (str): Your YouTube API key (required for YouTube searches)

## Output Format

Results are saved as pure Obsidian markdown files:

```
📁 ./research/
└── research_[date]_[category].md
```

### Sample Output Structure

```markdown
---
tags: [obsidian, trends, research]
date: 2026-03-18
category: obsidian
---

# Obsidian Research Report

**Date:** March 18, 2026  
**Topics:** obsidian, knowledge-management  
**Platforms:** YouTube, X.com

---

## Table of Contents

- [YouTube Videos](#youtube-videos)
- [X.com Posts](#xcom-posts)

---

## YouTube Videos

### 1. [Building a Second Brain with Obsidian](https://youtube.com/watch?v=...)
- **Channel:** The Knowledge Creator
- **Published:** 2026-03-15
- **Duration:** 1h 24m
- **Views:** 45,200 | **Likes:** 2,340 | **Comments:** 156
- **Description:** Learn how to build a personal knowledge management system using Obsidian...

---

## X.com Posts

### 1. [@ObsidianMD](https://x.com/ObsidianMD/status/...)
- **Date:** 2026-03-17
- **Engagement:** 1,234 likes | 456 retweets | 89 replies
- **Content:** Just released Obsidian v1.5 with powerful new features...
- **Link:** https://x.com/ObsidianMD/status/...
```

## Setup Instructions

### 1. YouTube API Setup (Required for YouTube searches)

```bash
# Step 1: Go to Google Developers Console
# https://console.developers.google.com/

# Step 2: Create new project
# Name: "medien-research-trends"

# Step 3: Enable YouTube Data API v3
# Search for "YouTube Data API v3" and enable it

# Step 4: Create API credentials
# Type: API Key
# Copy the key

# Step 5: Save API key
# Add to your environment or pass to skill
export YOUTUBE_API_KEY="your-api-key-here"
```

### 2. Install Dependencies

```bash
pip install requests
```

### 3. Configure (Optional)

Create `config.json` in skill directory:

```json
{
  "youtube_api_key": "your-key-here",
  "default_max_results": 10,
  "default_days_back": 7,
  "output_directory": "./research"
}
```

## Usage Examples

### Example 1: Quick Search (All Platforms)

```python
# Search for homeserver trends across all platforms
python research.py \
  --topics "homeserver" "docker" "selfhosted" \
  --platforms x linkedin youtube \
  --max_results 15 \
  --category "infrastructure"
```

### Example 2: YouTube-Only (Video Trends)

```python
# Search YouTube for Obsidian tutorials
python research.py \
  --topics "obsidian tutorial" "obsidian vault" "knowledge management" \
  --platforms youtube \
  --max_results 20 \
  --category "obsidian"
```

### Example 3: Weekly Digest

```python
# Get trends from last 7 days across all platforms
python research.py \
  --topics "AI" "machine learning" "LLM" "opensource" \
  --platforms x linkedin youtube \
  --days_back 7 \
  --category "ai-trends" \
  --max_results 20
```

## File Structure

```
fold: multi-platform-research/
├── SKILL.md                          # This file
├── README.md                         # Quick start guide
├── config.json                       # Configuration file
├── scripts/
│   ├── research.py                   # Main research script
│   ├── search_engine.py              # Search engine wrapper
│   ├── youtube_api.py                # YouTube API handler
│   └── obsidian_formatter.py         # Markdown formatter
├── templates/
│   ├── report_template.md            # Report template
│   └── topic_template.md             # Topic section template
└── data/
    ├── cached_results.json           # Cache of previous searches
    └── sources.json                  # Source references
```

## How It Works

### Step-by-Step Process

1. **Parse Input** - Read topics and parameters
2. **Search X.com** - Execute site:x.com searches via search engine
3. **Search LinkedIn** - Execute site:linkedin.com searches via search engine
4. **Query YouTube** - Make HTTP calls to YouTube Data API v3 for video metadata
5. **Process Results** - Clean, deduplicate, and enrich data
6. **Format Markdown** - Convert to Obsidian-compatible format (only sections with real data are included)
7. **Generate Report** - Create comprehensive report with metadata, TOC, and findings
8. **Save Markdown** - Store pure markdown file to project folder with timestamp

## Available Search Topics

### Infrastructure & Self-Hosting
- homeserver, homelab, docker, kubernetes, selfhosted, infrastructure

### Knowledge Management
- obsidian, pkm, personal-knowledge-management, notetaking, vault

### AI & Open Source
- opensource-ai, llm, machine-learning, ai-tools, huggingface

### Linux & DevOps
- linux, debian, ubuntu, nixos, devops, containers

### Privacy & Security
- privacy, security, encryption, vpn, opensource-security

## Output Examples

### X.com Results
```markdown
## X.com Posts

### 1. [@HomeTechHacker](https://x.com/HomeTechHacker/status/...)
- **Date:** 2026-03-17
- **Engagement:** 234 likes | 45 retweets | 12 replies
- **Content:** Your smart home is only as good as your network. Invested in quality networking equipment and it changed everything for my homeserver setup.
- **Link:** https://x.com/HomeTechHacker/status/2017243868459094429
```

### YouTube Results
```markdown
## YouTube Videos

### 1. [Complete Homeserver Setup Guide 2026](https://youtube.com/watch?v=...)
- **Channel:** HomeServerHacker
- **Published:** 2026-02-15
- **Duration:** 2h 34m
- **Views:** 245,000 | **Likes:** 12,500 | **Comments:** 3,200
- **Description:** Complete guide to building a homeserver from scratch with all the essential tools...
```

### LinkedIn Results
```markdown
## LinkedIn Posts

### 1. Jane Smith
- **Organization:** TechCorp
- **Date:** 2026-03-10
- **Engagement:** 234 reactions | 45 comments
- **Content:** Why organizations are investing in distributed infrastructure. The shift from centralized to edge computing is transforming how we approach scalability and resilience.
- **Link:** https://linkedin.com/feed/update/...
```

## Limitations & Notes

⚠️ **Search Engine Method** (X.com, LinkedIn)
- Results depend on search engine indexing
- May not capture very recent posts immediately (24-48 hour delay)
- Limited to public/indexed content
- Rate limits apply (reasonable for normal use)

✅ **YouTube API**
- Real-time data using direct HTTP calls (not the deprecated `google-api-python-client` library)
- 10,000 quota units/day (free tier)
- Fetches video metadata including views, likes, comments, duration, and descriptions
- No rate limiting issues for normal research

📝 **Output Format**
- Results are saved as pure markdown only (no JSON files)
- Only sections containing actual data are included in the report
- Obsidian YAML frontmatter is added automatically for vault integration

## Troubleshooting

### YouTube API Key Error
```
"Invalid API key" or "Unauthorized"
→ Check API key is correct and YouTube Data API v3 is enabled
→ Verify YOUTUBE_API_KEY environment variable is set
→ Ensure quota has not been exceeded (check Google Cloud Console)
```

### No Results Found
```
No videos/posts returned from searches
→ Try broader search terms or popular topics
→ Check that X.com/LinkedIn are publicly accessible in your region
→ YouTube API may have quota issues; verify in Google Cloud Console
```

### HTML Entities in Video Titles
```
Titles contain HTML entities like &#39; &#x27; &quot;
→ These render correctly in Obsidian and web browsers
→ No action needed; this is expected behavior from YouTube API
```
