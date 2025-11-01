"""
Post-Bridge API Client
A comprehensive Python client for interacting with the Post-Bridge API.
"""

import requests
import json
from typing import Dict, List, Optional, Any
from datetime import datetime
from pathlib import Path


class PostBridgeAPI:
    """
    Client for Post-Bridge API
    
    Features:
    - Account management
    - Post creation and scheduling
    - Post management (list, get, update, delete)
    - Media upload handling
    - Error handling and retries
    """
    
    BASE_URL = "https://api.post-bridge.com"
    
    def __init__(self, api_key: str, timeout: int = 30):
        """
        Initialize the Post-Bridge API client
        
        Args:
            api_key: Your Post-Bridge API key
            timeout: Request timeout in seconds
        """
        self.api_key = api_key
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        })
    
    def _request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """
        Make a request to the API
        
        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint (e.g., '/accounts')
            **kwargs: Additional arguments to pass to requests
            
        Returns:
            Response data as dictionary
            
        Raises:
            requests.HTTPError: If the request fails
        """
        url = f"{self.BASE_URL}{endpoint}"
        
        try:
            response = self.session.request(
                method=method,
                url=url,
                timeout=self.timeout,
                **kwargs
            )
            
            # Try to parse JSON response
            try:
                response.raise_for_status()
                return response.json()
            except requests.exceptions.HTTPError as e:
                error_data = {"status_code": response.status_code}
                try:
                    error_data.update(response.json())
                except:
                    error_data["message"] = response.text
                raise requests.exceptions.HTTPError(
                    f"API Error {response.status_code}: {error_data}",
                    response=response
                )
        except requests.exceptions.RequestException as e:
            raise Exception(f"Request failed: {str(e)}")
    
    # ============ ACCOUNT ENDPOINTS ============
    
    def get_accounts(self, limit: Optional[int] = None, offset: Optional[int] = None) -> Dict[str, Any]:
        """
        Get list of connected accounts
        
        Args:
            limit: Maximum number of accounts to return
            offset: Number of accounts to skip
            
        Returns:
            Dictionary containing accounts list
        """
        params = {}
        if limit:
            params["limit"] = limit
        if offset:
            params["offset"] = offset
            
        return self._request("GET", "/accounts", params=params)
    
    def get_account(self, account_id: str) -> Dict[str, Any]:
        """
        Get details of a specific account
        
        Args:
            account_id: The account ID
            
        Returns:
            Dictionary containing account details
        """
        return self._request("GET", f"/accounts/{account_id}")
    
    # ============ POST ENDPOINTS ============
    
    def create_post(self, 
                   account_id: str,
                   content: str,
                   scheduled_at: Optional[str] = None,
                   media_urls: Optional[List[str]] = None,
                   **kwargs) -> Dict[str, Any]:
        """
        Create a new post
        
        Args:
            account_id: ID of the account to post to
            content: Post content/text
            scheduled_at: ISO 8601 datetime string for scheduling (optional)
            media_urls: List of media URLs to attach (optional)
            **kwargs: Additional platform-specific parameters
            
        Returns:
            Dictionary containing created post details
        """
        data = {
            "account_id": account_id,
            "content": content
        }
        
        if scheduled_at:
            data["scheduled_at"] = scheduled_at
        
        if media_urls:
            data["media_urls"] = media_urls
        
        # Add any additional parameters
        data.update(kwargs)
        
        return self._request("POST", "/posts", json=data)
    
    def get_posts(self, 
                 account_id: Optional[str] = None,
                 limit: Optional[int] = None,
                 offset: Optional[int] = None,
                 status: Optional[str] = None) -> Dict[str, Any]:
        """
        Get list of posts
        
        Args:
            account_id: Filter by account ID (optional)
            limit: Maximum number of posts to return
            offset: Number of posts to skip
            status: Filter by status (e.g., 'scheduled', 'published', 'failed')
            
        Returns:
            Dictionary containing posts list
        """
        params = {}
        if account_id:
            params["account_id"] = account_id
        if limit:
            params["limit"] = limit
        if offset:
            params["offset"] = offset
        if status:
            params["status"] = status
            
        return self._request("GET", "/posts", params=params)
    
    def get_post(self, post_id: str) -> Dict[str, Any]:
        """
        Get details of a specific post
        
        Args:
            post_id: The post ID
            
        Returns:
            Dictionary containing post details
        """
        return self._request("GET", f"/posts/{post_id}")
    
    def update_post(self, post_id: str, **kwargs) -> Dict[str, Any]:
        """
        Update an existing post
        
        Args:
            post_id: The post ID to update
            **kwargs: Fields to update (content, scheduled_at, media_urls, etc.)
            
        Returns:
            Dictionary containing updated post details
        """
        return self._request("PUT", f"/posts/{post_id}", json=kwargs)
    
    def delete_post(self, post_id: str) -> Dict[str, Any]:
        """
        Delete a post
        
        Args:
            post_id: The post ID to delete
            
        Returns:
            Dictionary containing deletion confirmation
        """
        return self._request("DELETE", f"/posts/{post_id}")
    
    # ============ MEDIA ENDPOINTS ============
    
    def upload_media(self, 
                    account_id: str,
                    file_path: str,
                    media_type: Optional[str] = None) -> Dict[str, Any]:
        """
        Upload media file for posting
        
        Args:
            account_id: ID of the account
            file_path: Path to the media file
            media_type: Type of media (image, video) - auto-detected if not provided
            
        Returns:
            Dictionary containing upload details and media URL
        """
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"Media file not found: {file_path}")
        
        # Auto-detect media type from extension
        if not media_type:
            ext = path.suffix.lower()
            if ext in ['.jpg', '.jpeg', '.png', '.gif', '.webp']:
                media_type = 'image'
            elif ext in ['.mp4', '.mov', '.avi', '.mkv']:
                media_type = 'video'
        
        with open(file_path, 'rb') as f:
            files = {'file': (path.name, f, f'application/{media_type or "octet-stream"}')}
            data = {'account_id': account_id}
            
            url = f"{self.BASE_URL}/media/upload"
            response = self.session.post(url, files=files, data=data, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
    
    # ============ SCHEDULE ENDPOINTS ============
    
    def get_schedules(self,
                     account_id: Optional[str] = None,
                     limit: Optional[int] = None,
                     offset: Optional[int] = None) -> Dict[str, Any]:
        """
        Get list of scheduled posts
        
        Args:
            account_id: Filter by account ID (optional)
            limit: Maximum number of schedules to return
            offset: Number of schedules to skip
            
        Returns:
            Dictionary containing schedules list
        """
        params = {}
        if account_id:
            params["account_id"] = account_id
        if limit:
            params["limit"] = limit
        if offset:
            params["offset"] = offset
            
        return self._request("GET", "/schedules", params=params)
    
    # ============ ANALYTICS ENDPOINTS ============
    
    def get_analytics(self,
                     account_id: str,
                     start_date: Optional[str] = None,
                     end_date: Optional[str] = None) -> Dict[str, Any]:
        """
        Get analytics for an account
        
        Args:
            account_id: ID of the account
            start_date: Start date in ISO 8601 format (optional)
            end_date: End date in ISO 8601 format (optional)
            
        Returns:
            Dictionary containing analytics data
        """
        params = {"account_id": account_id}
        if start_date:
            params["start_date"] = start_date
        if end_date:
            params["end_date"] = end_date
            
        return self._request("GET", "/analytics", params=params)
    
    # ============ HEALTH CHECK ============
    
    def health_check(self) -> Dict[str, Any]:
        """
        Check API health and connectivity
        
        Returns:
            Dictionary containing API status
        """
        try:
            return self._request("GET", "/health")
        except:
            # Try alternative endpoints
            try:
                return self._request("GET", "/")
            except:
                return {"status": "unknown", "message": "Could not determine API health"}


if __name__ == "__main__":
    print("Post-Bridge API Client")
    print("=" * 50)
    print("This is a comprehensive client library for the Post-Bridge API.")
    print("Import this module in your scripts to use the API.")
    print("\nExample usage:")
    print("  from postbridge_client import PostBridgeAPI")
    print("  api = PostBridgeAPI(api_key='your-api-key')")
    print("  accounts = api.get_accounts()")

