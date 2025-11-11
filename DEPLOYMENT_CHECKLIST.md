# Netlify Deployment Checklist for Automated Reevaluation System

## ✅ Pre-Deployment Setup

### 1. GitHub Repository Setup
- [ ] Create a new GitHub repository (or use existing one)
- [ ] Initialize git in your local project: `git init`
- [ ] Add all files: `git add .`
- [ ] Commit changes: `git commit -m "Initial commit for Netlify deployment"`
- [ ] Push to GitHub: `git push origin main`

### 2. Netlify Account Setup
- [ ] Go to https://netlify.com and create an account
- [ ] Click "Add new site" → "Import from Git"
- [ ] Connect your GitHub repository
- [ ] Configure build settings (see below)

### 3. Build Configuration
**Build Settings:**
- Build command: `npm run build`
- Publish directory: `frontend/dist`
- Functions directory: `netlify/functions`

### 4. Environment Variables (in Netlify Dashboard)
Add these environment variables in Netlify:
```
VITE_API_URL=/.netlify/functions/api
VITE_PY_API_URL=/.netlify/functions/api
VITE_NETLIFY=true
NODE_VERSION=18
```

## 🚀 Deployment Steps

### Step 1: Push to GitHub
```bash
git add .
git commit -m "Ready for Netlify deployment"
git push origin main
```

### Step 2: Netlify Configuration
1. Go to Netlify Dashboard
2. Click "Site settings"
3. Change site name to: `automated-reevaluation-system`
4. Set build command: `npm run build`
5. Set publish directory: `frontend/dist`

### Step 3: Deploy
- Click "Deploy site" in Netlify
- Wait for build to complete (2-3 minutes)
- Your site will be available at: `https://automated-reevaluation-system.netlify.app`

## 🔧 Post-Deployment Testing

### Test the Application:
1. **Upload Answer Paper**: Test with a sample PDF/image
2. **Text Evaluation**: Test with sample text answers
3. **File Processing**: Verify OCR works on uploaded files
4. **Semantic Evaluation**: Check similarity scoring

### Monitor Logs:
- Check Netlify Functions logs in Netlify dashboard
- Monitor build logs for any errors
- Check browser console for frontend issues

## 📁 Files Created/Modified for Deployment:

### New Files:
- `netlify/functions/api.js` - Main API function
- `netlify/functions/package.json` - Function dependencies
- `frontend/.env.production` - Production environment
- `DEPLOYMENT_CHECKLIST.md` - This file

### Modified Files:
- `netlify.toml` - Netlify configuration
- `package.json` - Build scripts
- `frontend/src/config/api.js` - API endpoints

## 🎯 Expected Behavior:

1. **File Upload**: Users can upload PDF/image answer papers
2. **OCR Processing**: Python backend processes uploaded files
3. **Semantic Evaluation**: Real similarity scoring
4. **Results Display**: Detailed evaluation feedback
5. **Real-time Processing**: Fast response times

## 🚨 Common Issues & Solutions:

### Issue: Build Fails
**Solution**: Check Node.js version in Netlify settings (use Node 18)

### Issue: Functions Not Working
**Solution**: Check function logs in Netlify dashboard

### Issue: File Uploads Fail
**Solution**: Ensure multer is properly installed in functions

### Issue: Python Not Available
**Solution**: Netlify functions run in Node.js environment, Python integration needs alternative approach

## 🎉 Success Indicators:
- ✅ Build completes successfully
- ✅ Site loads at `automated-reevaluation-system.netlify.app`
- ✅ File uploads work
- ✅ OCR processing works
- ✅ Semantic evaluation returns real scores
- ✅ All API endpoints respond correctly