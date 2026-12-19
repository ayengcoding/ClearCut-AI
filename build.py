"""Builds the static ClearCut AI documentation site (GitHub Pages) from the page bodies below."""
from pathlib import Path

ROOT = Path(__file__).parent
REPO = "https://github.com/ayengcoding/ClearCut-AI"
UPDATED = "December 19, 2026"

NAV = [("index.html", "Overview"), ("features.html", "Features"), ("support.html", "Help"),
       ("privacy.html", "Privacy"), ("terms.html", "Terms")]
MOBILE_NAV = NAV + [("data-safety.html", "Data safety"), ("licenses.html", "Open-source licenses")]


def page(file, title, description, body):
    nav = "".join(
        f'<a class="link" href="{f}"'
        f'{" aria-current=page" if f == file else ""}>{label}</a>' for f, label in NAV)
    mobile = "".join(
        f'<a href="{f}"{" aria-current=page" if f == file else ""}>{label}</a>' for f, label in MOBILE_NAV)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" href="assets/favicon.png">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="top"><div class="wrap nav">
<a class="brand" href="index.html"><img src="assets/icon-512.png" alt="">ClearCut AI</a>
{nav}
<input type="checkbox" id="menu-toggle" class="menu-toggle" aria-hidden="true">
<label for="menu-toggle" class="menu-button" aria-label="Open menu"><span></span><span></span><span></span></label>
<nav class="mobile-menu" aria-label="Menu">{mobile}<a class="cta" href="{REPO}/issues">Report a problem</a></nav>
</div></header>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap">
<a href="privacy.html">Privacy policy</a><a href="terms.html">Terms of use</a><a href="support.html">Help &amp; support</a><a href="licenses.html">Open-source licenses</a><a href="data-safety.html">Data safety</a>
<p>ClearCut AI · offline AI background remover for Android · Last updated {UPDATED}</p>
</div></footer>
</body>
</html>
"""
    (ROOT / file).write_text(html, encoding="utf-8")


page("index.html", "ClearCut AI – Offline AI background remover for Android",
     "Remove image backgrounds on your Android phone with on-device AI. No uploads, no account. Free, with optional Premium.", f"""
<section class="hero">
<div>
<h1>Remove any background.<br>Offline, in seconds.</h1>
<p class="lead">ClearCut AI cuts the subject out of your photo with an AI model that runs on your phone. Your photos never leave your device.</p>
<div class="badges"><span class="badge">100% on-device AI</span><span class="badge">No internet permission</span><span class="badge">No account</span><span class="badge">No ads or tracking</span><span class="badge">Transparent PNG</span></div>
<p class="muted">Android 9 or newer · free, with optional Premium</p>
</div>
<img class="phone" src="assets/screenshots/1-cutout.png" alt="ClearCut AI showing a subject cut out on a transparent checkerboard">
</section>

<h2>What you can do</h2>
<div class="grid">
<div class="card"><h3>Remove backgrounds automatically</h3><p>Pick a photo and the AI finds the main subject and makes everything else transparent.</p></div>
<div class="card"><h3>Compare before and after</h3><p>Drag the slider across the image to check every edge against the original.</p></div>
<div class="card"><h3>Refine the edges</h3><p>Adjust edge hardness, keep more or remove more, feather the outline, and clean up stray bits automatically. Undo and redo any change.</p></div>
<div class="card"><h3>Erase and restore by hand</h3><p>When the AI misses, paint with the Erase or Restore brush. Zoom in with two fingers for fine edges. The original shows faintly underneath so you can see what to bring back.</p></div>
<div class="card"><h3>Smart brush and Magic wand <span class="badge">Premium</span></h3><p>The smart brush only touches colors like the spot where you start, so edges stay clean. The magic wand erases or restores a whole area in one tap.</p></div>
<div class="card"><h3>Effects and blur <span class="badge">Premium</span></h3><p>Add a soft drop shadow or a sticker-style outline, or put the subject in front of a blurred version of the original photo.</p></div>
<div class="card"><h3>Replace the background</h3><p>Choose a solid color, a gradient or one of your own photos. Drag and pinch to place the subject.</p></div>
<div class="card"><h3>Export PNG or JPEG</h3><p>Save a transparent PNG or a JPEG at the resolution you need, straight to your gallery.</p></div>
<div class="card"><h3>Share anywhere</h3><p>Send the result with the standard Android share menu. Your projects stay on the phone so you can come back later.</p></div>
</div>

