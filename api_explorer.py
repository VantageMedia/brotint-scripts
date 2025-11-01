"""
Post-Bridge API Explorer
Comprehensive exploration script to test and document all API endpoints.
This script systematically tests various aspects of the Post-Bridge API.
"""

import json
import time
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from pathlib import Path

from postbridge_client import PostBridgeAPI


class APIExplorer:
    """
    Comprehensive API explorer that tests endpoints, documents findings,
    and generates detailed reports.
    """
    
    def __init__(self, api_key: str):
        """Initialize the API explorer"""
        self.client = PostBridgeAPI(api_key)
        self.results = {
            "exploration_start": datetime.now().isoformat(),
            "endpoints_tested": [],
            "findings": [],
            "errors": [],
            "capabilities": {}
        }
    
    def log_result(self, endpoint: str, method: str, success: bool, 
                  data: Any = None, error: Optional[str] = None):
        """Log exploration result"""
        result = {
            "timestamp": datetime.now().isoformat(),
            "endpoint": endpoint,
            "method": method,
            "success": success,
            "response_data": data if success else None,
            "error": error if not success else None
        }
        self.results["endpoints_tested"].append(result)
        
        if not success:
            self.results["errors"].append({
                "endpoint": endpoint,
                "method": method,
                "error": error,
                "timestamp": datetime.now().isoformat()
            })
    
    def explore_health_check(self):
        """Test 1: API Health and Connectivity"""
        print("\n[TEST 1] Health Check & Connectivity")
        print("-" * 50)
        try:
            result = self.client.health_check()
            self.log_result("/health", "GET", True, result)
            print(f"✓ Health check successful: {json.dumps(result, indent=2)}")
        except Exception as e:
            self.log_result("/health", "GET", False, error=str(e))
            print(f"✗ Health check failed: {str(e)}")
        time.sleep(0.5)
    
    def explore_accounts(self):
        """Test 2-5: Account Management Endpoints"""
        print("\n[TEST 2-5] Account Management")
        print("-" * 50)
        
        # Test 2: List accounts
        try:
            accounts = self.client.get_accounts()
            self.log_result("/accounts", "GET", True, accounts)
            print(f"✓ Retrieved accounts list")
            if isinstance(accounts, dict) and "data" in accounts:
                account_list = accounts["data"]
                print(f"  Found {len(account_list)} accounts")
                
                # Test 3: Get specific account
                if account_list:
                    account_id = account_list[0].get("id") or account_list[0].get("_id")
                    if account_id:
                        try:
                            account_details = self.client.get_account(account_id)
                            self.log_result(f"/accounts/{account_id}", "GET", True, account_details)
                            print(f"✓ Retrieved account details for {account_id}")
                            
                            # Document account structure
                            self.results["findings"].append({
                                "category": "account_structure",
                                "finding": "Account object structure",
                                "data": account_details
                            })
                        except Exception as e:
                            self.log_result(f"/accounts/{account_id}", "GET", False, error=str(e))
                            print(f"✗ Failed to get account details: {str(e)}")
            else:
                print(f"  Accounts response: {json.dumps(accounts, indent=2)}")
        except Exception as e:
            self.log_result("/accounts", "GET", False, error=str(e))
            print(f"✗ Failed to retrieve accounts: {str(e)}")
        
        time.sleep(0.5)
        
        # Test 4: Pagination
        try:
            accounts_paginated = self.client.get_accounts(limit=5, offset=0)
            self.log_result("/accounts?limit=5&offset=0", "GET", True, accounts_paginated)
            print(f"✓ Tested pagination")
        except Exception as e:
            self.log_result("/accounts?limit=5&offset=0", "GET", False, error=str(e))
            print(f"✗ Pagination test failed: {str(e)}")
        
        time.sleep(0.5)
    
    def explore_posts(self):
        """Test 6-15: Post Management Endpoints"""
        print("\n[TEST 6-15] Post Management")
        print("-" * 50)
        
        # Test 6: List posts
        try:
            posts = self.client.get_posts()
            self.log_result("/posts", "GET", True, posts)
            print(f"✓ Retrieved posts list")
            
            if isinstance(posts, dict) and "data" in posts:
                post_list = posts["data"]
                print(f"  Found {len(post_list)} posts")
                
                if post_list:
                    post_id = post_list[0].get("id") or post_list[0].get("_id")
                    if post_id:
                        # Test 7: Get specific post
                        try:
                            post_details = self.client.get_post(post_id)
                            self.log_result(f"/posts/{post_id}", "GET", True, post_details)
                            print(f"✓ Retrieved post details for {post_id}")
                            
                            # Document post structure
                            self.results["findings"].append({
                                "category": "post_structure",
                                "finding": "Post object structure",
                                "data": post_details
                            })
                        except Exception as e:
                            self.log_result(f"/posts/{post_id}", "GET", False, error=str(e))
                            print(f"✗ Failed to get post details: {str(e)}")
        except Exception as e:
            self.log_result("/posts", "GET", False, error=str(e))
            print(f"✗ Failed to retrieve posts: {str(e)}")
        
        time.sleep(0.5)
        
        # Test 8: Filter posts by status
        for status in ["scheduled", "published", "failed", "draft"]:
            try:
                filtered_posts = self.client.get_posts(status=status)
                self.log_result(f"/posts?status={status}", "GET", True, filtered_posts)
                print(f"✓ Tested status filter: {status}")
            except Exception as e:
                self.log_result(f"/posts?status={status}", "GET", False, error=str(e))
                # Don't print error - some statuses might not be valid
        time.sleep(0.5)
        
        # Test 9: Pagination for posts
        try:
            posts_paginated = self.client.get_posts(limit=10, offset=0)
            self.log_result("/posts?limit=10&offset=0", "GET", True, posts_paginated)
            print(f"✓ Tested posts pagination")
        except Exception as e:
            self.log_result("/posts?limit=10&offset=0", "GET", False, error=str(e))
        
        time.sleep(0.5)
        
        # Test 10-11: Get accounts first for creating posts
        try:
            accounts = self.client.get_accounts()
            if isinstance(accounts, dict) and "data" in accounts and accounts["data"]:
                account_id = accounts["data"][0].get("id") or accounts["data"][0].get("_id")
                
                if account_id:
                    # Test 10: Create a simple post (draft/test)
                    try:
                        test_content = f"API Test Post - {datetime.now().isoformat()}"
                        new_post = self.client.create_post(
                            account_id=account_id,
                            content=test_content
                        )
                        self.log_result("/posts", "POST", True, new_post)
                        print(f"✓ Created test post")
                        
                        created_post_id = new_post.get("id") or new_post.get("_id") or new_post.get("data", {}).get("id")
                        
                        if created_post_id:
                            # Test 11: Update post
                            try:
                                updated_post = self.client.update_post(
                                    created_post_id,
                                    content=f"Updated: {test_content}"
                                )
                                self.log_result(f"/posts/{created_post_id}", "PUT", True, updated_post)
                                print(f"✓ Updated post")
                            except Exception as e:
                                self.log_result(f"/posts/{created_post_id}", "PUT", False, error=str(e))
                                print(f"✗ Failed to update post: {str(e)}")
                            
                            # Test 12: Delete post (cleanup)
                            try:
                                deleted = self.client.delete_post(created_post_id)
                                self.log_result(f"/posts/{created_post_id}", "DELETE", True, deleted)
                                print(f"✓ Deleted test post (cleanup)")
                            except Exception as e:
                                self.log_result(f"/posts/{created_post_id}", "DELETE", False, error=str(e))
                                print(f"✗ Failed to delete post: {str(e)}")
                                
                    except Exception as e:
                        self.log_result("/posts", "POST", False, error=str(e))
                        print(f"✗ Failed to create post: {str(e)}")
                        
                        # Test 12: Schedule post (future date)
                        try:
                            future_date = (datetime.now() + timedelta(days=1)).isoformat()
                            scheduled_post = self.client.create_post(
                                account_id=account_id,
                                content=f"Scheduled test - {datetime.now().isoformat()}",
                                scheduled_at=future_date
                            )
                            self.log_result("/posts (scheduled)", "POST", True, scheduled_post)
                            print(f"✓ Created scheduled post")
                        except Exception as e:
                            self.log_result("/posts (scheduled)", "POST", False, error=str(e))
                            print(f"✗ Failed to create scheduled post: {str(e)}")
                            
        except Exception as e:
            print(f"✗ Could not test post creation: {str(e)}")
        
        time.sleep(0.5)
    
    def explore_schedules(self):
        """Test 13-14: Schedule Management"""
        print("\n[TEST 13-14] Schedule Management")
        print("-" * 50)
        
        try:
            schedules = self.client.get_schedules()
            self.log_result("/schedules", "GET", True, schedules)
            print(f"✓ Retrieved schedules list")
        except Exception as e:
            self.log_result("/schedules", "GET", False, error=str(e))
            print(f"✗ Failed to retrieve schedules: {str(e)}")
        
        time.sleep(0.5)
        
        try:
            schedules_paginated = self.client.get_schedules(limit=10, offset=0)
            self.log_result("/schedules?limit=10", "GET", True, schedules_paginated)
            print(f"✓ Tested schedule pagination")
        except Exception as e:
            self.log_result("/schedules?limit=10", "GET", False, error=str(e))
    
    def explore_analytics(self):
        """Test 15-16: Analytics Endpoints"""
        print("\n[TEST 15-16] Analytics")
        print("-" * 50)
        
        try:
            accounts = self.client.get_accounts()
            if isinstance(accounts, dict) and "data" in accounts and accounts["data"]:
                account_id = accounts["data"][0].get("id") or accounts["data"][0].get("_id")
                
                if account_id:
                    try:
                        analytics = self.client.get_analytics(account_id)
                        self.log_result("/analytics", "GET", True, analytics)
                        print(f"✓ Retrieved analytics")
                    except Exception as e:
                        self.log_result("/analytics", "GET", False, error=str(e))
                        print(f"✗ Failed to retrieve analytics: {str(e)}")
                    
                    # Test date range
                    try:
                        start_date = (datetime.now() - timedelta(days=30)).isoformat()
                        end_date = datetime.now().isoformat()
                        analytics_dated = self.client.get_analytics(
                            account_id,
                            start_date=start_date,
                            end_date=end_date
                        )
                        self.log_result("/analytics (dated)", "GET", True, analytics_dated)
                        print(f"✓ Tested analytics with date range")
                    except Exception as e:
                        self.log_result("/analytics (dated)", "GET", False, error=str(e))
        except Exception as e:
            print(f"✗ Could not test analytics: {str(e)}")
    
    def explore_media(self):
        """Test 17-20: Media Upload"""
        print("\n[TEST 17-20] Media Upload")
        print("-" * 50)
        
        # Check for test media files
        test_files = ["test_image.jpg", "test_image.png", "test_video.mp4"]
        found_files = [f for f in test_files if Path(f).exists()]
        
        if not found_files:
            print("⚠ No test media files found. Skipping media upload tests.")
            print("  (Create test_image.jpg or test_video.mp4 to test uploads)")
            return
        
        try:
            accounts = self.client.get_accounts()
            if isinstance(accounts, dict) and "data" in accounts and accounts["data"]:
                account_id = accounts["data"][0].get("id") or accounts["data"][0].get("_id")
                
                if account_id:
                    for test_file in found_files[:2]:  # Test max 2 files
                        try:
                            result = self.client.upload_media(account_id, test_file)
                            self.log_result("/media/upload", "POST", True, result)
                            print(f"✓ Uploaded {test_file}")
                        except Exception as e:
                            self.log_result("/media/upload", "POST", False, error=str(e))
                            print(f"✗ Failed to upload {test_file}: {str(e)}")
                        time.sleep(1)
        except Exception as e:
            print(f"✗ Could not test media upload: {str(e)}")
    
    def explore_error_handling(self):
        """Test 21-25: Error Handling"""
        print("\n[TEST 21-25] Error Handling")
        print("-" * 50)
        
        # Test invalid endpoint
        try:
            self.client._request("GET", "/invalid-endpoint-that-does-not-exist")
            print("✗ Should have failed on invalid endpoint")
        except Exception as e:
            print(f"✓ Properly handled invalid endpoint: {type(e).__name__}")
        
        # Test invalid post ID
        try:
            self.client.get_post("invalid-post-id-12345")
        except Exception as e:
            print(f"✓ Properly handled invalid post ID: {type(e).__name__}")
        
        # Test invalid account ID
        try:
            self.client.get_account("invalid-account-id-12345")
        except Exception as e:
            print(f"✓ Properly handled invalid account ID: {type(e).__name__}")
    
    def explore_rate_limits(self):
        """Test 26-30: Rate Limiting and Performance"""
        print("\n[TEST 26-30] Rate Limiting & Performance")
        print("-" * 50)
        
        print("Testing rapid requests...")
        start_time = time.time()
        success_count = 0
        
        for i in range(10):
            try:
                self.client.get_accounts()
                success_count += 1
                time.sleep(0.1)  # Small delay to avoid overwhelming
            except Exception as e:
                if "429" in str(e) or "rate limit" in str(e).lower():
                    print(f"✓ Rate limit detected (expected after {i+1} requests)")
                    break
        
        elapsed = time.time() - start_time
        print(f"Completed {success_count} requests in {elapsed:.2f}s")
        print(f"Average: {elapsed/success_count*1000:.2f}ms per request" if success_count > 0 else "")
    
    def explore_response_structures(self):
        """Test 31-35: Response Structure Analysis"""
        print("\n[TEST 31-35] Response Structure Analysis")
        print("-" * 50)
        
        structures = {}
        
        # Analyze accounts response
        try:
            accounts = self.client.get_accounts()
            structures["accounts"] = self._analyze_structure(accounts)
            print("✓ Analyzed accounts response structure")
        except Exception as e:
            print(f"✗ Could not analyze accounts structure: {str(e)}")
        
        # Analyze posts response
        try:
            posts = self.client.get_posts(limit=1)
            structures["posts"] = self._analyze_structure(posts)
            print("✓ Analyzed posts response structure")
        except Exception as e:
            print(f"✗ Could not analyze posts structure: {str(e)}")
        
        self.results["capabilities"]["response_structures"] = structures
    
    def _analyze_structure(self, data: Any, max_depth: int = 3, depth: int = 0) -> Dict:
        """Recursively analyze data structure"""
        if depth >= max_depth:
            return {"type": str(type(data).__name__), "truncated": True}
        
        if isinstance(data, dict):
            return {
                "type": "object",
                "keys": list(data.keys()),
                "structure": {k: self._analyze_structure(v, max_depth, depth+1) 
                             for k, v in list(data.items())[:5]}
            }
        elif isinstance(data, list):
            return {
                "type": "array",
                "length": len(data),
                "item_structure": self._analyze_structure(data[0], max_depth, depth+1) if data else None
            }
        else:
            return {"type": str(type(data).__name__)}
    
    def explore_authentication(self):
        """Test 36-40: Authentication & Security"""
        print("\n[TEST 36-40] Authentication & Security")
        print("-" * 50)
        
        # Test with invalid token
        original_key = self.client.api_key
        self.client.api_key = "invalid-key-test"
        self.client.session.headers.update({"Authorization": f"Bearer invalid-key-test"})
        
        try:
            self.client.get_accounts()
            print("✗ Should have failed with invalid key")
        except Exception as e:
            print(f"✓ Properly rejected invalid API key: {type(e).__name__}")
        
        # Restore valid key
        self.client.api_key = original_key
        self.client.session.headers.update({"Authorization": f"Bearer {original_key}"})
        
        # Test without auth header
        try:
            original_auth = self.client.session.headers.get("Authorization")
            del self.client.session.headers["Authorization"]
            try:
                self.client.get_accounts()
                print("✗ Should require authentication")
            except Exception as e:
                print(f"✓ Properly requires authentication: {type(e).__name__}")
            finally:
                self.client.session.headers["Authorization"] = original_auth
        except Exception as e:
            print(f"✗ Auth test error: {str(e)}")
    
    def run_full_exploration(self):
        """Run complete API exploration"""
        print("=" * 50)
        print("POST-BRIDGE API COMPREHENSIVE EXPLORATION")
        print("=" * 50)
        print(f"Started at: {datetime.now().isoformat()}")
        
        # Run all exploration tests
        self.explore_health_check()
        self.explore_accounts()
        self.explore_posts()
        self.explore_schedules()
        self.explore_analytics()
        self.explore_media()
        self.explore_error_handling()
        self.explore_rate_limits()
        self.explore_response_structures()
        self.explore_authentication()
        
        # Finalize results
        self.results["exploration_end"] = datetime.now().isoformat()
        
        # Calculate statistics
        total_tests = len(self.results["endpoints_tested"])
        successful_tests = sum(1 for t in self.results["endpoints_tested"] if t["success"])
        failed_tests = total_tests - successful_tests
        
        self.results["statistics"] = {
            "total_tests": total_tests,
            "successful": successful_tests,
            "failed": failed_tests,
            "success_rate": f"{(successful_tests/total_tests*100):.1f}%" if total_tests > 0 else "0%"
        }
        
        print("\n" + "=" * 50)
        print("EXPLORATION COMPLETE")
        print("=" * 50)
        print(f"Total tests: {total_tests}")
        print(f"Successful: {successful_tests}")
        print(f"Failed: {failed_tests}")
        print(f"Success rate: {self.results['statistics']['success_rate']}")
        
        return self.results
    
    def save_results(self, filename: str = "api_exploration_results.json"):
        """Save exploration results to file"""
        output_file = Path(filename)
        with open(output_file, 'w') as f:
            json.dump(self.results, f, indent=2, default=str)
        print(f"\n✓ Results saved to {output_file}")
        return output_file


if __name__ == "__main__":
    import os
    from dotenv import load_dotenv
    
    # Try to load API key from environment
    load_dotenv()
    api_key = os.getenv("POSTBRIDGE_API_KEY")
    
    if not api_key:
        print("=" * 50)
        print("POST-BRIDGE API EXPLORER")
        print("=" * 50)
        print("\nPlease provide your Post-Bridge API key.")
        print("You can:")
        print("  1. Set POSTBRIDGE_API_KEY environment variable")
        print("  2. Create a .env file with: POSTBRIDGE_API_KEY=your-key")
        print("  3. Enter it when prompted")
        print()
        api_key = input("Enter your Post-Bridge API key: ").strip()
    
    if not api_key:
        print("Error: API key is required")
        exit(1)
    
    # Run exploration
    explorer = APIExplorer(api_key)
    results = explorer.run_full_exploration()
    explorer.save_results()
    
    print("\n✓ Exploration complete! Check api_exploration_results.json for details.")

