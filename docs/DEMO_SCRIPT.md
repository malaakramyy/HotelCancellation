# Demo script (about 2 minutes) - record your screen with the live app open

Tip: Windows `Win + G` (Game Bar) or OBS; on a phone, the built-in screen recorder. Say the lines in your own words.

1. **Intro (10 s)** - "This is the Hotel Cancellation Risk Manager. A revenue manager enters a booking and gets the cancellation risk, the reasons, and a suggested action."
2. **Default booking (20 s)** - Show the sidebar form and the three cards: risk score, risk level, expected revenue at risk. Read the suggested action.
3. **Why this score (25 s)** - Show the red/green chart. "Red bars raise the risk, green bars lower it, compared with a typical booking."
4. **Change the input (25 s)** - Set Deposit type to *Non Refund* and Lead time to 300. Show the risk jumping up. Mention that Non Refund is a quirk of this dataset.
5. **What-if Lab tab (15 s)** - Show risk vs lead time and risk by deposit type.
6. **Invalid input (15 s)** - Set Adults to 0 -> friendly error instead of a crash. Set the daily rate above 300 -> the capping warning.
7. **Model Insights tab (20 s)** - Test metrics, default vs tuned table, permutation and SHAP importance. Close with the warning: "decision support, not for refusing guests."

Then upload the video (Drive / YouTube Unlisted) and paste the link in `README.md` and in the LMS submission.
