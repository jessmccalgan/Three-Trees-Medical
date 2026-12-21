// Progressive enhancement: navigation and search; all main content works without JavaScript.
const menu = document.querySelector('.menu-toggle');
const nav = document.querySelector('#primary-nav');
if (menu && nav) {
  document.documentElement.classList.add('js');
  menu.addEventListener('click', () => {
    const opened = menu.getAttribute('aria-expanded') === 'true';
    menu.setAttribute('aria-expanded', String(!opened));
    nav.classList.toggle('is-open', !opened);
  });
}

const search = document.querySelector('#service-search');
if (search) {
  const cards = Array.from(document.querySelectorAll('[data-search]'));
  const status = document.querySelector('#result-status');
  const empty = document.querySelector('#no-results');
  const tools = document.querySelector('#service-tools');
  tools.hidden = false;
  const show = () => {
    const query = search.value.trim().toLowerCase();
    let count = 0;
    for (const card of cards) {
      const match = card.dataset.search.toLowerCase().includes(query);
      card.hidden = !match;
      if (match) count++;
    }
    status.textContent = query ? 'Showing ' + count + ' of ' + cards.length + ' services' : 'Showing all ' + cards.length + ' services';
    empty.hidden = count !== 0;
  };
  search.addEventListener('input', show);
  document.querySelector('#clear-search').addEventListener('click', () => {
    search.value = '';
    show();
    search.focus()
  });
  show();
}

// Keep an enquiry's subject visible on the contact page without collecting information.
const selected = document.querySelector('#selected-service');
if (selected) {
  const service = new URLSearchParams(location.search).get('service');
  if (service && service.length < 100) {
    document.querySelector('#selected-service-name').textContent = service;
    selected.hidden = false;
  }
}

// Open an explicitly linked service detail when a visitor follows a deep link.
function showLinked() {
  const id = decodeURIComponent(location.hash.slice(1));
  if (!id) return;
  const card = document.getElementById(id);
  if (card) {
    const details = card.querySelector('details');
    if (details) details.open = true;
  }
}
try {
  showLinked();
  window.addEventListener('hashchange', showLinked)
} catch {
}

// Interactive team directory. Department selection shows its first sample profile.
const teamProfile = document.querySelector('#team-profile');
if (teamProfile) {
  const departments = [...document.querySelectorAll('.team-department')];
  const members = [...document.querySelectorAll('.staff-option')];
  const desktopSlot = document.querySelector('.team-visual-slot');
  const mobile = window.matchMedia('(max-width:760px)');
  const photo = document.querySelector('#profile-photo');
  const kicker = document.querySelector('#profile-kicker');
  const name = document.querySelector('#profile-name');
  const role = document.querySelector('#profile-role');
  const bio = document.querySelector('#profile-bio');
  const details = document.querySelector('#profile-details');
  let active = null;

  function placeProfile() {
    const group = active?.closest('.team-department');
    const slot = mobile.matches && group?.open ? group.querySelector('.mobile-profile-slot') : desktopSlot;
    if (teamProfile.parentElement !== slot) slot.appendChild(teamProfile);
  }

  function displayMember(button) {
    active = button;
    members.forEach(member => {
      member.setAttribute('aria-pressed', String(member === button));
      member.querySelector('.select-label').textContent = member === button ? 'Selected' : 'View profile';
    });
    photo.src = 'assets/' + button.dataset.photo;
    photo.alt = 'Illustrative portrait for the example profile of ' + button.dataset.name;
    kicker.textContent = 'Placeholder profile';
    name.textContent = button.dataset.name;
    role.textContent = button.dataset.role;
    role.hidden = false;
    bio.textContent = button.dataset.bio;
    details.textContent = button.dataset.details;
    details.hidden = false;
    teamProfile.classList.add('has-profile');
    placeProfile();
  }

  function resetProfile() {
    active = null;
    members.forEach(member => {
      member.setAttribute('aria-pressed', 'false');
      member.querySelector('.select-label').textContent = 'View profile';
    });
    photo.src = 'assets/reception.webp';
    photo.alt = 'Illustrative reception space';
    kicker.textContent = 'Our team';
    name.textContent = 'Get to know the team';
    role.hidden = true;
    details.hidden = true;
    bio.textContent = 'Open a department and choose a team member to view their profile.';
    teamProfile.classList.remove('has-profile');
    placeProfile();
  }
  departments.forEach(group => {
    group.addEventListener('toggle', () => {
      if (group.open) {
        departments.forEach(other => {
          if (other !== group && other.open) other.open = false;
        });
        if (!active || !group.contains(active)) displayMember(group.querySelector('.staff-option'));
      } else if (active && group.contains(active)) {
        const openGroup = departments.find(d => d.open);
        if (openGroup) displayMember(openGroup.querySelector('.staff-option'));
        else resetProfile();
      }
    });
  });
  members.forEach(member => member.addEventListener('click', () => {
    displayMember(member);
    if (mobile.matches && teamProfile.getBoundingClientRect().top > window.innerHeight-120) teamProfile.scrollIntoView({
      block: 'start', behavior: 'auto'
    });
  }));
  mobile.addEventListener('change', placeProfile);
}
