# 📤 GitHub Upload Guide

## Step 1: Create GitHub Repository

1. Go to [GitHub.com](https://github.com) and sign in
2. Click the "+" icon in the top right corner
3. Select "New repository"
4. Fill in the repository details:
   - **Repository name**: `krishi-sahayak` (or your preferred name)
   - **Description**: `🌾 AI-Powered Agriculture Assistant for Indian Farmers - Crop Health, Pest Detection, Weed Management & Irrigation Optimization`
   - **Visibility**: Public (recommended) or Private
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
5. Click "Create repository"

## Step 2: Connect Local Repository to GitHub

After creating the repository, GitHub will show you commands. Use these:

```bash
# Add the remote origin (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/krishi-sahayak.git

# Rename the default branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

## Step 3: Verify Upload

1. Refresh your GitHub repository page
2. You should see all your files uploaded
3. The README.md will be displayed automatically

## Step 4: Configure Repository Settings

### Add Topics/Tags
1. Go to your repository on GitHub
2. Click the gear icon next to "About"
3. Add topics: `agriculture`, `ai`, `machine-learning`, `computer-vision`, `streamlit`, `indian-farmers`, `crop-health`, `pest-detection`

### Enable Issues and Discussions
1. Go to Settings tab
2. Scroll to "Features" section
3. Enable "Issues" and "Discussions"

### Add Repository Description
Update the description to:
```
🌾 Krishi Sahayak - AI-Powered Agriculture Assistant for Indian Farmers. Features crop health monitoring, pest detection, weed management, and irrigation optimization using advanced computer vision and machine learning.
```

## Step 5: Create Releases (Optional)

1. Go to "Releases" tab
2. Click "Create a new release"
3. Tag version: `v1.0.0`
4. Release title: `Krishi Sahayak v1.0.0 - Initial Release`
5. Describe the features and capabilities

## Commands Summary

Here are the exact commands to run in your terminal:

```bash
# 1. Add remote origin (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/krishi-sahayak.git

# 2. Push to GitHub
git push -u origin main

# 3. For future updates
git add .
git commit -m "Your commit message"
git push
```

## Important Notes

✅ **What's Included:**
- All source code files
- Documentation (README.md, SETUP.md)
- Configuration files
- Training scripts
- Streamlit pages and modules

❌ **What's Excluded (via .gitignore):**
- Large model files (*.h5, *.pt, *.pth)
- Dataset files (too large for GitHub)
- API keys (for security)
- Temporary files and cache

## Security Checklist

- ✅ API keys removed from config.py
- ✅ .gitignore includes sensitive files
- ✅ Large files excluded
- ✅ No personal information in code

## Next Steps After Upload

1. **Update README**: Add your GitHub username to clone instructions
2. **Add Screenshots**: Upload demo images to showcase the application
3. **Create Documentation**: Add more detailed docs in a `docs/` folder
4. **Set up CI/CD**: Consider GitHub Actions for automated testing
5. **Add Contributors**: If working with a team

## Troubleshooting

### If you get authentication errors:
1. Use GitHub CLI: `gh auth login`
2. Or use personal access token instead of password
3. Or use SSH keys for authentication

### If repository already exists:
```bash
git remote set-url origin https://github.com/YOUR_USERNAME/krishi-sahayak.git
```

---

**Your Krishi Sahayak project is now ready for GitHub! 🚀**