<h2>Screenshots</h2>
<div class="shots">
<img src="assets/screenshots/2-compare.png" alt="Before and after comparison slider">
<img src="assets/screenshots/3-background.png" alt="Gradient background behind the subject">
<img src="assets/screenshots/5-saved.png" alt="Saved to gallery with transparency check">
</div>

<h2>How it works</h2>
<ol class="steps">
<li><strong>Pick a photo</strong> with the Android Photo Picker. ClearCut AI sees only the photo you choose, never your whole gallery.</li>
<li><strong>The AI runs on your phone.</strong> A U²-Net segmentation model, bundled inside the app, finds the foreground. It uses the phone's GPU when available and falls back to the CPU.</li>
<li><strong>Real transparency.</strong> The mask becomes the image's alpha channel, so a PNG export is truly transparent, not white.</li>
<li><strong>Edit and export.</strong> Add a background, position the subject, and save or share.</li>
</ol>
<p><a href="features.html">See every feature in detail →</a></p>
""")

page("features.html", "Features – ClearCut AI", "Everything ClearCut AI can do.", """
<h1>Features</h1>
<p class="lead">A complete, offline background-removal workflow, from picking a photo to sharing the result.</p>

<h2>Home</h2>
<ul>
<li><strong>Remove Background</strong>: the main action. Opens the photo picker and starts the AI.</li>
<li><strong>Shortcuts</strong>: <em>Cut out</em> (transparent PNG), <em>New background</em> (goes straight to the background editor), <em>Product shot</em> (clean white backdrop) and <em>ID photo</em> (light blue backdrop). Each one runs the same AI removal, then applies its preset.</li>
<li><strong>Recent projects</strong>: every edit is saved on the device and reopens exactly as you left it, even after restarting the phone. Long-press or tap the trash icon to delete a project.</li>
<li><strong>AI status</strong>: shows when the on-device model is ready and whether it runs on the GPU or the CPU.</li>
</ul>

<h2>Photo selection</h2>
<ul>
<li>Uses the system Android Photo Picker, so no storage permission is needed.</li>
<li>Supports JPEG, PNG and WebP (and HEIC/HEIF where the phone supports it).</li>
<li>Very large photos are scaled down to a safe working size while they open (2048 px by default, adjustable from 1024 to 4096 px), so big camera images don't crash the app.</li>
<li>Photo rotation from the camera (EXIF) is respected.</li>
</ul>

<h2>Background removal editor</h2>
<ul>
<li>Live processing indicator with stages: loading model, preparing image, detecting subject, building mask, applying transparency.</li>
<li><strong>Cancel</strong> at any time; <strong>Try again</strong> if something fails.</li>
<li>Transparent checkerboard preview of the result.</li>
<li><strong>Before / After</strong> comparison slider.</li>
<li>Edge controls: <em>Edge hardness</em>, <em>Keep more ↔ Remove more</em> and <em>Feather</em>.</li>
<li><strong>Clean up stray bits:</strong> removes small leftover spots that aren't connected to the main subject.</li>
<li><strong>Brush tab:</strong> <em>Erase</em> or <em>Restore</em> with an adjustable brush size and edge hardness. Pinch with two fingers to zoom and pan; one finger paints. The original photo shows faintly under the result.</li>
<li><strong>Smart brush</strong> (Premium): only affects colors similar to where the stroke starts, with an adjustable color tolerance.</li>
<li><strong>Magic wand</strong> (Premium): tap to erase or restore the whole connected area of similar color.</li>
<li>Brush edits are saved with the project and can be undone, redone or cleared.</li>
<li><strong>Undo, redo and reset.</strong></li>
<li>Shows the processing time, whether the GPU or CPU was used, and the image resolution.</li>
</ul>

