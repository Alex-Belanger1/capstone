# Purdue evidence review

For the recorded capstone result, open **November 16 · post-Q3 → AI evidence → Saved capstone review**. The app loads the submitted **Qualify** record and checks its citations. The saved review works offline after installing dependencies.

## New review

Create a key in GenAI Studio under **Settings → Account → API Keys**. Open a new PowerShell window and paste all four lines below. When PowerShell prompts for the key, paste it and press Enter. Input is hidden, and the key is available to the app for that session. [Purdue API instructions](https://docs.rcac.purdue.edu/services/genai/api/)

```powershell
Set-Location 'C:\Users\belan\Documents\AI_Finance_Course_Work\Capstone'
$purdueKey = Read-Host 'Purdue GenAI Studio API key' -AsSecureString
$env:GENAI_API_KEY = [System.Net.NetworkCredential]::new('', $purdueKey).Password
py -3.10 -m streamlit run app.py
```

In **November 16 · post-Q3 → AI evidence**, click **Check available Purdue models** and select a model ID returned for your account. Then click **Request Purdue evidence review**. On an API failure, open the manual option, record the failure, enter the displayed prompt in the Purdue chat interface, and paste the exact response. Record the original interaction time and exposed model. Keep credentials out of chat, source control, and exported evidence.

Read the linked original product table and earnings release, challenge the interpretation, and enter the disposition and your reasoning. Download the evidence JSON and preserve it with the validation record. A passed citation check establishes that the quoted excerpt appears on the evidence card. You decide whether it supports the interpretation and how the committee should use it.
