# Builds the privacy policy website into docs/. Edit the text here, then run: python build.py
from pathlib import Path
from html import escape

EMAIL = 'manueljoe@gmail.com'
PUBLISHER = 'OpenPaper Labs'
UPDATED = '27 December 2026'
OUT = Path(__file__).parent / 'docs'

def p(*t): return ''.join(f'<p>{x}</p>' for x in t)
def ul(*t): return '<ul>' + ''.join(f'<li>{x}</li>' for x in t) + '</ul>'

NO_TRACKING = 'The app has no accounts, adverts, analytics or tracking. We run no server that receives your data.'
BACKUP = 'If backup is turned on in Android, {} may be copied to your Google account under Google\'s terms.'
OFFLINE = 'The app works on your computer. It does not send your data to us or to anyone else.'

APPS = []
DATES = {'bolimoli': '2 January 2027'}

def app(slug, name, platform, summary, sections):
    APPS.append((slug, name, platform, summary, sections))

app('openpaper', 'OpenPaper', 'Android and web', 'Practice question papers, written and marked by an AI service you choose.', [
 ('In short', p(NO_TRACKING, 'What you send to an AI service goes there directly from your device.')),
 ('What stays on your device', ul("Your AI service key, kept in the device's or browser's protected storage.",
   'Your settings, papers, answers, uploaded pages and scores. The app does not encrypt these, so anyone who uses the same device or browser profile can see them.')
   + p(BACKUP.format('your settings, papers and scores') + ' Saved keys and uploaded answer files are left out of that cloud backup.')),
 ('What is sent to the AI service you choose', p('To write and mark papers, the app sends your key, your paper request, the questions, your written answers and any photos or PDFs you upload for marking. The service handles them under its own terms and privacy policy, and some free plans may use them to improve their models. Do not include names, roll numbers or other personal details.',
   'Services you can choose include Google, Anthropic, OpenAI, Groq, OpenRouter, Mistral, Cohere, DeepSeek, xAI, Together AI, Fireworks AI, Cerebras, NVIDIA and Cloudflare.')),
 ('Purchases', p('The Android app lets you generate 5 papers free. A one-time purchase then unlocks unlimited paper generation. It is not a subscription.', "Google Play takes the payment under Google's terms. We never receive your card or bank details. As the seller, we can see order information that Google provides, such as an order number, the date, the price and the country, which we use for accounts, refunds and support.", 'The app keeps on your device how many free papers you have used and whether you have bought the unlock, and asks Google Play about your purchase when it starts.')),
 ('Camera and files', p('The camera or a file is used only when you choose to add an answer page or import a file.')),
 ('Website', p('The OpenPaper website sets no cookies. The company hosting it may keep ordinary server logs, such as your IP address and the time of a visit.')),
 ('Deleting your data', p('Delete papers in History and remove a saved key in Settings. Uninstalling the app, or clearing the website\'s data in your browser, removes what is stored there. A purchase stays with your Google account and can be restored after reinstalling. A copy in your Android backup is managed in your Google account. For data already sent to an AI service, contact that service.')),
 ('Children', p('AI services set their own age limits. If you are under 18, ask a parent or teacher to set up the key and to agree to your using the app.')),
])

