from pathlib import Path
from html import escape as h
from urllib.parse import quote
from content import CONTACT, SERVICES, ONSITE, PROVIDERS, TEAM


D = Path(__file__).resolve().parents[1]/'dist'
PAGES = [
    ('index.html', 'Home'),
    ('services.html', 'Our services'),
    ('on-site.html', 'Tests & dispensary'),
    ('centre.html', 'In the centre'),
    ('team.html', 'Our team'),
    ('contact.html', 'Contact')
]


def link(path, label, cls='btn btn-dark'):
    return f'<a href="{path}" class="{cls}">{h(label)}</a>'


def brand():
    return '''
    <a href="index.html" class="brand brand-artwork" aria-label="Three Trees Medical, home">
      <img
        src="assets/three-trees-medical-logo-transparent.png"
        alt="Three Trees Medical — Caring today. For a healthier tomorrow."
        width="1774"
        height="887">
    </a>
    '''


def nav(page):
    links = []
    for path, name in PAGES:
        if path=='contact.html':
            continue
        classes = []
        if path==page:
            classes.append('current')
        attributes = (' aria-current="page"' if path==page else '')+(' class="'+' '.join(classes)+'"' if classes else '')
        links.append(f'<a href="{path}"{attributes}>{h(name)}</a>')
    return '\n'.join(links)


def contact_value(key):
    val = CONTACT[key]
    if not val:
        return '<span class="pending">To be confirmed</span>' if key!='email' else '<span class="pending">New email details coming soon</span>'
    if key in ('phone','cell'):
        return f'<a href="tel:{h("".join(c for c in val if c.isdigit() or c=="+"))}">{h(val)}</a>'
    if key=='email':
        return f'<a href="mailto:{h(val)}">{h(val)}</a>'
    return h(val)


def contact_grid():
    fields = [
        ('address', 'Address'),
        ('phone', 'Telephone'),
        ('cell', 'Alternative cell'),
        ('email', 'Email'),
    ]
    rows = [
        f'  <div><dt>{label}</dt><dd>{contact_value(key)}</dd></div>'
        for key, label in fields
    ]
    return '\n'.join(['<dl class="contact-grid">', *rows, '</dl>'])


def page(name, title, desc, body):
    current = ' aria-current="page"' if name=='contact.html' else ''
    topcontact = f'<a href="contact.html" class="btn btn-lime header-contact-link"{current}>Contact</a>'
    out = f'''
    <!DOCTYPE html>
    <html lang="en-ZA">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <meta name="description" content="{h(desc)}">
        <title>
          {h(title)} | Three Trees Medical
        </title>
        <link rel="stylesheet" href="style.css">
        <script src="script.js" defer></script>
      </head>
      <body>
        <a class="skip" href="#main">Skip to main content</a>
        <header class="site-header">
          <div class="header-inner shell">
            {brand()}
            <div class="header-actions">
              {topcontact}
              <button class="menu-toggle" aria-expanded="false" aria-controls="primary-nav" type="button">Menu 
                <span aria-hidden="true">☰</span>
              </button>
            </div>
          </div>
          <nav class="primary-nav" id="primary-nav" aria-label="Main navigation">
            <div class="shell nav-inner">
              {nav(name)}
            </div>
          </nav>
        </header>
        <main id="main">
          {body}
        </main>
        <footer class="footer">
          <div class="shell footer-main">
            <div>
              {brand()}
              <p>Contact the medical centre for appointment and service enquiries.</p>
            </div>
            <div class="footer-contact">
              <div class="footer-contact-info">
                <h3>Contact us</h3>
                <p>
                  <strong>Telephone:</strong> {contact_value('phone')}
                </p>
                <p>
                  <strong>Address:</strong> {contact_value('address')}
                </p>
              </div>
              {link('contact.html','Contact details','btn btn-lime footer-contact-link')}
            </div>
          </div>
          <nav class="shell footer-nav" aria-label="Footer navigation">
            {nav(name)}
          </nav>
          <div class="shell footer-bottom">
            <span>Three Trees Medical</span>
            <span>Photography is illustrative.</span>
          </div>
        </footer>
      </body>
    </html>
    '''
    (D/name).write_text(out,encoding='utf-8')


