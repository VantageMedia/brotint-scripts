"""
Quick test script to verify API connection and basic functionality
"""

import os
from dotenv import load_dotenv
from postbridge_client import PostBridgeAPI

load_dotenv()

api_key = os.getenv("POSTBRIDGE_API_KEY")

if not api_key:
    print("❌ POSTBRIDGE_API_KEY not found in environment")
    print("   Please create a .env file with: POSTBRIDGE_API_KEY=your-key")
    exit(1)

print("🔍 Testing Post-Bridge API Connection...")
print("=" * 50)

try:
    api = PostBridgeAPI(api_key)
    
    # Test 1: Health check
    print("\n[1/3] Testing API connectivity...")
    health = api.health_check()
    print(f"   ✓ API is responding")
    
    # Test 2: Get accounts
    print("\n[2/3] Fetching accounts...")
    accounts = api.get_accounts()
    
    if isinstance(accounts, dict):
        if "data" in accounts:
            account_count = len(accounts["data"])
            print(f"   ✓ Found {account_count} account(s)")
            if account_count > 0:
                print(f"   Account: {accounts['data'][0].get('name', 'N/A')}")
        else:
            print(f"   ✓ Response received: {list(accounts.keys())}")
    else:
        print(f"   ✓ Response: {accounts}")
    
    # Test 3: Get posts
    print("\n[3/3] Fetching posts...")
    posts = api.get_posts(limit=5)
    
    if isinstance(posts, dict):
        if "data" in posts:
            post_count = len(posts["data"])
            print(f"   ✓ Found {post_count} post(s)")
        else:
            print(f"   ✓ Response received: {list(posts.keys())}")
    else:
        print(f"   ✓ Response: {posts}")
    
    print("\n" + "=" * 50)
    print("✅ All tests passed! API is working correctly.")
    print("=" * 50)
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

