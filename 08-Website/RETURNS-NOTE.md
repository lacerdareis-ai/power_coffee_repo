# Add the 30-day returns note to the website (5 minutes)

**What it says** (small print, under the Add to cart button):

> **30-day returns.** Unopened bags can be returned within 30 days of delivery. [Return & Refund Policy]

The policy is the one in `07-Project_info/PRODUCT.md`: unopened bags, within 30 days of delivery. It is **not** a money-back guarantee. Leo confirmed this on Dec 14, 2026.

## Steps (no code editing)
1. In Shopify admin, go to **Online Store → Themes → Customize**.
2. At the top, switch the page to **Products → Default product**.
3. In the left panel, under **Product information**, click **Add block → Custom Liquid**.
4. Paste the whole content of `Snippet-Returns-Note.liquid`.
5. Drag the block so it sits right under **Buy buttons**. Click **Save**.
6. Do the same on the `/pages/betterday` landing page, if it has its own template: Customize → Pages → betterday.

## Check before saving
- Go to **Settings → Policies → Return and refund policy**. It must say the same thing: unopened bags within 30 days of delivery. The note links to that page. If the policy page is empty, the link goes to Shopify's default `/policies/refund-policy`.
- Search the theme and product description for "money-back", "money back", "risk-free" and "guarantee", and remove them. `07-Project_info/WEBSITE.md` noted a "money-back guarantee" mention on the live site.
- If you use `08-Website/Section-Hero.liquid`, its trust badge now says "30-day returns".

## Why it can't be pushed automatically
`website_improvements/publish_to_shopify.py` needs a working `SHOPIFY_ACCESS_TOKEN` on the Mac, and that token is dead (HE-OS Home alert). Once you rotate it, the snippet can be uploaded as `snippets/pc-returns-note.liquid`.