def intro(label, title, desc):
    return f'''
    <section class="shell page-intro">
      <h1>
        {h(title)}
      </h1>
      <p>
        {h(desc)}
      </p>
    </section>
    '''


def contact_cta(title='Questions or ready to make an appointment?', desc='Contact reception to ask about availability, fees and how to arrange your visit.'):
    return f'''
    <section class="shell">
      <div class="cta">
        <div>
          <h2>
            {h(title)}
          </h2>
          <p>
            {h(desc)}
          </p>
        </div>
        {link("contact.html","View contact details","btn btn-lime")}
      </div>
    </section>
    '''


def img(file, alt, eager=False):
    return f'<img src="assets/{file}" alt="{h(alt)}" '+('fetchpriority="high"' if eager else 'loading="lazy"')+'>'


def care_card(s, contactlabel="Contact about this service"):
    note = '<span class="status-label">Coming soon</span>' if s.get('soon') else ''
    reference = f'<a class="quiet-link" href="{s["reference"]}">General information about ECGs (NHS)</a>' if s.get('reference') else ''
    return f'''
    <article class="care-card" id="{s["id"]}" data-search="{h(s["name"]+" "+s["summary"]+" "+s["detail"])}">
      <div class="care-img">
        {img(s["image"],s["alt"])}{note}
      </div>
      <div class="care-copy">
        <h2>
          {h(s["name"])}
        </h2>
        <p>
          {h(s["summary"])}
        </p>
        <details>
          <summary aria-label="About {h(s['name'])}">About this service</summary>
          <div class="details-body">
            <p>
              {h(s["detail"])}
            </p>
            {reference}
            <a class="text-link" href="contact.html?service={quote(s["name"])}">
              {h("Ask about availability" if s.get("soon") else contactlabel)}
            </a>
          </div>
        </details>
      </div>
    </article>
    '''


home = f'''
<section class="shell home-top">
  <div class="hero">
    <div class="hero-copy">
      <h1>Healthcare for you and your 
        <em>family.</em>
      </h1>
      <p>Welcome to Three Trees Medical. Explore our medical services and find the care and contact information you need.</p>
      <div class="hero-buttons">
        {link('contact.html','Contact details','btn btn-lime')}{link('services.html','View our services','btn btn-outline')}
      </div>
    </div>
    <div class="hero-img">
      {img('hero.webp','Illustration of a doctor talking with a patient in a clinic',True)}
    </div>
  </div>
</section>
<section class="shell quick-contact" aria-labelledby="quick-contact-title">
  <div class="section-heading compact">
    <h2 id="quick-contact-title">Contact details</h2>
    <a class="text-link" href="contact.html">Contact page</a>
  </div>
  {contact_grid()}
</section>
<section class="shell home-directory">
  <div class="section-heading">
    <h2>How can we help you?</h2>
    <p>Choose the section that best matches what you're looking for.</p>
  </div>
  <div class="home-grid">
    <a class="home-card primary-card" href="services.html">
      <div class="home-card-img">
        {img('baby.webp','Illustration of baby clinic care')}
      </div>
      <div>
        <h3>Our services</h3>
        <p>Consultations, baby clinic, women's health, minor procedures and more.</p>
        <span class="card-link">View all services</span>
      </div>
    </a>
    <a class="home-card" href="on-site.html">
      <div class="home-card-img">
        {img('ecg.webp','ECG testing equipment')}
      </div>
      <div>
        <h3>Tests &amp; dispensary</h3>
        <p>ECG, lung function testing and our on-site dispensary.</p>
        <span class="card-link">Explore on-site facilities</span>
      </div>
    </a>
    <a class="home-card" href="centre.html">
      <div class="home-card-img">
        {img('physio.webp','Illustration of physiotherapy care')}
      </div>
      <div>
        <h3>In the centre</h3>
        <p>Find physiotherapy, laboratory, X-ray and dietitian services.</p>
        <span class="card-link">Find other providers</span>
      </div>
    </a>
    <a class="home-card" href="team.html">
      <div class="home-card-img">
        {img('reception.webp','Illustrative medical reception area')}
      </div>
      <div>
        <h3>Our team</h3>
        <p>Get to know the doctors and staff involved in your care.</p>
        <span class="card-link">Meet the team</span>
      </div>
    </a>
  </div>
</section>
{contact_cta('Need help finding the right service?','Reception is the starting point for general enquiries and help arranging your visit.')}
'''