<h2>Background editor</h2>
<table>
<tr><th>Option</th><th>Details</th></tr>
<tr><td>None</td><td>Keeps the background transparent.</td></tr>
<tr><td>Color</td><td>15 preset colors plus a custom hue slider.</td></tr>
<tr><td>Gradient</td><td>8 preset gradients with an adjustable angle.</td></tr>
<tr><td>Photo (Premium)</td><td>Any photo from your gallery, cropped to fill the frame.</td></tr>
<tr><td>Blur (Premium)</td><td>Your original photo, blurred, behind the sharp subject, with adjustable strength.</td></tr>
<tr><td>Effects (Premium)</td><td>Soft drop shadow, and an outline in white, black, yellow, blue or red.</td></tr>
</table>
<ul>
<li>Drag to move the subject and pinch to resize it, or use the <em>Subject size</em> slider (20%–300%).</li>
<li><em>Center subject</em> and <em>Reset</em> buttons. Every change can be undone.</li>
</ul>

<h2>Export</h2>
<ul>
<li><strong>PNG with transparency</strong> or <strong>JPEG</strong> (adjustable quality). JPEG can't hold transparency, so a transparent background is filled with white and the app tells you so.</li>
<li>Resolution choices: a long side of 1080 or 720 px for everyone; the original size and 2048 px with Premium.</li>
<li><strong>Save to gallery</strong> in <code>Pictures/ClearCut AI</code>.</li>
<li>A confirmation shows the file name, size and resolution. For PNG files the app measures the saved pixels and shows the share that are truly transparent.</li>
<li><strong>Share</strong> through the Android share menu.</li>
</ul>

<h2>Premium</h2>
<p>Premium is an optional subscription sold through Google Play. It unlocks the smart brush and magic wand, full-resolution export, photo and blurred backgrounds, and shadow and outline effects. Everything else stays free. There is no account: the subscription belongs to the Google account you use in the Play Store, and <em>Restore</em> brings it back on a new phone. Prices are shown in the app before you subscribe, and you can cancel anytime in Google Play.</p>

<h2>Settings</h2>
<ul>
<li>GPU acceleration on/off (the app falls back to the CPU automatically).</li>
<li>Maximum working resolution.</li>
<li>Default export format.</li>
<li>AI model information, license and a one-tap <strong>integrity check</strong> (SHA-256) of the bundled model.</li>
<li>Delete all projects.</li>
</ul>

<h2>Technical details</h2>
<table>
<tr><th>Item</th><th>Value</th></tr>
<tr><td>AI model</td><td>U²-Net salient object segmentation, FP16 LiteRT conversion (88 MB, bundled)</td></tr>
<tr><td>Model license</td><td>Apache License 2.0</td></tr>
<tr><td>Inference runtime</td><td>Google LiteRT (on-device), GPU with CPU fallback</td></tr>
<tr><td>Speed</td><td>About 1 second per photo on a mid-range phone GPU, about 5 seconds on the CPU</td></tr>
<tr><td>Android version</td><td>Android 9 (API 28) or newer</td></tr>
<tr><td>Permissions</td><td>None on Android 10+. On Android 9 only, storage write access to save to the gallery.</td></tr>
</table>

<h2>Known limitations</h2>
<ul>
<li>The model is trained to find the most prominent subject. Photos with several separate subjects or very busy scenes may need edge adjustments.</li>
<li>Very fine details such as individual hair strands come out softer, because the AI mask is computed at 320×320 and then scaled up smoothly.</li>
<li>There is no manual erase/restore brush yet.</li>
</ul>
""")

page("privacy.html", "Privacy Policy – ClearCut AI", "ClearCut AI privacy policy.", f"""
<h1>Privacy Policy</h1>
<p class="small">Effective date: {UPDATED}</p>
<div class="callout"><strong>Summary:</strong> ClearCut AI does not collect, store on any server, sell or share any personal data. Your photos are processed only on your device. The app does not request internet access. If you buy Premium, the payment is handled entirely by Google Play.</div>

<h2>Who we are</h2>
<p>ClearCut AI ("the app") is an Android app that removes image backgrounds using an artificial-intelligence model running on your device. This policy explains how the app handles information. Questions can be raised through the contact options on the <a href="support.html">support page</a>.</p>

<h2>Information the app collects</h2>
<p><strong>None.</strong> The app has no user accounts, no sign-in, no advertising, no analytics and no crash-reporting services. It does not collect your name, email address, location, contacts, device identifiers or usage data.</p>

