# Three Trees Medical — complete website source

This is a standalone static website exported from the current published Three Trees Medical project. It retains the six pages, styling, original image files and both logo assets. The decorative hero curve is absent, and breadcrumbs have been removed from the five subpages. The downloadable copy is independent of the hosted ChatGPT Site.

## 1. Open the website

1. Extract the ZIP (on Windows, right-click it and choose **Extract All**).
2. Open the extracted `three-trees-medical` folder in Visual Studio Code via **File > Open Folder**.
3. Open `dist/index.html` in your web browser. All local pages use relative links. No framework, npm install, account, or database is necessary.

For a development server with automatic or easy refresh, use a VS Code local static-server extension such as Live Server, or use Python 3:

```powershell
cd dist
python -m http.server 8000
```

On Windows, if `python` isn't recognised, try `py -m http.server 8000`. Open http://localhost:8000/ in your browser. Stop the server with Ctrl+C. The server is recommended for normal development and testing.

## 2. Files and folders

```text
three-trees-medical/
  README.md
  dist/
    index.html       Home
    services.html    Our services
    on-site.html     Tests and dispensary
    centre.html      Other services in the centre
    team.html        Interactive team directory
    contact.html     Contact details
    style.css        Shared styling and responsive layouts
    script.js        Mobile menu, filtering, profiles and enquiry links
    assets/          Local photos, both logos, web fonts and font licence
  src/
    build.py        Generates all six HTML pages from shared templates
    content.py      Contact details, services, providers and staff data
```

## 3. Editing

- Text and practice contact information: update the `CONTACT`, `SERVICES`, `ONSITE`, `PROVIDERS` and `TEAM` records in `src/content.py`; use the existing fields as guides.
- Shared header, footer, navigation, page structure and homepage copy: edit `src/build.py`.
- Colours, dimensions, backgrounds, buttons, responsive settings and hover effects: edit `dist/style.css`. Later rules in the file can override earlier rules.
- Interactive behaviour: edit `dist/script.js`.
- Photos and logos: place replacements in `dist/assets/` and update the relevant filenames and alternative text.
- After changing Python source, run `python src/build.py` (or `py src/build.py` on Windows) from the project root. Python 3 and its built-in standard library are sufficient. This regenerates the HTML files, not the CSS, JavaScript or images. If you prefer editing HTML directly, you can skip the generator; note that rebuilding later overwrites any direct HTML changes.

The original logo is `dist/assets/three-trees-medical-logo.webp`. The active transparent version is `dist/assets/three-trees-medical-logo-transparent.png` (the CSS provides the light-coloured footer treatment).

## 4. Publish on your own hosting

This website can be hosted on any static web hosting service or traditional web server. Upload the **contents of dist/** to the host's public document root (often called `public_html` or `www`), keeping `assets/` and all filenames in place. Set the default entry page to `index.html`. If using a Git-connected static host, choose `dist` as the publish/output directory; there is no build command required because the HTML is already generated.

Use the hosting provider's domain settings to connect your own domain and enable HTTPS. Hosting instructions and configuration differ by provider. Do not upload the Python source to the public directory. You do not need the original ChatGPT Sites project or any of its deployment credentials.

## 5. Before launch

- Replace all placeholder staff photos, names and bios with client-approved content, and replace unconfirmed contact information with verified details.
- Confirm service descriptions, provider links, opening hours if added, and publication permissions for assets.
- Review the final medical content and website on desktop and mobile, including the contact page and phone/email links.
- The site is informational; it does not accept bookings, send contact-form messages, store patient data or implement a backend. Service links pass a selected enquiry subject to the contact page.
- The font license is included in `dist/assets/font-license.txt`.
