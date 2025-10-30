
# Create a comprehensive step-by-step guide document
guide_content = """# COMPLETE STEP-BY-STEP GUIDE
## Setting Up Your Manifesto Website on GitHub

---

## PART 1: PREPARING YOUR FILES IN VS CODE

### Step 1: Install Required Software

1. **Install Visual Studio Code (VS Code)**
   - Go to: https://code.visualstudio.com/
   - Download and install for your operating system
   - Open VS Code after installation

2. **Install Git**
   - Go to: https://git-scm.com/downloads
   - Download and install for your operating system
   - Keep all default settings during installation
   - Restart your computer after installation

### Step 2: Create Your Project Folder

1. Create a new folder on your Desktop called `bunty-manifesto`
2. Open VS Code
3. Click: **File → Open Folder**
4. Select the `bunty-manifesto` folder you just created
5. Click **Select Folder**

### Step 3: Create the Files

**METHOD A: Copy from the files I created**
1. Download the 4 files I created:
   - index.html
   - manifesto.html
   - styles.css
   - README.md

2. Copy all these files into your `bunty-manifesto` folder

**METHOD B: Create manually in VS Code**
1. In VS Code, click **File → New File**
2. Copy the content of `index.html`
3. Save as `index.html` (Ctrl+S or Cmd+S)
4. Repeat for `manifesto.html`, `styles.css`, and `README.md`

### Step 4: Add Your Profile Image

1. Save your profile photo in the `bunty-manifesto` folder
2. **Important**: Rename it to exactly `profile.jpg` (lowercase)
3. If your image is PNG, you can either:
   - Convert it to JPG, OR
   - Change `profile.jpg` to `profile.png` in `index.html` (line with `<img src=`)

### Step 5: Update Instagram Link

1. Open `index.html` in VS Code
2. Find this line (around line 22):
   ```html
   <a href="https://instagram.com/your_instagram" target="_blank"...
   ```
3. Replace `your_instagram` with your actual Instagram username
4. Save the file (Ctrl+S or Cmd+S)

---

## PART 2: TESTING LOCALLY

### Step 1: Test in Browser

1. In VS Code, right-click on `index.html`
2. Select **"Reveal in File Explorer"** (Windows) or **"Reveal in Finder"** (Mac)
3. Double-click `index.html` to open in your default browser
4. Test both buttons:
   - "View Manifesto" should open the manifesto page
   - "Instagram" should open your Instagram profile

### Step 2: Test Responsiveness (Optional)

1. With the website open in browser, press **F12** (Developer Tools)
2. Click the **device icon** (looks like a phone/tablet) at the top left
3. Try different device sizes from the dropdown menu
4. Make sure everything looks good on mobile and desktop

---

## PART 3: PUSHING TO GITHUB

### Method A: Using VS Code Terminal (Recommended)

#### Step 1: Open Terminal in VS Code
1. In VS Code, press **Ctrl+`** (backtick) or go to **View → Terminal**
2. Make sure you're in the project folder (you should see the path to `bunty-manifesto`)

#### Step 2: Initialize Git Repository
Type these commands one by one (press Enter after each):

```bash
git init
```
This creates a new Git repository.

```bash
git add .
```
This stages all your files.

```bash
git commit -m "Initial commit: Add manifesto website"
```
This commits your files with a message.

#### Step 3: Create GitHub Repository
1. Open your browser and go to: https://github.com
2. Log in to your GitHub account (or create one if you don't have it)
3. Click the **"+"** icon in the top right
4. Select **"New repository"**
5. Repository settings:
   - **Repository name**: `bunty-manifesto` (or any name you want)
   - **Description**: "My election manifesto website"
   - **Public** (so it can be deployed to GitHub Pages)
   - **Don't** check "Initialize with README" (we already have one)
6. Click **"Create repository"**

#### Step 4: Connect Local Repository to GitHub
1. After creating the repository, GitHub will show you commands
2. Copy the commands under **"push an existing repository from the command line"**
3. They should look like this (but with YOUR username):

```bash
git remote add origin https://github.com/YOUR_USERNAME/bunty-manifesto.git
git branch -M main
git push -u origin main
```

4. Paste and run these commands in VS Code terminal
5. Enter your GitHub username and password when prompted
   - **Note**: For password, you might need a Personal Access Token (see below)

#### Step 5: Create Personal Access Token (if needed)
If GitHub asks for a token instead of password:
1. Go to: https://github.com/settings/tokens
2. Click **"Generate new token"** → **"Generate new token (classic)"**
3. Give it a name: "VS Code Access"
4. Select expiration: 90 days (or longer)
5. Check the box for **"repo"** (full control of private repositories)
6. Scroll down and click **"Generate token"**
7. **Copy the token** (you won't see it again!)
8. Use this token as your password when pushing to GitHub

---

### Method B: Using GitHub Desktop (Easier)

#### Step 1: Install GitHub Desktop
1. Go to: https://desktop.github.com/
2. Download and install
3. Open GitHub Desktop
4. Sign in with your GitHub account

#### Step 2: Add Your Repository
1. Click **File → Add Local Repository**
2. Click **Choose...** and select your `bunty-manifesto` folder
3. Click **Add Repository**
4. If it says "not a Git repository", click **"Create a Repository"**

#### Step 3: Commit Your Changes
1. You'll see all your files in the left panel
2. At the bottom left, enter commit message: "Initial commit"
3. Click **"Commit to main"**

#### Step 4: Publish to GitHub
1. Click **"Publish repository"** at the top
2. Choose a name: `bunty-manifesto`
3. **Uncheck** "Keep this code private"
4. Click **"Publish Repository"**

---

## PART 4: DEPLOY TO GITHUB PAGES

### Step 1: Enable GitHub Pages
1. Go to your repository on GitHub: `https://github.com/YOUR_USERNAME/bunty-manifesto`
2. Click the **"Settings"** tab (top of page)
3. Scroll down and click **"Pages"** in the left sidebar
4. Under **"Source"**:
   - Select **"Deploy from a branch"**
   - Branch: Select **"main"**
   - Folder: Select **"/ (root)"**
5. Click **"Save"**

### Step 2: Wait for Deployment
1. GitHub will start building your site (takes 1-5 minutes)
2. Refresh the Settings → Pages page
3. You'll see a message: **"Your site is live at..."**
4. Your website URL will be:
   ```
   https://YOUR_USERNAME.github.io/bunty-manifesto/
   ```

### Step 3: Share Your Link!
1. Copy your GitHub Pages URL
2. Share it with anyone!
3. They can view your manifesto website from anywhere

---

## PART 5: MAKING UPDATES LATER

### Using VS Code Terminal:

1. Make your changes to the files in VS Code
2. Save all files (Ctrl+S)
3. Open terminal and run:
```bash
git add .
git commit -m "Update: describe what you changed"
git push
```
4. Wait a few minutes, and your website will update automatically!

### Using GitHub Desktop:

1. Make your changes to the files
2. Save all files
3. Open GitHub Desktop
4. You'll see your changes listed
5. Enter a commit message (e.g., "Update Instagram link")
6. Click **"Commit to main"**
7. Click **"Push origin"** at the top
8. Website will update in a few minutes!

---

## TROUBLESHOOTING

### Problem: Image not showing
**Solution**: 
- Make sure image is named exactly `profile.jpg` (all lowercase)
- Make sure it's in the same folder as `index.html`
- Try refreshing the page (Ctrl+F5)

### Problem: Git commands not working
**Solution**: 
- Make sure Git is installed: type `git --version` in terminal
- Restart VS Code
- Try GitHub Desktop instead

### Problem: GitHub Pages not working
**Solution**: 
- Wait 5-10 minutes after enabling Pages
- Make sure repository is **Public** (not Private)
- Check that "main" branch is selected in Pages settings
- Clear your browser cache and try again

### Problem: Changes not showing on website
**Solution**: 
- Make sure you pushed to GitHub (check repository on GitHub.com)
- Wait 2-3 minutes for GitHub Pages to rebuild
- Clear browser cache (Ctrl+Shift+Delete)
- Try opening in incognito/private window

### Problem: Instagram button not working
**Solution**: 
- Check that you updated the Instagram URL in `index.html`
- Make sure the URL starts with `https://`
- Test the link directly in a browser first

---

## QUICK REFERENCE

### Folder Structure:
```
bunty-manifesto/
├── index.html          (Home page)
├── manifesto.html      (Manifesto details)
├── styles.css          (All styling)
├── profile.jpg         (Your photo)
├── README.md           (Documentation)
└── .gitignore          (Git settings)
```

### Important Links:
- **Git Download**: https://git-scm.com/downloads
- **VS Code Download**: https://code.visualstudio.com/
- **GitHub Desktop**: https://desktop.github.com/
- **GitHub**: https://github.com
- **Your Repository**: https://github.com/YOUR_USERNAME/bunty-manifesto
- **Your Website**: https://YOUR_USERNAME.github.io/bunty-manifesto/

### Common Git Commands:
```bash
git init                    # Initialize repository
git add .                   # Stage all files
git commit -m "message"     # Commit with message
git push                    # Push to GitHub
git status                  # Check status
git log                     # View commit history
```

---

## NEED HELP?

If you get stuck:
1. Check the error message carefully
2. Google the exact error message
3. Check GitHub's documentation: https://docs.github.com
4. Ask on GitHub Community: https://github.community/
5. Check Stack Overflow: https://stackoverflow.com

---

**Good luck with your election! 🎉**
"""

# Save the guide
with open('SETUP_GUIDE.md', 'w', encoding='utf-8') as f:
    f.write(guide_content)

print("✓ Complete setup guide created: SETUP_GUIDE.md")
print("\nAll files are now ready!")
print("\n" + "="*60)
print("COMPLETE FILE LIST:")
print("="*60)
print("1. index.html - Home page")
print("2. manifesto.html - Manifesto page")
print("3. styles.css - Styling")
print("4. README.md - Project documentation")
print("5. .gitignore - Git configuration")
print("6. SETUP_GUIDE.md - Complete step-by-step instructions")
print("\n📌 Don't forget to add your profile.jpg image!")
