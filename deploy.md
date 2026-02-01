# Deployment Guide for XBot (GitHub Actions)

This agent runs automatically every hour using **GitHub Actions**, which is free and requires no server.

## Prerequisites
1.  A **GitHub Account**.
2.  Your API Keys (Gemini & X).

## 1. Upload to GitHub
1.  Create a **new public repository** on [GitHub](https://github.com/new) (e.g., named `xbot`).
2.  Push your code to this repository. You can do this via VS Code source control or terminal:
    ```powershell
    git init
    git add .
    git commit -m "Initial commit of XBot"
    git branch -M main
    # Replace URL with your actual repo URL
    git remote add origin https://github.com/YOUR_USERNAME/xbot.git
    git push -u origin main
    ```

## 2. Configure Secrets (Important!)
To enable the bot to tweet, you must securely save your API keys in GitHub.

1.  Go to your repository on GitHub.
2.  Click **Settings** (top right tab).
3.  On the left menu, scroll down to **Secrets and variables** > **Actions**.
4.  Click **New repository secret** (green button).
5.  Add each of the following secrets (names must match exactly):

| Name | Value |
| :--- | :--- |
| `GEMINI_API_KEY` | Your Gemini API Key (`AIza...`) |
| `X_CONSUMER_KEY` | Your X Consumer Key |
| `X_CONSUMER_SECRET` | Your X Consumer Secret |
| `X_ACCESS_TOKEN` | Your X Access Token |
| `X_ACCESS_TOKEN_SECRET` | Your X Access Token Secret |

## 3. Verify It Works
1.  Go to the **Actions** tab in your repository.
2.  You should see a workflow listing (e.g., "XBot Hourly Run").
3.  You can manually trigger it to test: Click "XBot Hourly Run" on the left -> "Run workflow" (button on the right).
4.  Wait for it to turn green. Click on it to see the logs if you want.

## 4. Local Testing (Optional)
To test locally on your machine without posting real tweets:
```powershell
# Set DRY_RUN to true to simulate
$env:DRY_RUN="True"; $env:GEMINI_API_KEY="YOUR_KEY"; python main.py
```