app('bolimoli', 'BoliMoli', 'Android', 'Children learn letters, sounds and reading aloud in Indian languages.', [
 ('In short', p(NO_TRACKING, 'The app itself has no permission to use the internet. The speech recognition service on your device may send a child\'s voice online, as described under "Microphone and voice".')),
 ('What stays on the device', p('The name or nickname typed for each learner, the picture chosen, stars, finished activities, streak, learning time, daily goal and language choices are stored on the device, as are any goals and rewards a parent types in and the app settings. A nickname is enough.',
   'Text typed or pasted into "Read your own text" is saved only if it is kept on My Shelf, described below. The app reads the clipboard only when the paste button is pressed.',
   BACKUP.format('the stored information') + ' Voice recordings are left out of that cloud backup and of transfers to a new phone.')),
 ('Microphone and voice', p('The app asks to use the microphone so that a learner can read or say a letter or word and be checked. It listens only during those activities, and while someone makes a recording described below.',
   'For many single letters the app first compares the sound itself on the device. For words and sentences, and when that check does not apply, it uses the speech recognition service built into the phone or tablet.',
   'On phones that can run it, a parent can download a language. Speech in that language is then checked on the device and is not sent anywhere.',
   'Without a downloaded language, if the device\'s speech service cannot work offline for that language, it may send the audio to its provider, such as Google or the device maker, under that provider\'s privacy policy (for Google, <a href="https://policies.google.com/privacy">policies.google.com/privacy</a>).',
   'Speech checking does not save voice recordings.')),
 ('Voice recordings', p('The app saves a voice recording only when someone chooses to make one in the parent dashboard: a short family cheer, which is played after a lesson, or a reading keepsake, which is a recording of a child reading (one for each learner).',
   'Recordings are kept on the device. We never receive them. A keepsake leaves the device only when a grown-up answers a sum and then chooses where to send it.')),
 ('Photos of pages', p('"Read your own text" can read the words in a photo of a printed page. The photo is taken with the device\'s camera app, or a picture is chosen with the Android photo picker, so the app has no access to the rest of the photos.',
   'The words are recognised on the device. The photo is not sent to us or to anyone else. The app deletes the photo it took once the page has been read, and does not copy or delete a picture that you choose.')),
 ('My Shelf', p('A page read from a photo is saved on My Shelf, and typed or pasted text can be saved there too, so that it can be read again. Only the words are kept, with the name and the class or chapter you give them, separately for each learner.',
   'My Shelf is stored on the device and is included in the Android backup described above. Avoid keeping text that contains personal details.')),
 ('Purchases', p('Some features need BoliMoli Plus, bought through Google Play as a subscription or a one-time purchase. A grown-up answers a sum before prices are shown.',
   "Google Play takes the payment under Google's terms. We never receive your card or bank details. As the seller, we can see order information that Google provides, such as an order number, the date, the price and the country, which we use for accounts, refunds and support.",
   'The app keeps on the device whether Plus has been bought, when that was last confirmed and whether the free page and the free photo have been used. It asks Google Play about purchases when it is opened.')),
 ('Other services on the device', p('Words are read aloud by the text-to-speech engine on the device, which has its own privacy policy. Downloads for speech and for reading photos are delivered by Google Play, under Google\'s terms. Speech downloads can be deleted in the parent dashboard.')),
 ('Sharing', p('"Share report" lets a parent send a short progress report with the learner\'s name, streak, letters learned, completion and minutes. The parent sees it first and chooses where to send it. The app chosen then handles it.',
   'A parent can also share a reading keepsake: the recording, with a picture card showing the learner\'s name and the date. Worksheets and certificates, which may show the learner\'s name, can be printed or shared. The app or print service chosen then handles them.')),
 ('Children', p('The app is made for children to use with a parent or teacher. It asks for no contact details and shows no adverts. Parents can refuse or withdraw the microphone permission in Android settings; a learner can then use the "I said it!" button instead.')),
 ('Deleting data', p('In the app, a recorded cheer or keepsake can be deleted by itself. Pages on My Shelf can be deleted one by one. Removing a learner profile also deletes that learner\'s keepsake and shelf, and "Delete all data" removes profiles, progress, shelves and all recordings. You can also uninstall the app or clear its storage in Android settings. Copies already shared are not deleted. A purchase stays with your Google account, where a subscription can also be cancelled. A copy in your Android backup is managed in your Google account.')),
])

