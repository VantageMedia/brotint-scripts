"""
Advanced workflows and automation scripts for Post-Bridge API
These are example workflows that demonstrate powerful automation patterns.
"""

import os
import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from dotenv import load_dotenv
from postbridge_client import PostBridgeAPI

load_dotenv()


class PostBridgeWorkflows:
    """
    Advanced workflow automation for Post-Bridge API
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize workflows with API client"""
        self.api = PostBridgeAPI(api_key or os.getenv("POSTBRIDGE_API_KEY"))
    
    def schedule_daily_posts(self, 
                           account_id: str,
                           posts: List[str],
                           start_date: datetime,
                           time_of_day: str = "09:00") -> List[Dict]:
        """
        Schedule multiple posts, one per day
        
        Args:
            account_id: Account to post to
            posts: List of post content
            start_date: First post date
            time_of_day: Time to post (HH:MM format)
            
        Returns:
            List of created posts
        """
        scheduled = []
        
        for i, content in enumerate(posts):
            # Combine date and time
            post_date = start_date + timedelta(days=i)
            hour, minute = map(int, time_of_day.split(":"))
            post_datetime = post_date.replace(hour=hour, minute=minute, second=0, microsecond=0)
            
            try:
                post = self.api.create_post(
                    account_id=account_id,
                    content=content,
                    scheduled_at=post_datetime.isoformat()
                )
                scheduled.append(post)
                print(f"✓ Scheduled post {i+1}/{len(posts)} for {post_datetime.strftime('%Y-%m-%d %H:%M')}")
            except Exception as e:
                print(f"✗ Failed to schedule post {i+1}: {e}")
        
        return scheduled
    
    def bulk_update_content(self,
                           posts_to_update: List[Dict[str, str]],
                           find_replace: Dict[str, str]) -> List[Dict]:
        """
        Bulk update posts with find-and-replace
        
        Args:
            posts_to_update: List of dicts with 'post_id' and current content
            find_replace: Dict mapping old text to new text
            
        Returns:
            List of updated posts
        """
        updated = []
        
        for post_info in posts_to_update:
            post_id = post_info["post_id"]
            current_content = post_info.get("content", "")
            
            # Apply find-replace
            new_content = current_content
            for old, new in find_replace.items():
                new_content = new_content.replace(old, new)
            
            if new_content != current_content:
                try:
                    updated_post = self.api.update_post(
                        post_id=post_id,
                        content=new_content
                    )
                    updated.append(updated_post)
                    print(f"✓ Updated post {post_id}")
                except Exception as e:
                    print(f"✗ Failed to update post {post_id}: {e}")
        
        return updated
    
    def cross_platform_post(self,
                          content: str,
                          account_ids: List[str],
                          scheduled_at: Optional[str] = None,
                          media_urls: Optional[List[str]] = None) -> Dict[str, Dict]:
        """
        Post the same content to multiple accounts/platforms
        
        Args:
            content: Post content
            account_ids: List of account IDs to post to
            scheduled_at: Optional scheduled time
            media_urls: Optional media URLs
            
        Returns:
            Dict mapping account_id to post result
        """
        results = {}
        
        for account_id in account_ids:
            try:
                post = self.api.create_post(
                    account_id=account_id,
                    content=content,
                    scheduled_at=scheduled_at,
                    media_urls=media_urls
                )
                results[account_id] = {"success": True, "post": post}
                print(f"✓ Posted to account {account_id}")
            except Exception as e:
                results[account_id] = {"success": False, "error": str(e)}
                print(f"✗ Failed to post to account {account_id}: {e}")
        
        return results
    
    def archive_old_posts(self,
                        account_id: str,
                        days_old: int = 90,
                        status: str = "published") -> List[str]:
        """
        Delete or archive posts older than specified days
        
        Args:
            account_id: Account to clean up
            days_old: Delete posts older than this many days
            status: Only delete posts with this status
            
        Returns:
            List of deleted post IDs
        """
        cutoff_date = datetime.now() - timedelta(days=days_old)
        deleted = []
        
        # Get all posts
        posts = self.api.get_posts(account_id=account_id, status=status)
        
        if not isinstance(posts, dict) or "data" not in posts:
            print("Could not retrieve posts")
            return deleted
        
        for post in posts["data"]:
            # Check post date
            post_date_str = post.get("created_at") or post.get("published_at") or post.get("date")
            if not post_date_str:
                continue
            
            try:
                post_date = datetime.fromisoformat(post_date_str.replace("Z", "+00:00"))
                if post_date < cutoff_date:
                    post_id = post.get("id") or post.get("_id")
                    if post_id:
                        try:
                            self.api.delete_post(post_id)
                            deleted.append(post_id)
                            print(f"✓ Deleted old post {post_id}")
                        except Exception as e:
                            print(f"✗ Failed to delete post {post_id}: {e}")
            except Exception as e:
                print(f"⚠ Could not parse date for post: {e}")
        
        return deleted
    
    def sync_posts_from_template(self,
                                template_file: str,
                                account_id: str,
                                start_date: datetime) -> List[Dict]:
        """
        Create posts from a template file
        
        Template file format (JSON):
        [
            {
                "content": "Post text",
                "day_offset": 0,
                "time": "09:00",
                "media_urls": ["url1", "url2"]
            },
            ...
        ]
        
        Args:
            template_file: Path to JSON template file
            account_id: Account to post to
            start_date: Base date for scheduling
            
        Returns:
            List of created posts
        """
        with open(template_file, 'r') as f:
            template = json.load(f)
        
        scheduled = []
        
        for item in template:
            day_offset = item.get("day_offset", 0)
            time_str = item.get("time", "09:00")
            post_date = start_date + timedelta(days=day_offset)
            
            hour, minute = map(int, time_str.split(":"))
            post_datetime = post_date.replace(hour=hour, minute=minute, second=0, microsecond=0)
            
            try:
                post = self.api.create_post(
                    account_id=account_id,
                    content=item["content"],
                    scheduled_at=post_datetime.isoformat(),
                    media_urls=item.get("media_urls")
                )
                scheduled.append(post)
                print(f"✓ Scheduled post from template for {post_datetime.strftime('%Y-%m-%d %H:%M')}")
            except Exception as e:
                print(f"✗ Failed to schedule template post: {e}")
        
        return scheduled
    
    def get_posting_schedule(self,
                           account_id: str,
                           days_ahead: int = 30) -> Dict[str, List]:
        """
        Get posting schedule overview
        
        Args:
            account_id: Account to analyze
            days_ahead: How many days to look ahead
            
        Returns:
            Dict with daily posting schedule
        """
        end_date = datetime.now() + timedelta(days=days_ahead)
        
        posts = self.api.get_posts(account_id=account_id, status="scheduled")
        
        if not isinstance(posts, dict) or "data" not in posts:
            return {}
        
        schedule = {}
        
        for post in posts["data"]:
            scheduled_at = post.get("scheduled_at") or post.get("scheduled_for")
            if not scheduled_at:
                continue
            
            try:
                post_datetime = datetime.fromisoformat(scheduled_at.replace("Z", "+00:00"))
                date_key = post_datetime.strftime("%Y-%m-%d")
                
                if date_key not in schedule:
                    schedule[date_key] = []
                
                schedule[date_key].append({
                    "time": post_datetime.strftime("%H:%M"),
                    "content": post.get("content", "")[:50] + "...",
                    "post_id": post.get("id") or post.get("_id")
                })
            except Exception as e:
                continue
        
        # Sort each day's posts by time
        for date_key in schedule:
            schedule[date_key].sort(key=lambda x: x["time"])
        
        return schedule


# Example usage
if __name__ == "__main__":
    print("=" * 60)
    print("ADVANCED POST-BRIDGE WORKFLOWS")
    print("=" * 60)
    
    workflows = PostBridgeWorkflows()
    
    # Example: Schedule daily posts
    print("\nExample: Schedule daily posts for a week")
    print("-" * 60)
    
    accounts = workflows.api.get_accounts()
    if accounts.get("data"):
        account_id = accounts["data"][0].get("id") or accounts["data"][0].get("_id")
        
        daily_posts = [
            "Monday motivation! 💪",
            "Tuesday tips and tricks 🎯",
            "Wednesday wisdom 📚",
            "Thursday thoughts 💭",
            "Friday fun facts 🎉",
            "Saturday success stories 🌟",
            "Sunday reflection ✨"
        ]
        
        start = datetime.now() + timedelta(days=1)
        # Uncomment to run:
        # workflows.schedule_daily_posts(account_id, daily_posts, start, "09:00")
    
    print("\n✅ Workflow examples loaded. Import this module to use workflows!")