<h2>Photos you choose</h2>
<ul>
<li>You choose photos with the Android Photo Picker. The app only receives the specific photos you select. It cannot browse your gallery.</li>
<li>All processing, including the AI background removal, happens on your device. Photos are <strong>never uploaded</strong>. The app does not declare the Android internet permission, so it cannot send data over the network.</li>
<li>To let you reopen your work, the app saves projects (a copy of the selected photo, the AI mask, a thumbnail and your edit settings) in its private storage on your device. Other apps cannot read this storage.</li>
<li>Projects are excluded from Android cloud backup and device-to-device transfer.</li>
</ul>

<h2>Premium purchases</h2>
<ul>
<li>Premium is sold through <strong>Google Play Billing</strong>. Google Play shows the price, takes the payment and manages renewals, cancellations and refunds. The developer never receives your payment details, name or email address.</li>
<li>To know whether Premium is active, the app asks the Google Play Store app on your phone. Google Play tells the app which subscriptions are active and gives it a purchase token, which the app uses only to confirm the purchase with Google Play. The app stores a simple "Premium is active" flag on your device so Premium also works offline. Nothing is sent to the developer.</li>
<li>Google handles purchase data under the <a href="https://policies.google.com/privacy">Google Privacy Policy</a> and the Google Play terms.</li>
</ul>

<h2>Saving and sharing</h2>
<ul>
<li>When you tap <em>Save to gallery</em>, the edited image is saved to your device's shared Pictures folder (<code>Pictures/ClearCut AI</code>), where your other apps can see it, as with any saved photo.</li>
<li>When you tap <em>Share</em>, Android's share menu opens and the image goes only to the app you choose. That app's privacy policy then applies.</li>
</ul>

<h2>Permissions</h2>
<ul>
<li><strong>Android 10 and newer:</strong> the app requests no runtime permissions.</li>
<li><strong>Google Play billing</strong> (<code>com.android.vending.BILLING</code>): lets the app talk to the Google Play Store app on your phone to show prices and process Premium purchases. It is not internet access and needs no approval from you.</li>
<li><strong>Android 9:</strong> the app requests storage write permission only to save exported images to your gallery.</li>
</ul>

<h2>Third-party components</h2>
<p>The app includes open-source software (see <a href="licenses.html">licenses</a>), including Google's LiteRT inference runtime, the U²-Net AI model and the Google Play Billing Library. LiteRT and the AI model run entirely on your device; the billing library only communicates with the Google Play Store app for purchases. Some Google libraries are included indirectly by LiteRT, but the app removes their network and background-service permissions and does not use them. No third party receives data from the app.</p>

<h2>Data retention and deletion</h2>
<p>Projects stay on your device until you delete them. You can delete a single project from the home screen, delete all projects in <em>Settings → Delete all projects</em>, or uninstall the app, which removes all app data. Images you saved to your gallery are managed in your gallery app.</p>

<h2>Children</h2>
<p>The app doesn't collect personal information from anyone, including children under 13.</p>

<h2>Security</h2>
<p>Because data never leaves your device, your projects are protected by Android's app sandbox and your device's own security (screen lock and encryption).</p>

<h2>Changes to this policy</h2>
<p>If this policy changes, the updated version will be posted on this page with a new effective date. The history of changes is available in the <a href="{REPO}/commits/main/privacy.html">public repository</a>.</p>

<h2>Contact</h2>
<p>For privacy questions, open an issue at <a href="{REPO}/issues">{REPO}/issues</a>, or use the contact email shown on the app's Google Play listing.</p>
""")

page("terms.html", "Terms of Use – ClearCut AI", "ClearCut AI terms of use.", f"""
<h1>Terms of Use</h1>
<p class="small">Effective date: {UPDATED}</p>
<p>By installing or using ClearCut AI ("the app") you agree to these terms.</p>

<h2>1. License to use</h2>
<p>You may install and use the app on devices you own or control, for personal or commercial purposes. The app is free to download; Premium features require a subscription (see 1a).</p>

<h2>1a. Premium subscription</h2>
<p>Some features are available only with ClearCut AI Premium, an optional auto-renewing subscription sold through Google Play. The price and billing period are shown in the app and by Google Play before you buy. Payment is charged to your Google Play account. The subscription renews automatically at the end of each period unless you cancel it in Google Play (Play Store → Payments &amp; subscriptions → Subscriptions) before it renews; after cancelling you keep Premium until the end of the period you paid for. Free trials, if offered, turn into paid subscriptions unless cancelled before they end. Refunds are handled by Google Play under its refund policies. Features included in Premium may change over time; the free features listed on the <a href="features.html">features page</a> stay free.</p>

