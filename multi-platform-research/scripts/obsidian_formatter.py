#!/usr/bin/env python3
"""
Obsidian Markdown Formatter
Formats research results into pure Obsidian-compatible markdown.
Only sections with actual data are included.
"""

from datetime import datetime
from typing import Dict, List


class ObsidianFormatter:
    """Format research results as pure Obsidian markdown"""

    def __init__(self):
        self.timestamp = datetime.now()

    def _has_real_data(self, items: List[Dict], status_field: str = 'status', bad_statuses=None) -> bool:
        """Return True if the list contains at least one item with real (non-placeholder) data."""
        if bad_statuses is None:
            bad_statuses = {'pending', 'pending_api_execution'}
        if not items:
            return False
        return any(item.get(status_field) not in bad_statuses for item in items)

    def _is_real_youtube(self, videos: List[Dict]) -> bool:
        """Check if YouTube results contain real video data (title is non-empty)."""
        return any(v.get('title') for v in videos)

    def _is_real_social(self, posts: List[Dict]) -> bool:
        """Check if X.com/LinkedIn results contain real post data."""
        return any(p.get('content') or p.get('author') not in (None, 'Unknown', '') for p in posts)

    def format_report(self, results: Dict, category: str = 'General') -> str:
        """
        Format complete research report as pure markdown.
        Only includes sections that contain actual data.
        """
        metadata = results.get('metadata', {})
        topics = metadata.get('topics', [])
        date_str = self.timestamp.strftime('%Y-%m-%d')
        date_human = self.timestamp.strftime('%B %d, %Y')

        youtube_videos = results.get('youtube', [])
        x_posts = results.get('x_com', [])
        linkedin_posts = results.get('linkedin', [])

        has_youtube = self._is_real_youtube(youtube_videos)
        has_x = self._is_real_social(x_posts)
        has_linkedin = self._is_real_social(linkedin_posts)

        # Build Obsidian frontmatter tags
        tag_list = [t.lower().replace(' ', '-') for t in topics]
        tag_list += ['research', 'trends']
        tags_yaml = ', '.join(tag_list)

        lines = []

        # --- Frontmatter ---
        lines += [
            '---',
            f'tags: [{tags_yaml}]',
            f'date: {date_str}',
            f'category: {category}',
            '---',
            '',
        ]

        # --- Title & Meta ---
        lines += [
            f'# Obsidian Research Report',
            '',
            f'**Date:** {date_human}',
            f'**Topics:** {", ".join(topics)}',
        ]

        platforms_with_data = []
        if has_youtube:
            platforms_with_data.append('YouTube')
        if has_x:
            platforms_with_data.append('X.com')
        if has_linkedin:
            platforms_with_data.append('LinkedIn')

        if platforms_with_data:
            lines.append(f'**Platforms:** {", ".join(platforms_with_data)}')

        lines += ['', '---', '']

        # --- Table of Contents ---
        lines.append('## Table of Contents')
        lines.append('')
        if has_youtube:
            lines.append('- [YouTube Videos](#youtube-videos)')
        if has_x:
            lines.append('- [X.com Posts](#xcom-posts)')
        if has_linkedin:
            lines.append('- [LinkedIn Posts](#linkedin-posts)')
        lines += ['', '---', '']

        # --- YouTube Section ---
        if has_youtube:
            lines += self._format_youtube_section(youtube_videos)

        # --- X.com Section ---
        if has_x:
            lines += self._format_x_section(x_posts)

        # --- LinkedIn Section ---
        if has_linkedin:
            lines += self._format_linkedin_section(linkedin_posts)

        return '\n'.join(lines)

    def _format_youtube_section(self, videos: List[Dict]) -> List[str]:
        lines = ['## YouTube Videos', '']

        real_videos = [v for v in videos if v.get('title')]
        for i, video in enumerate(real_videos, 1):
            title = video.get('title', '')
            url = video.get('url', '')
            channel = video.get('channel', '')
            upload_date = video.get('upload_date', '')
            views = video.get('views', 0)
            likes = video.get('likes', 0)
            comments = video.get('comments', 0)
            duration = video.get('duration', '')
            description = video.get('description', '')

            lines.append(f'### {i}. [{title}]({url})')
            if channel:
                lines.append(f'- **Channel:** {channel}')
            if upload_date:
                lines.append(f'- **Published:** {upload_date}')
            if duration:
                lines.append(f'- **Duration:** {duration}')
            lines.append(f'- **Views:** {views:,} | **Likes:** {likes:,} | **Comments:** {comments:,}')
            if description:
                snippet = description[:250].strip()
                if len(description) > 250:
                    snippet += '...'
                lines.append(f'- **Description:** {snippet}')
            lines.append('')

        lines += ['---', '']
        return lines

    def _format_x_section(self, posts: List[Dict]) -> List[str]:
        lines = ['## X.com Posts', '']

        real_posts = [p for p in posts if p.get('content') or (p.get('author') not in (None, 'Unknown', ''))]
        for i, post in enumerate(real_posts, 1):
            author = post.get('author', '')
            date = post.get('date', '')
            content = post.get('content', '')
            url = post.get('url', '#')
            engagement = post.get('engagement', {})

            heading = f'### {i}.'
            if author:
                heading += f' [@{author.lstrip("@")}]({url})'
            lines.append(heading)
            if date:
                lines.append(f'- **Date:** {date}')
            if engagement:
                likes = engagement.get('likes', 0)
                retweets = engagement.get('retweets', 0)
                replies = engagement.get('replies', 0)
                lines.append(f'- **Engagement:** {likes:,} likes | {retweets:,} retweets | {replies:,} replies')
            if content:
                lines.append(f'- **Content:** {content}')
            lines.append(f'- **Link:** {url}')
            lines.append('')

        lines += ['---', '']
        return lines

    def _format_linkedin_section(self, posts: List[Dict]) -> List[str]:
        lines = ['## LinkedIn Posts', '']

        real_posts = [p for p in posts if p.get('content') or (p.get('author') not in (None, 'Unknown', ''))]
        for i, post in enumerate(real_posts, 1):
            author = post.get('author', '')
            org = post.get('organization', '')
            date = post.get('date', '')
            content = post.get('content', '')
            url = post.get('url', '#')
            engagement = post.get('engagement', {})

            heading = f'### {i}.'
            if author:
                heading += f' {author}'
            lines.append(heading)
            if org:
                lines.append(f'- **Organization:** {org}')
            if date:
                lines.append(f'- **Date:** {date}')
            if engagement:
                reactions = engagement.get('reactions', 0)
                comments = engagement.get('comments', 0)
                lines.append(f'- **Engagement:** {reactions:,} reactions | {comments:,} comments')
            if content:
                lines.append(f'- **Content:** {content}')
            lines.append(f'- **Link:** {url}')
            lines.append('')

        lines += ['---', '']
        return lines
