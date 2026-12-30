console.log("JS connected!");


const projects = [
  { id: 1, title: "Сайт-візитка", tech: "HTML/CSS" },
  { id: 2, title: "Todo App", tech: "JavaScript" },
  { id: 3, title: "Портфоліо", tech: "HTML/CSS/JS" }
];


function createProjectCard(project) {
  return `
    <article class="project-card">
      <h3>${project.title}</h3>
      <p>${project.tech}</p>
    </article>
  `;
}

console.log(createProjectCard(projects[0]));


const container = document.querySelector('#projects-container');

function renderProjects(list) {
  if (!container) return;

  if (list.length === 0) {
    container.innerHTML = '<p class="empty">Нічого не знайдено</p>';
    return;
  }

  container.innerHTML = list
    .map(project => createProjectCard(project))
    .join('');
}

const searchInput = document.querySelector('#search-input');
const sortBtn = document.querySelector('#sort-btn');

let sortOrder = 'none';

function updateProjects() {
  const value = searchInput ? searchInput.value.trim().toLowerCase() : '';

  let result = projects.filter(project =>
    project.title.toLowerCase().includes(value) ||
    project.tech.toLowerCase().includes(value)
  );

  if (sortOrder === 'asc') {
    result.sort((a, b) => a.title.localeCompare(b.title, 'uk'));
  } else if (sortOrder === 'desc') {
    result.sort((a, b) => b.title.localeCompare(a.title, 'uk'));
  }

  renderProjects(result);
}

if (searchInput) {
  searchInput.addEventListener('input', updateProjects);
}

if (sortBtn) {
  sortBtn.addEventListener('click', () => {
    if (sortOrder === 'asc') {
      sortOrder = 'desc';
      sortBtn.textContent = 'Сортувати: Я–А';
    } else {
      sortOrder = 'asc';
      sortBtn.textContent = 'Сортувати: А–Я';
    }
    updateProjects();
  });
}

updateProjects();


const themeBtn = document.querySelector('#theme-toggle');
const bodyElement = document.body;

if (themeBtn) {
  themeBtn.addEventListener('click', () => {
    bodyElement.classList.toggle('dark-theme');
  });
}


const openBtn = document.querySelector('#open-modal');
const closeBtn = document.querySelector('#close-modal');
const modal = document.querySelector('#modal');

if (openBtn && closeBtn && modal) {
  openBtn.addEventListener('click', () => {
    modal.classList.add('is-open');
  });

  closeBtn.addEventListener('click', () => {
    modal.classList.remove('is-open');
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') {
      modal.classList.remove('is-open');
    }
  });
}


const form = document.querySelector('#contact-form');
const nameInput = document.querySelector('#user-name');

if (form && nameInput) {
  form.addEventListener('submit', (event) => {
    event.preventDefault();

    if (nameInput.value.trim().length < 2) {
      alert("Ім'я має містити щонайменше 2 символи");
    } else {
      alert("Форму відправлено!");
    }
  });
}