app('lavender-life', 'Lavender Life', 'Android', 'A study and daily life planner for students.', [
 ('In short', p(NO_TRACKING, 'The app has no permission to use the internet.')),
 ('What stays on your device', p('Everything you enter: subjects, chapters and questions; exams and marks; tasks, timetable and reminders; projects and the photos you add to them; diary and other entries; hair-care notes; badges and settings.', BACKUP.format('this information'))),
 ('Permissions', ul('Notifications and alarms, to show your reminders on time, including after the device restarts.', 'Background audio, to keep playing ambient sounds.')),
 ('Export and import', p('You can export your data to a file and import it again. The file goes where you choose to save it. Anyone you give it to can read it.')),
 ('Deleting data', p('Delete items in the app, or uninstall it or clear its storage in Android settings. Delete exported files and Android backups separately.')),
 ('Children', p('The app collects nothing from its users, so nothing about a child reaches us.')),
])

app('openarranger', 'OpenArranger', 'Windows, Android tablet and VST3 plugin', 'A software arranger keyboard that plays style files and follows your chords.', [
 ('In short', p(NO_TRACKING)),
 ('What stays on your device', p('Your settings, styles, songs, projects and recordings are stored on your computer or tablet. Exported and shared files go where you choose.', BACKUP.format("the app's data"))),
 ('Permissions on Android', ul('Microphone: only for audio tracks in recording mode, asked for when you arm one.',
   'Bluetooth: only to find and connect Bluetooth MIDI devices. Android 11 and earlier call this a location permission; the app does not determine your location.',
   'Local network and notifications: for control by a paired computer, and to keep playing while it is connected.')),
 ('Assistant control', p('A computer on your local network can control the app after you pair it with a code shown on the device. The connection is encrypted and does not pass through us. If the program on that computer uses an online AI service, what it reads from the app may be sent to that service under its terms.')),
 ('Deleting data', p('Delete projects and recordings from your Music folder or in the app. On Windows, settings are in %LOCALAPPDATA%\\OpenArranger. On Android, uninstalling removes app settings; files in your Music folder remain until you delete them.')),
])

def offline(slug, name, platform, summary, extra=''):
    app(slug, name, platform, summary, [
     ('In short', p(NO_TRACKING, OFFLINE)),
     ('What stays on your computer', p('The files you open, create and export, and any settings the app saves.')),
     ('Deleting data', p('Delete the files and remove the app from your computer.' + extra)),
    ])
offline('chord-arranger', 'Chord Arranger', 'Windows', 'Create, arrange and export chord-based music.')
offline('chordbot-windows', 'Chordbot Windows', 'Windows', 'Create, edit and play chord progressions with MIDI.')
offline('psr-style-player', 'PSR Style Player', 'Desktop', 'Play, analyse and export keyboard style files.')

app('gmail-whatsapp-actions', 'Gmail to WhatsApp Action Items', 'Runs on your own computer', 'Finds action items in your unread email and sends them to you on WhatsApp.', [
 ('In short', p('You run this tool yourself with your own Google, Anthropic and messaging accounts. We receive none of your email or other data.')),
 ('Google account access', p('With your permission the tool uses the Gmail modify scope. It reads unread messages and labels the ones it has handled.')),
 ('Where data goes', ul("Email text is sent to Anthropic's Claude service to find action items.", 'The action items are sent through the WhatsApp provider you configure, such as Twilio or MessageBird.') + p('Each of these handles data under its own privacy policy. We do not sell Gmail data or use it for advertising or to train models.')),
 ('What is stored', p('Your sign-in token and service keys are kept in files on your computer. The tool writes progress messages to its console. Protect these files and any saved logs.')),
 ('Stopping and deleting', p('Stop the tool, delete its token and configuration files, and remove its access at <a href="https://myaccount.google.com/permissions">myaccount.google.com/permissions</a>.')),
])

def business(slug, name, summary, processed, extra=()):
    app(slug, name, 'Runs in your Databricks workspace', summary, [
     ('In short', p("The application is installed and run in your organisation's own environment. It does not send your data to us. Your organisation decides what it processes and is responsible for it.")),
     ('What it processes', p(processed)),
     *extra,
     ('Access, retention and deletion', p("Data is stored in your organisation's Databricks workspace and database, under your organisation's access controls and retention rules. To see, correct or delete your data, ask your organisation's administrator.")),
     ('Support', p('If you send us logs, screenshots or files when asking for help, we use them only to answer you. Remove personal data first.')),
    ])