page(
    'index.html',
    'Home',
    'Find medical services, on-site facilities, team and contact details for Three Trees Medical.',
    home
)


service_page = intro(
    'Our services',
    'Our medical services',
    'Browse the services offered at the medical centre. Select “About this service” for more information.'
) + f'''
<section class="shell content-section">
  <div class="service-tools" hidden id="service-tools">
    <label for="service-search">Find a service</label>
    <div class="search-row">
      <input id="service-search" type="search" placeholder="Search, e.g. skin checks">
      <button class="btn btn-light" id="clear-search" type="button">Show all services</button>
    </div>
    <p id="result-status" aria-live="polite"></p>
  </div>
  <div class="care-grid" id="service-grid">
    {''.join(care_card(s) for s in SERVICES)}
  </div>
  <div class="no-results" id="no-results" hidden>
    <h2>No matching services</h2>
    <p>Try a different search, or show all services.</p>
  </div>
  <p class="service-note">Information about each service is general. Please contact the centre about suitability, arrangements and fees.</p>
</section>
{contact_cta()}
'''


page(
    'services.html',
    'Our services',
    'Consultations, baby clinic, vaccinations, well women checks, minor procedures, skin checks, IV vitamin drips, metabolic clinic and upcoming PBM therapy.',
    service_page
)


onsite = intro(
    'Tests & dispensary',
    'Tests and dispensary',
    'The centre offers ECG and lung function testing, as well as an on-site dispensary.'
) + f'''
<section class="shell content-section">
  <div class="care-grid onsite-grid">
    {''.join(care_card(s,'Contact the centre') for s in ONSITE)}
  </div>
</section>
{contact_cta('Arrange a test or ask about the dispensary','Reception can help you find information about appointment requirements and availability.')}
'''


page(
    'on-site.html',
    'Tests and dispensary',
    'ECG, lung function tests and the dispensary at Three Trees Medical.',
    onsite
)


def provider_card(s):
    contacts = ''
    if s['contact']:
        contacts+=f'<p class="provider-contact">Contact: {h(s["contact"])}</p>'
    if s['website']:
        contacts+=link(s['website'],'Visit provider website','btn btn-light')
    if not contacts:
        contacts = '<p class="provider-contact">Direct contact details and website to be confirmed.</p>'
    return f'''
    <article class="provider-card">
      <div class="provider-img">
        {img(s["image"],s["alt"])}
      </div>
      <div class="care-copy">
        <h2>
          {h(s["name"])}
        </h2>
        <p>
          {h(s["summary"])}
        </p>
        {contacts}
        <a href="contact.html?service={quote(s["name"])}" class="text-link">Ask reception about this provider</a>
      </div>
    </article>
    '''


centre = intro(
    'In the centre',
    'Other services in the centre',
    'Find the healthcare providers located within the centre. Direct contact details or website links will be added once confirmed.'
) + f'''
<section class="shell content-section">
  <div class="care-grid provider-grid">
    {''.join(provider_card(s) for s in PROVIDERS)}
  </div>
</section>
{contact_cta('Looking for a particular practitioner?','Contact reception for assistance while the direct practitioner details are being confirmed.')}
'''


