# Deploying SuperKart with GitHub Codespaces (free)

This runs the Flask backend and the Streamlit frontend as two Docker containers inside a free
GitHub Codespace. No Hugging Face account or PRO subscription needed.

## What gets pushed to GitHub
- `backend_files/`  (Flask `app.py`, `requirements.txt`, `Dockerfile`, `superkart_model.joblib`)
- `frontend_files/` (Streamlit `app.py`, `requirements.txt`, `Dockerfile`)
- `docker-compose.yml`
- `.gitignore`

(The `superkart_model.joblib` is ~53 MB, which is fine for GitHub, well under the 100 MB per-file limit.)

## Steps
1. Create a new GitHub repository (public is fine) and push these files to it:
   ```bash
   git init
   git add backend_files frontend_files docker-compose.yml .gitignore
   git commit -m "SuperKart deployment"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<your-repo>.git
   git push -u origin main
   ```
2. On the repo page, click **Code -> Codespaces -> Create codespace on main**.
3. In the Codespace terminal, build and start both containers:
   ```bash
   docker compose up --build
   ```
   Wait until you see the Flask server start on port 7860 and Streamlit come up.
4. Open the **Ports** tab (next to the terminal). You will see ports **7860** and **8501**.
   - Right-click port **7860** -> **Port Visibility** -> **Public**. Copy its forwarded URL
     (looks like `https://<name>-7860.app.github.dev`).
   - Open port **8501** in the browser to use the Streamlit app.
5. In the notebook, set `MODEL_ROOT_URL` to the port-7860 forwarded URL (no trailing slash),
   then run the last two inference cells to capture the live online and batch responses.
6. Paste both forwarded URLs into the notebook's deployment section, then re-export the HTML.

## Quick check from a terminal (optional)
```bash
curl -X POST "<your-7860-url>/v1/predict" -H "Content-Type: application/json" -d "{\"Product_Weight\":12.66,\"Product_Allocated_Area\":0.027,\"Product_MRP\":117.08,\"Store_Age_Years\":16,\"Product_Sugar_Content\":\"Low Sugar\",\"Product_Id_char\":\"FD\",\"Product_Type_Category\":\"Non Perishables\",\"Store_Size\":\"Medium\",\"Store_Location_City_Type\":\"Tier 2\",\"Store_Type\":\"Supermarket Type2\"}"
```
You should get back a JSON prediction.
