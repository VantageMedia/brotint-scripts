# Post-Bridge API Summary

## Overview
The Post-Bridge API enables automation of social media posting and management tasks across multiple platforms.

## Base URL
```
https://api.post-bridge.com
```

## Authentication
- Method: Bearer Token
- Header: `Authorization: Bearer {api_key}`
- Content-Type: `application/json`
- Accept: `application/json`

## Pricing
- API Add-on: $5/month (in addition to subscription)
- Get API keys: https://www.post-bridge.com/dashboard/api-keys

## Key Endpoints

### Accounts
- `GET /accounts` - List all connected accounts
- `GET /accounts/{id}` - Get account details

### Posts
- `GET /posts` - List posts (with filters: account_id, status, limit, offset)
- `GET /posts/{id}` - Get post details
- `POST /posts` - Create new post
- `PUT /posts/{id}` - Update post
- `DELETE /posts/{id}` - Delete post

### Schedules
- `GET /schedules` - List scheduled posts

### Media
- `POST /media/upload` - Upload media file

### Analytics
- `GET /analytics` - Get account analytics (with date range)

## Post Creation Parameters

Required:
- `account_id` (string) - ID of account to post to
- `content` (string) - Post content/text

Optional:
- `scheduled_at` (ISO 8601 datetime) - When to post
- `media_urls` (array of strings) - URLs of media to attach
- Platform-specific parameters

## Post Status Values
- `scheduled` - Post is scheduled for future
- `published` - Post has been published
- `failed` - Post failed to publish
- `draft` - Post is in draft state

## Common Query Parameters
- `limit` (integer) - Max items to return
- `offset` (integer) - Number of items to skip
- `account_id` (string) - Filter by account
- `status` (string) - Filter by status

## Error Handling
- 400: Bad Request
- 401: Unauthorized (invalid/missing API key)
- 403: Forbidden
- 404: Not Found
- 429: Rate Limit Exceeded
- 500: Server Error

## Rate Limits
- Check response headers for rate limit information
- Implement exponential backoff for 429 errors

## Best Practices
1. Always handle errors gracefully
2. Use pagination for large datasets
3. Store and reuse media URLs
4. Validate datetime formats (ISO 8601)
5. Test with draft/scheduled posts before publishing
6. Monitor rate limits

## Resources
- [API Reference](https://api.post-bridge.com/reference)
- [Support](https://support.post-bridge.com/)
- [Discord](https://discord.gg/ypq3AhPTxf)