page(
    'centre.html',
    'In the centre',
    'Physiotherapy, laboratory, X-ray and dietitian providers located in the centre.',
    centre
)


def team_group(group, index):
    rows = []
    for member in group['members']:
        rows.append(f'''
        <button
          type="button"
          class="staff-option"
          data-name="{h(member["name"])}"
          data-role="{h(member["role"])}"
          data-photo="{h(member["photo"])}"
          data-bio="{h(member["bio"])}"
          data-details="{h(member["details"])}"
          aria-pressed="false"
          aria-controls="team-profile">
          <span class="staff-thumb">
            {img(member["photo"],"")}
          </span>
          <span class="staff-name">
            <strong>
              {h(member["name"])}
            </strong>
            <span>
              {h(member["role"])}
            </span>
          </span>
          <span class="select-label">View profile</span>
        </button>
        ''')
    return f'''
    <details class="team-department" name="staff-departments" id="department-{index}">
      <summary>
        <span>
          <span class="department-name">
            {h(group["title"])}
          </span>
          <span class="department-description">
            {h(group["description"])}
          </span>
        </span>
        <span class="department-toggle" aria-hidden="true"></span>
      </summary>
      <div class="staff-members">
        {"".join(rows)}
        <div class="mobile-profile-slot"></div>
      </div>
    </details>
    '''


team = intro(
    'Our team',
    'Meet our team',
    'Choose a department, then select a team member to see their profile. All names, staff counts, photos and biographies here are illustrative placeholders.'
) + f'''
<section class="shell content-section team-layout">
  <div class="team-visual-slot">
    <article class="team-visual" id="team-profile" aria-label="Selected staff profile">
      <div class="team-photo">
        <img id="profile-photo" src="assets/reception.webp" alt="Illustrative reception space">
      </div>
      <div id="profile-copy" class="profile-copy" aria-live="polite">
        <p class="profile-kicker" id="profile-kicker">Our team</p>
        <h2 id="profile-name">Get to know the team</h2>
        <p class="profile-role" id="profile-role" hidden></p>
        <p id="profile-bio">Open a department and choose a team member to view their profile.</p>
        <p class="profile-details" id="profile-details" hidden></p>
      </div>
    </article>
  </div>
  <div class="team-list" aria-label="Staff departments">
    {"".join(team_group(g,i) for i,g in enumerate(TEAM))}
  </div>
</section>
{contact_cta('Not sure who to speak to?','Start with reception for help directing your enquiry.')}
'''



page(
    'team.html',
    'Our team',
    'Meet the roles of our doctors, practice manager, nurses, reception and dispensary staff.',
    team
)


contact = intro(
    'Contact',
    'Contact the centre',
    'Find the contact details you need to arrange an appointment, ask about a service or plan your visit.'
) + f'''
<section class="shell contact-page">
  <div class="contact-panel">
    <h2>How to reach us</h2>
    {contact_grid()}
    <div id="selected-service" hidden class="selected-service">
      <strong>Selected service:</strong>
      <span id="selected-service-name"></span>
      <p>Mention this service when you contact reception.</p>
      <a href="services.html" class="text-link">Browse medical services</a>
    </div>
    <p class="contact-note">The practice is updating its contact details. Any information marked “To be confirmed” will be added once supplied.</p>
  </div>
  <div class="contact-aside">
    <div class="contact-photo">
      {img('reception.webp','Illustration of a welcoming reception')}
    </div>
    <h2>Before your visit</h2>
    <p>Confirm appointment availability, the location and any preparation requirements with reception.</p>
  </div>
</section>
'''


page(
    'contact.html',
    'Contact',
    'Medical centre address, telephone, alternative cell number and email details.',
    contact
)