<h2>2. Your content</h2>
<p>You keep all rights to the photos you edit and the images you export. You are responsible for having the right to use and edit the photos you choose, and for how you use the results. Don't use the app to create content that is illegal or that infringes the rights of others.</p>

<h2>3. AI results</h2>
<p>Background removal is performed automatically by an AI model. Results depend on the photo and may be imperfect. Check exported images before using them for important purposes.</p>

<h2>4. Open-source components</h2>
<p>The app includes open-source software and an AI model distributed under their own licenses, listed on the <a href="licenses.html">licenses page</a>. Those licenses govern those components.</p>

<h2>5. No warranty</h2>
<p>The app is provided "as is", without warranties of any kind, express or implied, including merchantability, fitness for a particular purpose and non-infringement.</p>

<h2>6. Limitation of liability</h2>
<p>To the maximum extent permitted by law, the developer is not liable for any indirect, incidental or consequential damages, or for any loss of data, arising from the use of the app. Keep copies of important photos.</p>

<h2>7. Changes</h2>
<p>These terms may be updated. The current version is always available on this page.</p>

<h2>8. Contact</h2>
<p>See the <a href="support.html">support page</a>.</p>
""")

page("support.html", "Help & Support – ClearCut AI", "Help, FAQ and troubleshooting for ClearCut AI.", f"""
<h1>Help &amp; Support</h1>

<h2>Getting started</h2>
<ol class="steps">
<li>Tap <strong>Remove Background</strong> on the home screen and pick a photo.</li>
<li>Wait a moment while the AI works. You can cancel at any time.</li>
<li>Use <strong>Before / After</strong> to check the edges, and the sliders to refine them.</li>
<li>Tap <strong>Background</strong> to add a color, gradient or photo, or tap <strong>Export</strong>.</li>
<li>Choose PNG (transparent) or JPEG, pick a size, then <strong>Save to gallery</strong> or <strong>Share</strong>.</li>
</ol>

<h2>Frequently asked questions</h2>
<h3>Does the app upload my photos?</h3>
<p>No. The AI runs on your phone and the app has no internet permission. See the <a href="privacy.html">privacy policy</a>.</p>
<h3>Does it work offline?</h3>
<p>Yes, completely. The AI model is built into the app.</p>
<h3>Why is my JPEG not transparent?</h3>
<p>The JPEG format can't store transparency. Choose <strong>PNG</strong> on the export screen to keep the background transparent.</p>
<h3>Where are my exported images?</h3>
<p>In your gallery, in the album <code>Pictures/ClearCut AI</code>.</p>
<h3>Some of the subject was removed, or some background was kept.</h3>
<p>Use <em>Keep more ↔ Remove more</em> to shift the cut, <em>Edge hardness</em> for crisper or softer edges, and <em>Feather</em> to smooth the outline. Turn on <em>Clean up stray bits</em> to remove leftover spots. For anything else, open the <strong>Brush</strong> tab: <em>Restore</em> paints missing parts back and <em>Erase</em> removes what's left over. Pinch to zoom for fine edges. With Premium, the smart brush and magic wand make this faster.</p>
<h3>How do I get Premium back on a new phone?</h3>
<p>Sign in to the Play Store with the same Google account, open ClearCut AI, go to <em>Settings → Premium</em> and tap <em>Restore</em>. No ClearCut account is needed.</p>
<h3>How do I cancel Premium?</h3>
<p>In the Play Store app, tap your profile picture → <em>Payments &amp; subscriptions</em> → <em>Subscriptions</em> → ClearCut AI → <em>Cancel</em>. You can also tap <em>Manage</em> on the Premium screen in the app. You keep Premium until the end of the period you paid for.</p>
<h3>Processing is slow.</h3>
<p>Check that <em>GPU acceleration</em> is on in Settings. On phones without a supported GPU the app uses the CPU, which takes a few seconds per photo. The first removal after opening the app also prepares the model.</p>
<h3>The app says there isn't enough memory.</h3>
<p>Lower <em>Max working resolution</em> in Settings (for example to 1024) and try again.</p>
<h3>How do I delete my data?</h3>
<p>Delete projects from the home screen or in <em>Settings → Delete all projects</em>. Uninstalling the app removes all of its data.</p>

