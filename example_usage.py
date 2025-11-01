"""
Example usage of the Post-Bridge API Client
Demonstrates common workflows and use cases.
"""

import os
import json
from datetime import datetime, timedelta
from dotenv import load_dotenv
from postbridge_client import PostBridgeAPI

# Load environment variables
load_dotenv()

# Initialize the API client
api_key = os.getenv("POSTBRIDGE_API_KEY")
if not api_key:
    raise ValueError("Please set POSTBRIDGE_API_KEY in your .env file")

api = PostBridgeAPI(api_key)


def example_get_accounts():
    """Example: Get all connected accounts"""
    print("\n=== Getting Accounts ===")
    accounts = api.get_accounts()
    print(f"Found accounts: {json.dumps(accounts, indent=2)}")
    return accounts


def example_create_simple_post():
    """Example: Create a simple text post"""
    print("\n=== Creating Simple Post ===")
    
    # First, get an account
    accounts = api.get_accounts()
    if not accounts.get("data"):
        print("No accounts available")
        return None
    
    account_id = accounts["data"][0]["id"]
    
    # Create the post
    post = api.create_post(
        account_id=account_id,
        content="Hello from Post-Bridge API! 🚀"
    )
    
    print(f"Created post: {json.dumps(post, indent=2)}")
    return post


def example_schedule_post():
    """Example: Schedule a post for later"""
    print("\n=== Scheduling a Post ===")
    
    accounts = api.get_accounts()
    if not accounts.get("data"):
        print("No accounts available")
        return None
    
    account_id = accounts["data"][0]["id"]
    
    # Schedule for 1 day from now
    scheduled_time = (datetime.now() + timedelta(days=1)).isoformat()
    
    post = api.create_post(
        account_id=account_id,
        content="This post is scheduled! ⏰",
        scheduled_at=scheduled_time
    )
    
    print(f"Scheduled post: {json.dumps(post, indent=2)}")
    return post


def example_list_posts():
    """Example: List and filter posts"""
    print("\n=== Listing Posts ===")
    
    # Get all scheduled posts
    scheduled = api.get_posts(status="scheduled")
    print(f"Scheduled posts: {len(scheduled.get('data', []))}")
    
    # Get published posts
    published = api.get_posts(status="published")
    print(f"Published posts: {len(published.get('data', []))}")
    
    # Get with pagination
    posts = api.get_posts(limit=10, offset=0)
    print(f"Posts (paginated): {json.dumps(posts, indent=2)}")
    
    return posts


def example_update_post():
    """Example: Update an existing post"""
    print("\n=== Updating a Post ===")
    
    # Get a post to update (preferably a draft or scheduled one)
    posts = api.get_posts(status="scheduled", limit=1)
    
    if not posts.get("data"):
        print("No scheduled posts to update")
        return None
    
    post_id = posts["data"][0]["id"]
    
    # Update the post
    updated = api.update_post(
        post_id=post_id,
        content="This post has been updated! ✏️"
    )
    
    print(f"Updated post: {json.dumps(updated, indent=2)}")
    return updated


def example_upload_and_post():
    """Example: Upload media and create a post with it"""
    print("\n=== Upload Media and Post ===")
    
    accounts = api.get_accounts()
    if not accounts.get("data"):
        print("No accounts available")
        return None
    
    account_id = accounts["data"][0]["id"]
    
    # Check if test image exists
    from pathlib import Path
    test_image = Path("test_image.jpg")
    
    if not test_image.exists():
        print(f"⚠ Test image not found at {test_image}")
        print("Skipping media upload example")
        return None
    
    # Upload media
    print(f"Uploading {test_image}...")
    media = api.upload_media(account_id, str(test_image))
    print(f"Uploaded: {json.dumps(media, indent=2)}")
    
    # Create post with media
    post = api.create_post(
        account_id=account_id,
        content="Check out this image! 📸",
        media_urls=[media.get("url") or media.get("media_url")]
    )
    
    print(f"Created post with media: {json.dumps(post, indent=2)}")
    return post


def example_bulk_schedule():
    """Example: Schedule multiple posts"""
    print("\n=== Bulk Scheduling ===")
    
    accounts = api.get_accounts()
    if not accounts.get("data"):
        print("No accounts available")
        return None
    
    account_id = accounts["data"][0]["id"]
    
    # Schedule 5 posts, one per day
    scheduled_posts = []
    base_time = datetime.now() + timedelta(days=1)
    
    for i in range(5):
        scheduled_time = (base_time + timedelta(days=i)).isoformat()
        content = f"Day {i+1} of our scheduled series! 📅"
        
        try:
            post = api.create_post(
                account_id=account_id,
                content=content,
                scheduled_at=scheduled_time
            )
            scheduled_posts.append(post)
            print(f"✓ Scheduled post {i+1} for {scheduled_time}")
        except Exception as e:
            print(f"✗ Failed to schedule post {i+1}: {e}")
    
    print(f"\nSuccessfully scheduled {len(scheduled_posts)} posts")
    return scheduled_posts


def example_get_analytics():
    """Example: Get account analytics"""
    print("\n=== Getting Analytics ===")
    
    accounts = api.get_accounts()
    if not accounts.get("data"):
        print("No accounts available")
        return None
    
    account_id = accounts["data"][0]["id"]
    
    # Get analytics for last 30 days
    end_date = datetime.now()
    start_date = end_date - timedelta(days=30)
    
    analytics = api.get_analytics(
        account_id=account_id,
        start_date=start_date.isoformat(),
        end_date=end_date.isoformat()
    )
    
    print(f"Analytics: {json.dumps(analytics, indent=2)}")
    return analytics


if __name__ == "__main__":
    import json
    
    print("=" * 60)
    print("POST-BRIDGE API USAGE EXAMPLES")
    print("=" * 60)
    
    try:
        # Run examples
        accounts = example_get_accounts()
        example_list_posts()
        # Uncomment to create/update posts:
        # example_create_simple_post()
        # example_schedule_post()
        # example_update_post()
        # example_upload_and_post()
        # example_bulk_schedule()
        # example_get_analytics()
        
        print("\n" + "=" * 60)
        print("Examples completed!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()