business('mapwright', 'Mapwright', 'Governed source-to-target data mappings for Databricks.',
 'Mappings, work orders and approvals; catalogue names, columns, keys, comments and tags; the names or email addresses of signed-in users in audit records. Data checks store counts and hashed keys, not row values.')
business('enbrex-finops', 'Enbrex FinOps', 'Cost analysis for organisations running Databricks.',
 'Usage and billing records, compute information, query history, user names or email addresses, settings and an optional licence key. By default query text is kept only as a fingerprint and a masked snippet.')
business('sales-compensation', 'Sales Compensation', 'Calculates sales commission from deals, plans and quotas.',
 'Names and roles of staff, deals, plans, quotas, commission and pay, approvals and audit records.',
 [('Optional AI features', p("The built-in assistant is off until an administrator accepts it. It then sends questions, earlier messages and results, which can include pay and names the user may see, to the model provider your organisation chooses. If your organisation allows outside AI clients to connect, data they request reaches that client's provider."))])

CSS = '''body{font:16px/1.6 system-ui,Segoe UI,Arial,sans-serif;max-width:44rem;margin:0 auto;padding:2rem 1.25rem;color:#1d2126;background:#fff}
h1{font-size:1.8rem;line-height:1.25;margin:.5rem 0}h2{font-size:1.15rem;margin-top:2rem}a{color:#1a5fb4}
.muted{color:#5b636d}.apps{list-style:none;padding:0}.apps li{padding:.9rem 0;border-bottom:1px solid #d8dde3}
footer{margin-top:3rem;font-size:.9rem}
header{border-bottom:2px solid #1a5fb4;padding-bottom:.6rem;margin-bottom:1.5rem}
.brand{font-size:1.35rem;font-weight:700;text-decoration:none}
@media(prefers-color-scheme:dark){body{color:#e4e7eb;background:#15181c}a{color:#8ab8ff}header{border-color:#8ab8ff}.muted{color:#9aa3ad}.apps li{border-color:#333a42}}
'''

def page(title, body, up=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}{'' if PUBLISHER in title else ' | ' + PUBLISHER}</title>
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<header><a class="brand" href="{up}index.html">{PUBLISHER}</a></header>
<main>
{body}
</main>
<footer class="muted">&copy; 2026 {PUBLISHER} &middot; <a href="mailto:{EMAIL}">{EMAIL}</a></footer>
</body>
</html>
'''

OUT.mkdir(exist_ok=True)
(OUT / 'style.css').write_text(CSS, encoding='utf-8')
items = ''.join(f'<li><a href="{s}/index.html">{escape(n)}</a> <span class="muted">({escape(pl)})</span><br>{escape(sm)}</li>' for s, n, pl, sm, _ in APPS)
(OUT / 'index.html').write_text(page('Privacy policies | ' + PUBLISHER, f'<h1>Privacy policies</h1><p>Choose an app.</p><ul class="apps">{items}</ul>'), encoding='utf-8')
for slug, name, platform, summary, sections in APPS:
    contact = p(f'We will post any change on this page with a new date. Questions or requests: <a href="mailto:{EMAIL}">{EMAIL}</a>. If you write to us, we use your address and message only to reply.')
    body = (f'<p><a href="../index.html">All apps</a></p><h1>{escape(name)} privacy policy</h1>'
            f'<p class="muted">{escape(platform)} &middot; {PUBLISHER} &middot; Last updated {DATES.get(slug, UPDATED)}</p><p>{escape(summary)}</p>'
            + ''.join(f'<h2>{h}</h2>{b}' for h, b in sections + [('Changes and contact', contact)]))
    (OUT / slug).mkdir(exist_ok=True)
    (OUT / slug / 'index.html').write_text(page(f'{escape(name)} privacy policy', body, '../'), encoding='utf-8')
print(len(APPS), 'app pages written to', OUT)
