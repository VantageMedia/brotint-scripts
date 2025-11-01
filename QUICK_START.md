# Quick Start Guide

Get up and running with the Post-Bridge API in 5 minutes!

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Get Your API Key

1. Go to https://www.post-bridge.com/dashboard/api-keys
2. Copy your API key
3. Create a `.env` file:
   ```
   POSTBRIDGE_API_KEY=your-api-key-here
   ```

## Step 3: Test Connection

```bash
python quick_test.py
```

This will verify your API key works and show your connected accounts.

## Step 4: Explore the API

Run the comprehensive explorer (40+ tests):

```bash
python api_explorer.py
```

This will:
- Test all endpoints
- Document response structures
- Check error handling
- Generate detailed reports

Results saved to `api_exploration_results.json`

## Step 5: Try Examples

```bash
python example_usage.py
```

## Step 6: Build Your Magic ✨

Now you're ready to build amazing automation workflows!

### Simple Post
```python
from postbridge_client import PostBridgeAPI

api = PostBridgeAPI("your-api-key")
post = api.create_post(
    account_id="account-id",
    content="Hello World! 🚀"
)
```

### Schedule Post
```python
from datetime import datetime, timedelta

scheduled_time = (datetime.now() + timedelta(days=1)).isoformat()
post = api.create_post(
    account_id="account-id",
    content="This is scheduled!",
    scheduled_at=scheduled_time
)
```

### Advanced Workflows
```python
from advanced_workflows import PostBridgeWorkflows

workflows = PostBridgeWorkflows()
# Schedule multiple posts
workflows.schedule_daily_posts(...)
# Cross-platform posting
workflows.cross_platform_post(...)
```

## Files Overview

- `postbridge_client.py` - Main API client
- `api_explorer.py` - Comprehensive API explorer (40+ tests)
- `quick_test.py` - Quick connection test
- `example_usage.py` - Usage examples
- `advanced_workflows.py` - Advanced automation workflows
- `api_summary.md` - API reference summary
- `README.md` - Full documentation

## Next Steps

1. ✅ Test your connection
2. ✅ Explore the API
3. ✅ Review examples
4. ✅ Build your automation!

## Need Help?

- API Docs: https://api.post-bridge.com/reference
- Discord: https://discord.gg/ypq3AhPTxf
- Support: https://support.post-bridge.com/

---

**You're all set! Time to make some magic happen! ✨**


