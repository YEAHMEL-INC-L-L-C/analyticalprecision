# analyticalprecision

numbers, emotions, there's no difference

## ad_report.py

Shows what each ad costs per result, cheapest first.

1. In Meta Ads Manager, open the **Ads** tab and choose **Export > Export table data > CSV**.
2. Run it:

```bash
python3 ad_report.py ~/Downloads/my-export.csv
```

It needs only Python 3. The export never leaves your computer, and `.gitignore` keeps CSV files out of this public repo.

## Reading it

| Number | Question it answers |
|---|---|
| **CPM** | What does it cost to be seen 1,000 times? |
| **Link CTR** | Out of 100 views, how many tapped the link? |
| **Cost per link click** | What does one visitor cost? |
| **Cost per purchase** | What does one sale cost? |

**The break-even rule:** a $25 beat has to cost less than $25 in ads to sell, before store fees. If you pay $0.50 per visitor, 1 in 50 visitors must buy just to break even.

Views are cheap and feel good. Judge a sales ad on clicks and purchases.
