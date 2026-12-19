# Google Play store listing: ClearCut AI

Copy-ready text and answers for the Play Console. Character limits are Google Play's.

## Main store listing

**App name** (30 max)

```
ClearCut AI
```

**Short description** (80 max)

```
Remove photo backgrounds offline with on-device AI. Private, fast, no sign-up.
```

**Full description** (4000 max)

```
ClearCut AI removes the background from your photos in seconds, right on your phone. The AI runs on your device, so your pictures are never uploaded anywhere.

PRIVATE BY DESIGN
• Works completely offline. The app does not even have internet permission.
• No account, no ads, no tracking, no analytics.
• Uses the Android Photo Picker, so the app only sees the photo you choose.

POWERFUL CUT-OUTS
• One tap removes the background with the U²-Net AI model.
• Runs on your phone's GPU for speed, with an automatic CPU fallback.
• Fine-tune the edge: hardness, keep more or remove more, feather, and clean up stray bits.
• Erase and Restore brushes fix anything the AI missed. Pinch to zoom for fine edges.
• Compare before and after with a slider.
• Undo, redo and reset any change.

NEW BACKGROUNDS
• Solid colors and gradients with adjustable angle.
• Drag to move and pinch to resize the subject.

PREMIUM (OPTIONAL SUBSCRIPTION)
• Smart brush that only touches similar colors, and a one-tap Magic wand.
• Full-resolution export.
• Your own photo or a blurred original as the background.
• Soft drop shadow and sticker-style outline effects.
• No account needed. Restore on a new phone with your Google Play account. Cancel anytime in Google Play.

EXPORT AND SHARE
• Save a transparent PNG with real transparency, checked after saving.
• Or save a JPEG with your chosen background.
• 1080 px or 720 px, or full resolution with Premium.
• Share straight to any app.
• Recent projects are kept on your phone so you can come back later.

Great for product photos, profile pictures, stickers, school projects and social posts.

ClearCut AI uses open-source software, including Google LiteRT and the U²-Net model (Apache License 2.0).
```

## Graphics

| Asset | Requirement | File |
|---|---|---|
| App icon | 512 × 512 PNG, 32-bit | `play-store/play-icon-512.png` |
| Feature graphic | 1024 × 500 PNG or JPEG | `play-store/feature-graphic-1024x500.png` |
| Phone screenshots | 2 to 8, 16:9 or 9:16 up to 2:1, 320 to 3840 px | `play-store/1-cutout.png` … `play-store/5-saved.png` (1080 × 2160) |

## Categorization

- **App or game:** App
- **Category:** Photography
- **Tags:** Photo editor, Background remover
- **Free or paid:** Free
- **Contains ads:** No
- **In-app purchases:** Yes (Premium subscription through Google Play Billing)

## Store settings, contact details

- **Email:** required by Google Play. Use a support address you are happy to show publicly.
- **Website:** https://cleancutai.ayengcoding.com/
- **Privacy policy URL:** https://cleancutai.ayengcoding.com/privacy.html

## App content answers

| Section | Answer |
|---|---|
| Privacy policy | https://cleancutai.ayengcoding.com/privacy.html |
| Ads | No, the app does not contain ads |
| App access | All functionality is available without special access (no login) |
| Content rating (IARC questionnaire) | Category: Utility, productivity, communication or other. Answer **No** to violence, sexual content, language, controlled substances, gambling, user-generated content sharing, location sharing and purchases. Expected rating: Everyone / PEGI 3 |
| Target audience | 13–15, 16–17 and 18+ (do not select under 13, which adds the Families policy requirements) |
| News app | No |
| COVID-19 contact tracing | No |
| Data safety | No data collected, no data shared (see https://cleancutai.ayengcoding.com/data-safety.html). Premium payments are handled by Google Play and nothing is sent to you. If you prefer to be extra cautious, you may declare "Purchase history: collected, not shared, for app functionality" instead. |
| Government app | No |
| Financial features | None |
| Health | None |

## Premium subscription setup (Play Console → Monetize with Play → Products → Subscriptions)

The app looks for this exact product. Create it before testing purchases.

| Field | Value |
|---|---|
| Product ID | `clearcut_premium` |
| Name | ClearCut AI Premium |
| Base plan 1 | ID `monthly`, auto-renewing, billing period 1 month, suggested price US$2.99 |
| Base plan 2 | ID `yearly`, auto-renewing, billing period 1 year, suggested price US$14.99 |
| Optional offer | A free trial (for example 3 days) on the yearly plan, for new customers |

Then activate both base plans. Purchases can only be tested from a build installed from a Play testing track (internal testing is fine), with your account added as a license tester (Settings → License testing).

## Release notes for version 1.1.0

```
New: Erase and Restore brushes to fix any cut-out by hand, with pinch to zoom.
New: "Clean up stray bits" removes leftover spots automatically.
New Premium: Smart brush, Magic wand, full-resolution export, photo and blurred backgrounds, shadow and outline effects.
```
