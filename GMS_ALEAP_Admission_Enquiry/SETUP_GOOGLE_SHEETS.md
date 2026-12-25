# Google Sheets setup — Gowtham Model Schools Admission Enquiry

## What the app does
- Shows a standalone admission enquiry page for Gowtham Model Schools.
- Branch defaults to **ALEAP**.
- Collects Parent Name, Phone Number, Email ID, Branch, Admission for (Classes), and Comment.
- Validates required fields and phone number.
- Appends each valid enquiry as a new row in Google Sheets with an India-time timestamp.

## 1. Create a Google Sheet
1. Create a new spreadsheet in Google Sheets, e.g. `GMS ALEAP Admission Leads`.
2. Copy the spreadsheet ID from its URL. It is the part between `/d/` and `/edit`.
3. You may create a tab called `Admission Leads`. If it does not exist, the app creates it and adds the header row.

## 2. Create a Google service account
1. Open https://console.cloud.google.com/
2. Create or select a Google Cloud project.
3. Under APIs & Services → Library, enable **Google Sheets API** and **Google Drive API**.
4. Go to IAM & Admin → Service Accounts → Create Service Account.
5. Open the service account → Keys → Add Key → Create new key → JSON.
6. Download the JSON key. Keep it private; do not commit it to GitHub or share it publicly.
7. Open the JSON file and copy its fields into `.streamlit/secrets.toml` using `.streamlit/secrets.toml.example` as a guide.

## 3. Give the service account access to your spreadsheet
1. In the service account JSON, copy the `client_email` value.
2. Open your Google Sheet and click Share.
3. Share the sheet with that service-account email and give it **Editor** access.
4. Copy the spreadsheet ID into `spreadsheet_id` in `.streamlit/secrets.toml`.

## 4. Configure local secrets
1. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.
2. Replace every `YOUR_...` placeholder with the matching value from your service account JSON.
3. Replace `spreadsheet_id` with your spreadsheet ID.
4. Do not upload `.streamlit/secrets.toml` to GitHub. `.gitignore` excludes it.

## 5. Install and run (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## 6. Deploy on Streamlit Community Cloud
1. Push `app.py`, `requirements.txt`, `.streamlit/config.toml`, and other non-secret project files to a private or public GitHub repository.
2. Deploy the repository at https://share.streamlit.io/
3. In the app dashboard, open Advanced settings → Secrets.
4. Paste the contents of `.streamlit/secrets.toml` into the Secrets field.
5. Save and reboot the app.

## Spreadsheet columns
Submitted At | Parent Name | Phone Number | Email ID | Branch | Admission for (Class) | Comment | Consent

## Customization
- `BRANCHES` is near the top of `app.py`. It currently contains only `ALEAP` because that is the branch specified for this enquiry page. Add other branch names only after confirming them.
- `CLASSES` is also near the top and can be adjusted to match the school's exact class list.
- The form's default branch is the first item in `BRANCHES`, so ALEAP remains preselected.
- Change the academic-year label in the hero if the school confirms a different admission year.

## Important privacy and operational notes
- This project is a starter implementation, not an official school website or a verified school-authorised system.
- Use it only with the school's permission and ensure parents are told how their enquiry data will be used.
- Restrict Google Sheet sharing to authorised admissions staff. Avoid making the sheet public.
- For production, consider a dedicated school-owned Google Cloud project, a service account key rotation plan, spam protection, and a privacy notice / retention policy.
- Do not collect student-sensitive information in the comment field. Keep the form limited to the enquiry details requested.