<h2>Contact</h2>
<p>Report a problem or suggest a feature: <a href="{REPO}/issues">open an issue on GitHub</a>. Please include your phone model, Android version and app version (shown in Settings). Don't attach private photos.</p>
""")

page("licenses.html", "Open-source licenses – ClearCut AI", "Open-source software used in ClearCut AI.", """
<h1>Open-source licenses</h1>
<p class="lead">ClearCut AI is built with the following open-source software. Thank you to their authors.</p>
<table>
<tr><th>Component</th><th>Use</th><th>License</th></tr>
<tr><td><a href="https://github.com/xuebinqin/U-2-Net">U²-Net</a> by Xuebin Qin et al.</td><td>AI segmentation model (weights)</td><td>Apache License 2.0</td></tr>
<tr><td><a href="https://huggingface.co/litert-community/U-2-Net">litert-community/U-2-Net</a></td><td>LiteRT FP16 conversion of the model</td><td>Apache License 2.0</td></tr>
<tr><td><a href="https://ai.google.dev/edge/litert">Google LiteRT</a></td><td>On-device inference runtime (CPU/GPU)</td><td>Apache License 2.0</td></tr>
<tr><td>Android Jetpack: Compose, Material 3, Activity, Lifecycle, Core</td><td>User interface and app framework</td><td>Apache License 2.0</td></tr>
<tr><td>Kotlin and kotlinx.coroutines</td><td>Programming language and background processing</td><td>Apache License 2.0</td></tr>
</table>
<p>U²-Net reference: Qin, X., Zhang, Z., Huang, C., Dehghan, M., Zaiane, O. R. and Jagersand, M. "U²-Net: Going deeper with nested U-structure for salient object detection." <em>Pattern Recognition</em> 106 (2020).</p>
<p>The full Apache License 2.0 text is available at <a href="https://www.apache.org/licenses/LICENSE-2.0">apache.org/licenses/LICENSE-2.0</a>. A copy of the model's license is also bundled inside the app.</p>
<h2>Image credits</h2>
<p>The cat photo in the screenshots on this site is <a href="https://commons.wikimedia.org/wiki/File:Cat_(Unsplash)_(2017;_cropped_2023).jpg">"Cat (Unsplash)"</a> by Marko Blažević, dedicated to the public domain (CC0) and hosted on Wikimedia Commons.</p>
""")

page("data-safety.html", "Data safety – ClearCut AI", "How ClearCut AI answers the Google Play Data safety form.", """
<h1>Data safety</h1>
<p class="lead">This is how ClearCut AI answers Google Play's Data safety form, with the reason for each answer.</p>
<table>
<tr><th>Question</th><th>Answer</th><th>Why</th></tr>
<tr><td>Does your app collect or share any of the required user data types?</td><td><strong>No</strong></td><td>Photos are processed on the device only. The app has no internet permission, no analytics, no ads and no accounts. Under Google Play's definitions, data processed only on the device is not "collected". Premium purchases go through Google Play Billing: Google Play handles the payment, and the app only checks on the device whether a subscription is active. No purchase data is sent to the developer.</td></tr>
<tr><td>Is all user data encrypted in transit?</td><td>Not applicable</td><td>No data is transmitted.</td></tr>
<tr><td>Do you provide a way for users to request that their data be deleted?</td><td>Not applicable (no data collected)</td><td>Local projects can be deleted in the app or by uninstalling.</td></tr>
</table>
<h2>Permissions</h2>
<table>
<tr><th>Permission</th><th>Android versions</th><th>Purpose</th></tr>
<tr><td>WRITE_EXTERNAL_STORAGE</td><td>Android 9 only (maxSdkVersion 28)</td><td>Save exported images to the gallery. Not requested on Android 10+.</td></tr>
<tr><td>com.android.vending.BILLING</td><td>All</td><td>Google Play Billing for the optional Premium subscription. Talks only to the Play Store app on the phone.</td></tr>
</table>
<p>The app does not request internet, location, camera, contacts, microphone or photo-library read permissions. Photos are selected with the Android Photo Picker, which needs no permission.</p>
""")

print("built", sorted(p.name for p in ROOT.glob("*.html")))
