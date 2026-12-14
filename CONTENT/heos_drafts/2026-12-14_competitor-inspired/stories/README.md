# Stories: ideas 1 and 2

## APPROVAL
- [ ] APPROVED

> HE-OS draft. Nothing auto-publishes from here.

The 4 ad images rebuilt as Instagram Stories (1080x1920):
- **Safe zones:** all text and the button sit between y=285 and y=1248. That keeps them out of the top 14% and bottom 35%, where Instagram's own buttons cover the screen (same rule as `make_story.py`).
- **Seal:** each Story has the Illuminate Labs seal on a cream plate at top=285, as required on every Story.
- **No QR or link sticker:** the Graph API can't add link stickers, so each Story says "Link in bio" instead.

| Folder | Frames | Idea |
|---|---|---|
| `dec15_2026/` (Tue) | story1 "175mg. Printed on the label." → story2 "A real morning dose, certified." | 1 |
| `dec17_2026/` (Thu) | story1 "Keep your coffee. Upgrade the scoop." → story2 "Two coffees, not four." | 2 |

**To post:** tick APPROVED, then copy the `story1.jpg` and `story2.jpg` files into that day's folder in `CONTENT/daily_content/dec2026_content/`. `publisher.py` posts `story1`, `story2`, ... as a multi-story sequence.

If you want a tappable link, add the sticker by hand in the Instagram app. Don't use `instagrapi_story.py`: it breaks Meta's rules and puts the account at risk.

The same warning as `../ad_images/README.md` applies: the small text on the side of the pouch in these images is AI-invented. It shows unsupported claims like "Burn Protein" and "Keto", so swap in a real pouch photo or retouch it before posting.
