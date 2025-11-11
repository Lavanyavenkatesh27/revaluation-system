# 🚀 Netlify Deployment Guide for OCR Application

## Quick Deploy Steps:

### Option 1: Deploy via Netlify CLI (Recommended)
```bash
# 1. Login to Netlify
netlify login

# 2. Deploy the site
netlify deploy --prod --dir=frontend/dist

# 3. Set environment variables in Netlify dashboard
```

### Option 2: Deploy via Netlify Dashboard
1. Go to [netlify.com](https://netlify.com)
2. Click "New site from Git"
3. Connect your GitHub repository
4. Set build settings:
   - Build command: `cd frontend && npm run build`
   - Publish directory: `frontend/dist`
5. Deploy!

## Environment Variables to Set in Netlify:
- `VITE_API_URL`: Your backend API URL (you'll need to deploy backend separately)

## Backend Deployment:
Your backend needs to be deployed separately (e.g., Heroku, Railway, Render) since Netlify only hosts static sites.

## Current Status:
✅ Frontend built successfully
✅ Netlify configuration created
✅ Ready for deployment

## Next Steps:
1. Deploy backend to a service like Heroku
2. Update VITE_API_URL with your backend URL
3. Deploy frontend to Netlify
