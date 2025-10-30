
# Create README.md file with setup instructions
readme_content = """# Bunty Sharma - Election Manifesto Portfolio

A professional, responsive portfolio website showcasing the election manifesto for the position of General Secretary, Student Affairs.

## 🌟 Features

- **Responsive Design**: Works seamlessly on mobile, tablet, and desktop devices
- **Professional Theme**: Clean, modern, and aesthetic design
- **Two-Page Structure**:
  - Landing page with profile image and navigation buttons
  - Detailed manifesto page with all plans and initiatives
- **Smooth Animations**: Enhanced user experience with transitions
- **Easy to Deploy**: Ready for GitHub Pages deployment

## 📁 Project Structure

```
bunty-manifesto/
├── index.html          # Home/Landing page
├── manifesto.html      # Manifesto details page
├── styles.css          # All styling and responsive design
├── profile.jpg         # Your profile image (add this)
└── README.md           # This file
```

## 🚀 Setup Instructions

### Option 1: Quick Setup in VS Code

1. **Create a new folder** on your computer (e.g., `bunty-manifesto`)

2. **Open the folder in VS Code**:
   - Open VS Code
   - Go to File → Open Folder
   - Select the folder you created

3. **Create the files**:
   - Create `index.html` and paste the home page code
   - Create `manifesto.html` and paste the manifesto page code
   - Create `styles.css` and paste the CSS code
   - Create `README.md` and paste this file

4. **Add your profile image**:
   - Save your profile photo as `profile.jpg` in the same folder
   - Make sure it's named exactly `profile.jpg`

5. **Update Instagram link**:
   - Open `index.html` in VS Code
   - Find the line: `<a href="https://instagram.com/your_instagram" target="_blank"...`
   - Replace `your_instagram` with your actual Instagram username

## 📤 Pushing to GitHub

### Method 1: Using VS Code (Recommended for Beginners)

1. **Install Git** (if not already installed):
   - Download from: https://git-scm.com/downloads
   - Install with default settings

2. **Initialize Git Repository**:
   - Open VS Code terminal (Ctrl + ` or View → Terminal)
   - Run these commands one by one:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Manifesto website"
   ```

3. **Create GitHub Repository**:
   - Go to https://github.com
   - Click the "+" icon → "New repository"
   - Name it: `bunty-manifesto` (or any name you prefer)
   - **Don't** initialize with README (we already have one)
   - Click "Create repository"

4. **Connect and Push**:
   - GitHub will show you commands. Run these in VS Code terminal:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/bunty-manifesto.git
   git branch -M main
   git push -u origin main
   ```
   - Replace `YOUR_USERNAME` with your GitHub username

### Method 2: Using GitHub Desktop (Easiest)

1. **Download GitHub Desktop**: https://desktop.github.com/

2. **Open GitHub Desktop**:
   - File → Add Local Repository
   - Choose your `bunty-manifesto` folder
   - Click "Create Repository" if prompted

3. **Commit Changes**:
   - You'll see all your files listed
   - Add a commit message: "Initial commit"
   - Click "Commit to main"

4. **Publish to GitHub**:
   - Click "Publish repository"
   - Uncheck "Keep this code private" if you want it public
   - Click "Publish Repository"

## 🌐 Deploy to GitHub Pages

1. **Go to your repository** on GitHub

2. **Navigate to Settings**:
   - Click "Settings" tab
   - Click "Pages" in the left sidebar

3. **Configure GitHub Pages**:
   - Under "Source", select "main" branch
   - Click "Save"

4. **Wait a few minutes**, then visit:
   ```
   https://YOUR_USERNAME.github.io/bunty-manifesto/
   ```

5. **Share this link** with anyone!

## 🎨 Customization

### Change Colors:
Open `styles.css` and modify the colors in the `:root` section at the top.

### Change Text:
Edit the HTML files directly to update any text content.

### Change Fonts:
Replace the font-family in `styles.css` with your preferred fonts.

## 📱 Test Responsiveness

1. **Open in Browser**:
   - Right-click `index.html`
   - Select "Open with Live Server" (if you have the extension)
   - Or just double-click to open in default browser

2. **Test Mobile View**:
   - Press F12 (Developer Tools)
   - Click the device icon (Toggle device toolbar)
   - Test different screen sizes

## 🔧 Troubleshooting

**Image not showing?**
- Make sure the image is named exactly `profile.jpg`
- Check that it's in the same folder as `index.html`

**Buttons not working?**
- For Instagram: Update the URL in `index.html`
- For Manifesto: Both pages should be in the same folder

**GitHub Pages not working?**
- Wait 5-10 minutes after enabling Pages
- Check that the repository is public
- Verify the branch is set to "main"

## 📞 Contact

- **Phone**: +91 91167 50096
- **Email**: buntyjpr001@gmail.com

---

Made with ❤️ for student elections
"""

# Save README file
with open('README.md', 'w', encoding='utf-8') as f:
    f.write(readme_content)

print("README.md created successfully!")
print("\n" + "="*60)
print("ALL FILES CREATED SUCCESSFULLY!")
print("="*60)
print("\nYour project files are ready:")
print("✓ index.html")
print("✓ manifesto.html") 
print("✓ styles.css")
print("✓ README.md")
print("\n📝 Next steps:")
print("1. Download all these files")
print("2. Add your profile image as 'profile.jpg'")
print("3. Follow the README instructions to push to GitHub")
