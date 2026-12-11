#!/usr/bin/env python3
"""
Multi-Platform Trend Research Tool
Searches X.com, LinkedIn, and YouTube for trending topics
Formats results as Obsidian markdown files
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.search_engine import SearchEngine
from scripts.youtube_api import YouTubeAPI
from scripts.obsidian_formatter import ObsidianFormatter

class MultiPlatformResearch:
    def __init__(self, config_path=None):
        """Initialize research tool with optional config file"""
        self.config = self.load_config(config_path)
        self.search_engine = SearchEngine()
        self.youtube = YouTubeAPI(self.config.get('youtube_api_key'))
        self.formatter = ObsidianFormatter()
        self.results = {}
        
    def load_config(self, config_path):
        """Load configuration from file or use defaults"""
        defaults = {
            'max_results': 10,
            'days_back': 7,
            'output_directory': './research',
            'youtube_api_key': os.environ.get('YOUTUBE_API_KEY', '')
        }
        
        if config_path and os.path.exists(config_path):
            with open(config_path, 'r') as f:
                user_config = json.load(f)
                defaults.update(user_config)
        
        return defaults
    
    def research(self, topics, platforms=None, max_results=None, days_back=None, category=None):
        """Execute multi-platform research"""
        if platforms is None:
            platforms = ['x', 'linkedin', 'youtube']
        
        max_results = max_results or self.config['max_results']
        days_back = days_back or self.config['days_back']
        category = category or 'General'
        
        print(f"🔍 Starting research for topics: {topics}")
        print(f"📱 Platforms: {platforms}")
        print(f"📊 Max results per platform: {max_results}")
        print()
        
        self.results = {
            'metadata': {
                'date': datetime.now().isoformat(),
                'topics': topics,
                'platforms': platforms,
                'category': category,
                'max_results': max_results
            },
            'x_com': [],
            'linkedin': [],
            'youtube': []
        }
        
        # Search X.com
        if 'x' in platforms:
            print("🐦 Searching X.com...")
            self.results['x_com'] = self.search_x_com(topics, max_results)
            print(f"   ✅ Found {len(self.results['x_com'])} posts\n")
        
        # Search LinkedIn
        if 'linkedin' in platforms:
            print("💼 Searching LinkedIn...")
            self.results['linkedin'] = self.search_linkedin(topics, max_results)
            print(f"   ✅ Found {len(self.results['linkedin'])} posts\n")
        
        # Search YouTube
        if 'youtube' in platforms:
            print("🎥 Searching YouTube...")
            self.results['youtube'] = self.search_youtube(topics, max_results)
            print(f"   ✅ Found {len(self.results['youtube'])} videos\n")
        
        return self.results
    
    def search_x_com(self, topics, max_results):
        """Search X.com for topics"""
        results = []
        for topic in topics:
            query = f"site:x.com {topic} latest 2026"
            posts = self.search_engine.search(query, max_results=max_results)
            results.extend(posts)
        return results[:max_results]
    
    def search_linkedin(self, topics, max_results):
        """Search LinkedIn for topics"""
        results = []
        for topic in topics:
            query = f"site:linkedin.com {topic} 2026"
            posts = self.search_engine.search(query, max_results=max_results)
            results.extend(posts)
        return results[:max_results]
    
    def search_youtube(self, topics, max_results):
        """Search YouTube for topics"""
        results = []
        for topic in topics:
            videos = self.youtube.search(topic, max_results=max_results)
            results.extend(videos)
        return results[:max_results]
    
    def save_results(self, category='General'):
        """Save results to Obsidian markdown"""
        if not self.results:
            print("❌ No results to save. Run research() first.")
            return None
        
        # Create output directory
        output_dir = Path(self.config['output_directory'])
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Generate markdown
        markdown_content = self.formatter.format_report(self.results, category)
        
        # Generate filename
        timestamp = datetime.now().strftime('%Y-%m-%d')
        filename = f"research_{timestamp}_{category.lower().replace(' ', '_')}.md"
        filepath = output_dir / filename
        
        # Save markdown file
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        
        print(f"✅ Report saved: {filepath}")

        return filepath
    
    def print_summary(self):
        """Print research summary"""
        if not self.results:
            return
        
        print("\n" + "="*60)
        print("RESEARCH SUMMARY")
        print("="*60)
        print(f"Topics: {', '.join(self.results['metadata']['topics'])}")
        print(f"Date: {self.results['metadata']['date']}")
        print()
        print(f"X.com posts: {len(self.results['x_com'])}")
        print(f"LinkedIn posts: {len(self.results['linkedin'])}")
        print(f"YouTube videos: {len(self.results['youtube'])}")
        print(f"Total findings: {len(self.results['x_com']) + len(self.results['linkedin']) + len(self.results['youtube'])}")
        print("="*60 + "\n")

def main():
    """Command line interface"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Multi-Platform Trend Research Tool')
    parser.add_argument('--topics', nargs='+', required=True, help='Topics to research')
    parser.add_argument('--platforms', nargs='+', default=['x', 'linkedin', 'youtube'],
                       help='Platforms to search (x, linkedin, youtube)')
    parser.add_argument('--max-results', type=int, default=10, help='Max results per platform')
    parser.add_argument('--category', default='General', help='Category name for organizing')
    parser.add_argument('--config', help='Path to config.json')
    
    args = parser.parse_args()
    
    # Initialize research tool
    research = MultiPlatformResearch(args.config)
    
    # Execute research
    research.research(
        topics=args.topics,
        platforms=args.platforms,
        max_results=args.max_results,
        category=args.category
    )
    
    # Print summary
    research.print_summary()
    
    # Save results
    research.save_results(args.category)
    
    print("✅ Research complete!")

if __name__ == '__main__':
    main()
