# Modern Homemade Bakers — Streamlit Landing Page

A responsive Streamlit landing page starter for **Modern Homemade Bakers**.

## Included
- `app.py` — complete Streamlit landing page
- `requirements.txt` — Python dependencies
- `images/` — illustrative cake image assets
- `README.md` — setup and deployment guide

## Run locally
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Before deploying
Open `app.py` and update:
- `WHATSAPP_NUMBER` — digits only, include country code (example format: `91XXXXXXXXXX`)
- `PHONE_DISPLAY`
- `INSTAGRAM_URL`
- Business location if needed

Replace the illustrative files in `images/` with your own cake photographs. Keep the same filenames or update the references in `app.py`.

## Deploy with GitHub + Streamlit Community Cloud
1. Extract this ZIP.
2. Create a new GitHub repository.
3. Upload `app.py`, `requirements.txt`, `README.md`, and the `images/` folder.
4. Push/commit the files to the repository.
5. Open https://share.streamlit.io/ and sign in with GitHub.
6. Choose **New app**, select your repository and branch, and set the main file path to `app.py`.
7. Deploy.

Streamlit Community Cloud installs packages from `requirements.txt` automatically.
