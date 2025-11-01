# Post-Bridge API Integration Suite

A comprehensive Python toolkit for exploring, testing, and integrating with the [Post-Bridge API](https://api.post-bridge.com/reference).

## 🚀 Features

- **Complete API Client**: Full-featured Python client for all Post-Bridge API endpoints
- **Comprehensive Explorer**: Systematic testing of 40+ API scenarios
- **Error Handling**: Robust error handling and retry logic
- **Media Upload Support**: Handle image and video uploads
- **Documentation**: Auto-generated exploration reports

## 📋 Prerequisites

- Python 3.7+
- Active Post-Bridge subscription
- API Add-on enabled ($5/month)
- API key from [Post-Bridge Dashboard](https://www.post-bridge.com/dashboard/api-keys)

## 🛠️ Installation

```bash
pip install -r requirements.txt
```

## 🔑 Setup

1. **Get your API key:**
   - Log in to [Post-Bridge Dashboard](https://www.post-bridge.com/dashboard/api-keys)
   - Copy your API key

2. **Set up environment variable:**
   - Create a `.env` file:
     ```
     POSTBRIDGE_API_KEY=your-api-key-here
     ```
   - Or export it:
     ```bash
     export POSTBRIDGE_API_KEY=your-api-key-here
     ```

## 📚 Usage

### Basic API Client Usage

```python
from postbridge_client import PostBridgeAPI

# Initialize client
api = PostBridgeAPI(api_key="your-api-key")

# Get all accounts
accounts = api.get_accounts()
print(f"Connected accounts: {accounts}")

# Create a post
post = api.create_post(
    account_id="account-id-here",
    content="Hello from the API! 🚀"
)

# Schedule a post
from datetime import datetime, timedelta
scheduled_time = (datetime.now() + timedelta(days=1)).isoformat()

scheduled_post = api.create_post(
    account_id="account-id-here",
    content="This is scheduled!",
    scheduled_at=scheduled_time
)

# Get posts
posts = api.get_posts(status="scheduled")
print(f"Scheduled posts: {posts}")

# Update a post
api.update_post(
    post_id="post-id-here",
    content="Updated content!"
)

# Delete a post
api.delete_post(post_id="post-id-here")
```

### Running the Comprehensive Explorer

The explorer systematically tests 40+ different aspects of the API:

```bash
python api_explorer.py
```

This will:
- Test all endpoints
- Check error handling
- Analyze response structures
- Test rate limiting
- Verify authentication
- Generate detailed reports

Results are saved to `api_exploration_results.json`.

## 📖 API Reference

### Account Management

```python
# List all accounts
accounts = api.get_accounts(limit=10, offset=0)

# Get specific account
account = api.get_account(account_id="account-id")
```

### Post Management

```python
# Create post
post = api.create_post(
    account_id="account-id",
    content="Post content",
    scheduled_at="2024-12-31T12:00:00Z",  # Optional
    media_urls=["https://example.com/image.jpg"]  # Optional
)

# List posts
posts = api.get_posts(
    account_id="account-id",  # Optional filter
    status="scheduled",       # Optional: scheduled, published, failed, draft
    limit=10,
    offset=0
)

# Get post details
post = api.get_post(post_id="post-id")

# Update post
updated = api.update_post(
    post_id="post-id",
    content="New content"
)

# Delete post
api.delete_post(post_id="post-id")
```

### Media Upload

```python
# Upload media file
media = api.upload_media(
    account_id="account-id",
    file_path="./image.jpg"
)

# Use uploaded media in post
post = api.create_post(
    account_id="account-id",
    content="Post with media",
    media_urls=[media["url"]]
)
```

### Scheduling

```python
# Get scheduled posts
schedules = api.get_schedules(
    account_id="account-id",  # Optional
    limit=10,
    offset=0
)
```

### Analytics

```python
# Get analytics
analytics = api.get_analytics(
    account_id="account-id",
    start_date="2024-01-01T00:00:00Z",  # Optional
    end_date="2024-12-31T23:59:59Z"     # Optional
)
```

## 🔍 Exploration Results

After running the explorer, check `api_exploration_results.json` for:
- All tested endpoints
- Response structures
- Error patterns
- Rate limit information
- API capabilities

## 🛡️ Error Handling

The client includes comprehensive error handling:

```python
try:
    post = api.create_post(account_id="...", content="...")
except requests.exceptions.HTTPError as e:
    print(f"API Error: {e}")
except Exception as e:
    print(f"Error: {e}")
```

## 📝 Notes

- All datetime values should be in ISO 8601 format
- Rate limiting is handled automatically with delays
- Media uploads support common image/video formats
- The API uses Bearer token authentication

## 🔗 Resources

- [API Documentation](https://api.post-bridge.com/reference)
- [Support Articles](https://support.post-bridge.com/)
- [Discord Community](https://discord.gg/ypq3AhPTxf)
- [Dashboard](https://www.post-bridge.com/dashboard)

## 📄 License

This is a client library and exploration tool for the Post-Bridge API.

## 🤝 Contributing

Feel free to extend this toolkit with additional features and improvements!

---

**Ready to make some magic happen! ✨**

