# Putting this on your profile

About 15 minutes, all in the browser. Nothing here costs money.

## 1. Push the files (Windows, D drive)

1. Save `RamMallela-profile.zip` and `setup-profile.ps1` to `D:\`.
2. Open **PowerShell** and run:

   ```powershell
   powershell -ExecutionPolicy Bypass -File D:\setup-profile.ps1
   ```

The script checks Git is installed, clones your profile repo to `D:\RamMallela`, unzips the files into it, and pushes. The first push may open a browser window to sign in to GitHub.

If you'd rather type it yourself, the script does this:

```powershell
git clone https://github.com/RamMallela/RamMallela.git D:\RamMallela
Expand-Archive -Path D:\RamMallela-profile.zip -DestinationPath D:\RamMallela -Force
cd D:\RamMallela
git add -A
git commit -m "Interactive profile: retrieval demo, issue bot, live stats"
git push
```

## 2. Turn on the website

Repo Settings, then Pages. Under "Build and deployment" pick **Deploy from a branch**, branch **main**, folder **/docs**, and save. In a minute or two the site is live at https://rammallela.github.io/RamMallela/

## 3. Let the Actions write to the repo

Repo Settings, then Actions, then General. Under "Workflow permissions" choose **Read and write permissions** and save. (The stats card and snake commit their images back to the repo; the issue bot needs to comment.)

## 4. Run the two image workflows once

Go to the **Actions** tab. Open "Contribution snake" and press **Run workflow**, then do the same for "Refresh stats card". After that they run every morning on their own. Until the snake runs once, its image shows as broken on your profile.

## 5. Try the issue bot

Open a new issue on the profile repo titled `ask: where have you worked?`. Within about a minute the bot comments and closes it. Make sure Issues are turned on under Settings, then General, then Features.

## Changing what it says

Everything the site and bot know lives in `docs/corpus.json`. Each passage has a section, a title and some text. Edit, push, done. If you add a section name, add it to the `order` list near the bottom of `docs/index.html` so it sorts where you want.

To preview the site on your own computer: `cd D:\RamMallela\docs`, then `python -m http.server 8000`, and open http://localhost:8000. (Opening `index.html` directly won't load the passages.)
