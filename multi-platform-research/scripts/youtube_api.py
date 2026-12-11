#!/usr/bin/env python3
"""
YouTube API Integration Module
Handles searches and data retrieval from YouTube Data API v3
"""

import os
import requests
from typing import List, Dict, Optional
from datetime import datetime, timedelta
import re


class YouTubeAPI:
    """Handle YouTube Data API v3 operations"""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get('YOUTUBE_API_KEY')
        self.base_url = 'https://www.googleapis.com/youtube/v3'

        if not self.api_key:
            print("⚠️  Warning: No YouTube API key found. Set YOUTUBE_API_KEY environment variable.")

    def search(self, query: str, max_results: int = 10, order: str = 'relevance') -> List[Dict]:
        """
        Search YouTube for videos using the Data API v3.

        Args:
            query: Search query string
            max_results: Maximum number of results to return
            order: Result ordering ('relevance', 'date', 'viewCount')

        Returns:
            List of video result dicts
        """
        print(f"   Searching YouTube for: '{query}'")

        if not self.api_key:
            print("   ❌ YouTube API key not configured")
            return []

        try:
            # Step 1: Search for videos
            search_response = requests.get(
                f'{self.base_url}/search',
                params={
                    'part': 'snippet',
                    'q': query,
                    'type': 'video',
                    'maxResults': max_results,
                    'order': order,
                    'key': self.api_key,
                }
            )
            search_response.raise_for_status()
            search_data = search_response.json()

            items = search_data.get('items', [])
            if not items:
                return []

            # Step 2: Get statistics and content details for each video
            video_ids = [item['id']['videoId'] for item in items]
            stats_response = requests.get(
                f'{self.base_url}/videos',
                params={
                    'part': 'statistics,contentDetails',
                    'id': ','.join(video_ids),
                    'key': self.api_key,
                }
            )
            stats_response.raise_for_status()
            stats_data = stats_response.json()

            # Build a lookup dict for stats
            stats_by_id = {v['id']: v for v in stats_data.get('items', [])}

            # Step 3: Combine search results with statistics
            results = []
            for item in items:
                video_id = item['id']['videoId']
                snippet = item.get('snippet', {})
                stats = stats_by_id.get(video_id, {})
                statistics = stats.get('statistics', {})
                content_details = stats.get('contentDetails', {})

                # Parse duration from ISO 8601 (e.g. PT15M23S)
                duration_raw = content_details.get('duration', '')
                duration = self._format_duration(duration_raw)

                # Parse upload date
                upload_date_raw = snippet.get('publishedAt', '')
                upload_date = self._format_date(upload_date_raw)

                results.append({
                    'platform': 'youtube',
                    'video_id': video_id,
                    'title': snippet.get('title', ''),
                    'channel': snippet.get('channelTitle', ''),
                    'description': snippet.get('description', ''),
                    'upload_date': upload_date,
                    'url': f'https://youtube.com/watch?v={video_id}',
                    'views': int(statistics.get('viewCount', 0)),
                    'likes': int(statistics.get('likeCount', 0)),
                    'comments': int(statistics.get('commentCount', 0)),
                    'duration': duration,
                })

            return results

        except requests.exceptions.HTTPError as e:
            print(f"   ❌ YouTube API HTTP error: {e}")
            return []
        except Exception as e:
            print(f"   ❌ Error searching YouTube: {e}")
            return []

    def _format_duration(self, iso_duration: str) -> str:
        """Convert ISO 8601 duration to human-readable format."""
        if not iso_duration:
            return ''
        try:
            match = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', iso_duration)
            if not match:
                return iso_duration
            hours = int(match.group(1) or 0)
            minutes = int(match.group(2) or 0)
            seconds = int(match.group(3) or 0)
            if hours > 0:
                return f'{hours}h {minutes}m {seconds}s'
            return f'{minutes}m {seconds}s'
        except Exception:
            return iso_duration

    def _format_date(self, iso_date: str) -> str:
        """Convert ISO 8601 date to human-readable format."""
        if not iso_date:
            return ''
        try:
            dt = datetime.fromisoformat(iso_date.replace('Z', '+00:00'))
            return dt.strftime('%B %d, %Y')
        except Exception:
            return iso_date

    def get_trending(self, region_code: str = 'US', category_id: Optional[str] = None, max_results: int = 20) -> List[Dict]:
        """Get trending videos."""
        print(f"   Fetching trending videos ({region_code})")

        if not self.api_key:
            return []

        try:
            params = {
                'part': 'snippet,statistics,contentDetails',
                'chart': 'mostPopular',
                'regionCode': region_code,
                'maxResults': max_results,
                'key': self.api_key,
            }
            if category_id:
                params['videoCategoryId'] = category_id

            response = requests.get(f'{self.base_url}/videos', params=params)
            response.raise_for_status()
            data = response.json()

            results = []
            for item in data.get('items', []):
                video_id = item['id']
                snippet = item.get('snippet', {})
                statistics = item.get('statistics', {})
                content_details = item.get('contentDetails', {})

                results.append({
                    'platform': 'youtube',
                    'video_id': video_id,
                    'title': snippet.get('title', ''),
                    'channel': snippet.get('channelTitle', ''),
                    'description': snippet.get('description', ''),
                    'upload_date': self._format_date(snippet.get('publishedAt', '')),
                    'url': f'https://youtube.com/watch?v={video_id}',
                    'views': int(statistics.get('viewCount', 0)),
                    'likes': int(statistics.get('likeCount', 0)),
                    'comments': int(statistics.get('commentCount', 0)),
                    'duration': self._format_duration(content_details.get('duration', '')),
                })

            return results

        except Exception as e:
            print(f"   ❌ Error fetching trending: {e}")
            return []
