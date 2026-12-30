/**
 * Malik RCC Construction — Main Application Script (Plain JS, Zero Build Step)
 * Dynamic JSON data loading, project filtering, modal drawer & theme management.
 */

document.addEventListener('DOMContentLoaded', () => {
  // Application State
  const state = {
    site: null,
    projects: [],
    activeCategory: 'all',
    triggerElement: null
  };

  // Fallback Data (Guarantees zero UI failure if fetch fails or running directly off file://)
  const fallbackSite = {
    companyName: "Malik RCC Construction",
    tagline: "Peshawar's Premier Structural Concrete & Reinforced Civil Engineering Specialists",
    phone: "+923001234567",
    whatsapp: "+923001234567",
    displayPhone: "+92 300 1234567",
    email: "info@malikrcc.pk",
    location: "University Road, Peshawar, Khyber Pakhtunkhwa, Pakistan",
    hours: "Mon - Sat: 08:00 AM - 06:00 PM",
    copyrightYear: 2026,
    heroTitle: "Structural Reliability, Documented",
    heroSubheadline: "Engineered RCC foundations, heavy commercial frameworks, and civic infrastructure built to withstand seismic stress across Peshawar & KP.",
    metrics: [
      { label: "15+", value: "Years Experience", subtext: "Active in KP since 2011" },
      { label: "120+", value: "RCC Structures", subtext: "Zero structural failures" },
      { label: "100%", value: "On-Time Delivery", subtext: "Strict engineering timelines" },
      { label: "5000+ PSI", value: "Concrete Strength", subtext: "Tested batching standards" }
    ],
    services: [
      {
        name: "Residential RCC",
        description: "Multi-story reinforced concrete basements, raft foundations, shear walls, and earthquake-resistant residential frames built to strict Pakistan Building Code standards."
      },
      {
        name: "Commercial Constructions",
        description: "Heavy-duty commercial plazas, shopping centers, multi-tier parking garages, and high-rise RCC skeleton structures engineered for maximum load capacity."
      },
      {
        name: "Infrastructure & Public Works",
        description: "Culverts, retaining walls, RCC bridges, stormwater drainage networks, and heavy public infrastructure designed for long-term durability and climate resilience."
      }
    ]
  };

  const fallbackProjects = [
    {
      id: "proj-001",
      title: "Khyber Residential Towers",
      location: "Hayatabad Phase 5, Peshawar",
      category: "Residential RCC",
      status: "COMPLETED",
      year: "2024",
      image: "images/uploads/khyber-towers.jpg",
      description: "A 12-story high-rise residential structure featuring deep pile foundations, post-tensioned RCC slabs, and seismic-dampened shear cores designed to withstand Grade 8 earthquake forces in the Peshawar valley.",
      specs: "12 Stories · 185,000 sq ft · 4500 PSI Batching · Grade 60 Rebar"
    },
    {
      id: "proj-002",
      title: "Peshawar Central Commercial Plaza",
      location: "University Road, Peshawar",
      category: "Commercial Constructions",
      status: "COMPLETED",
      year: "2025",
      image: "images/uploads/commercial-plaza.jpg",
      description: "Multi-level commercial complex built with heavy-duty RCC columns, double-basement parking raft, and cantilevered facade frames engineered for high foot-traffic and heavy commercial loads.",
      specs: "6 Stories + 2 Basements · 95,000 sq ft · Raft Foundation"
    },
    {
      id: "proj-003",
      title: "Northern Bypass RCC Flyover & Bridge",
      location: "Ring Road, Peshawar",
      category: "Infrastructure & Public Works",
      status: "ONGOING",
      year: "2026",
      image: "images/uploads/bypass-flyover.jpg",
      description: "Heavy public infrastructure project involving pre-stressed RCC girders, reinforced concrete piers, stormwater drainage channels, and retaining abutments along Peshawar's vital transit corridor.",
      specs: "450m Span · Pre-stressed Girders · 6000 PSI High-Density Concrete"
    }
  ];

  // Initialize Application
  initApp();

  async function initApp() {
    setupThemeToggle();
    await loadData();
    renderSiteInfo();
    renderMetrics();
    renderServices();
    renderProjects();
    setupFilters();
    setupModalEvents();
  }

  // 1. Data Fetching with Graceful Fallback
  async function loadData() {
    try {
      const [siteRes, projectsRes] = await Promise.all([
        fetch('data/site.json').catch(() => null),
        fetch('data/projects.json').catch(() => null)
      ]);

      if (siteRes && siteRes.ok) {
        state.site = await siteRes.json();
      } else {
        state.site = fallbackSite;
      }

      if (projectsRes && projectsRes.ok) {
        const pData = await projectsRes.json();
        state.projects = pData.projects || fallbackProjects;
      } else {
        state.projects = fallbackProjects;
      }
    } catch (err) {
      console.warn('Data fetch fallback active:', err);
      state.site = fallbackSite;
      state.projects = fallbackProjects;
    }
  }

  // 2. Render Site Details
  function renderSiteInfo() {
    const s = state.site || fallbackSite;

    // Headings & Text
    updateTextContent('hero-title', s.heroTitle);
    updateTextContent('hero-subhead', s.heroSubheadline);
    updateTextContent('header-hours', s.hours ? `MON - SAT: ${s.hours}` : null);
    updateTextContent('contact-location', s.location);
    updateTextContent('contact-phone', s.displayPhone || s.phone);
    updateTextContent('contact-wa', `${s.displayPhone || s.phone} (WhatsApp)`);
    updateTextContent('contact-email', s.email);
    updateTextContent('contact-hours', s.hours);
    updateTextContent('copyright-year', s.copyrightYear || 2026);

    // Links & CTAs
    const rawPhone = (s.phone || '').replace(/[^\d+]/g, '');
    const rawWa = (s.whatsapp || s.phone || '').replace(/[^\d+]/g, '');

    const phoneUrl = `tel:${rawPhone}`;
    const waUrl = `https://wa.me/${rawWa.replace('+', '')}`;

    setAttribute('header-call-btn', 'href', phoneUrl);
    setAttribute('header-wa-btn', 'href', waUrl);
    setAttribute('hero-call-cta', 'href', phoneUrl);
    setAttribute('hero-whatsapp-cta', 'href', waUrl);
    setAttribute('contact-phone', 'href', phoneUrl);
    setAttribute('contact-wa', 'href', waUrl);
    setAttribute('contact-email', 'href', `mailto:${s.email}`);
    setAttribute('contact-card-call', 'href', phoneUrl);
    setAttribute('contact-card-wa', 'href', waUrl);
  }

  // 3. Render Metrics Strip
  function renderMetrics() {
    const container = document.getElementById('metrics-container');
    if (!container || !state.site || !state.site.metrics) return;

    container.innerHTML = state.site.metrics.map(m => `
      <div class="metric-card">
        <span class="metric-num">${escapeHtml(m.label)}</span>
        <span class="metric-title">${escapeHtml(m.value)}</span>
        <span class="metric-sub">${escapeHtml(m.subtext)}</span>
      </div>
    `).join('');
  }

  // 4. Render Services Section
  function renderServices() {
    const container = document.getElementById('services-container');
    if (!container || !state.site || !state.site.services) return;

    container.innerHTML = state.site.services.map((svc, idx) => `
      <article class="service-card">
        <span class="service-num">0${idx + 1}</span>
        <h3 class="service-name">${escapeHtml(svc.name)}</h3>
        <p class="service-desc">${escapeHtml(svc.description)}</p>
      </article>
    `).join('');
  }

  // 5. Render Filterable Projects Grid
  function renderProjects() {
    const grid = document.getElementById('projects-grid');
    if (!grid) return;

    const filtered = state.activeCategory === 'all'
      ? state.projects
      : state.projects.filter(p => p.category === state.activeCategory);

    updateCategoryCounts();

    if (filtered.length === 0) {
      grid.innerHTML = `
        <div style="grid-column: 1 / -1; padding: 3rem 1rem; text-align: center; background: var(--bg-surface); border: 1px solid var(--border-color); border-radius: var(--radius-sm);">
          <p style="font-size: 1.1rem; color: var(--text-muted);">No projects found in this category.</p>
        </div>
      `;
      return;
    }

    grid.innerHTML = filtered.map(p => {
      const isCompleted = (p.status || '').toUpperCase() === 'COMPLETED';
      const statusClass = isCompleted ? 'completed' : 'ongoing';

      return `
        <article class="project-card" tabindex="0" role="button" data-id="${escapeHtml(p.id)}" aria-label="View project details for ${escapeHtml(p.title)}">
          <div class="project-frame">
            <img src="${escapeHtml(p.image)}" alt="${escapeHtml(p.title)} structural construction in ${escapeHtml(p.location)}" width="400" height="300" loading="lazy" decoding="async" class="project-img">
            <div class="project-badge-bar">
              <span class="status-badge ${statusClass}">${escapeHtml(p.status)}</span>
            </div>
          </div>
          <div class="project-info">
            <div class="project-meta-top">
              <span>LOG #${escapeHtml(p.id.toUpperCase())}</span>
              <span>${escapeHtml(p.year)}</span>
            </div>
            <h3 class="project-title">${escapeHtml(p.title)}</h3>
            <div class="project-location">📍 ${escapeHtml(p.location)}</div>
            <div class="project-specs">${escapeHtml(p.specs || p.category)}</div>
          </div>
        </article>
      `;
    }).join('');

    // Attach click and keydown handlers to project cards
    grid.querySelectorAll('.project-card').forEach(card => {
      card.addEventListener('click', () => {
        const pid = card.getAttribute('data-id');
        openProjectModal(pid, card);
      });

      card.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          const pid = card.getAttribute('data-id');
          openProjectModal(pid, card);
        }
      });
    });
  }

  // Category counts badge updater
  function updateCategoryCounts() {
    const allCount = state.projects.length;
    const resCount = state.projects.filter(p => p.category === 'Residential RCC').length;
    const comCount = state.projects.filter(p => p.category === 'Commercial Constructions').length;
    const infCount = state.projects.filter(p => p.category === 'Infrastructure & Public Works').length;

    updateTextContent('count-all', allCount);
    updateTextContent('count-res', resCount);
    updateTextContent('count-com', comCount);
    updateTextContent('count-inf', infCount);
  }

  // 6. Setup Category Filter Bar
  function setupFilters() {
    const filterBar = document.getElementById('filter-bar');
    if (!filterBar) return;

    filterBar.querySelectorAll('.filter-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        filterBar.querySelectorAll('.filter-btn').forEach(b => {
          b.classList.remove('active');
          b.setAttribute('aria-selected', 'false');
        });

        btn.classList.add('active');
        btn.setAttribute('aria-selected', 'true');
        state.activeCategory = btn.getAttribute('data-category');
        renderProjects();
      });
    });
  }

  // 7. Detail Modal / Mobile Drawer Logic
  function openProjectModal(projectId, triggerEl) {
    const project = state.projects.find(p => p.id === projectId);
    if (!project) return;

    state.triggerElement = triggerEl;

    const modal = document.getElementById('project-modal');
    if (!modal) return;

    updateTextContent('modal-project-id', `LOG #${project.id.toUpperCase()}`);

    const statusBadge = document.getElementById('modal-project-status');
    if (statusBadge) {
      statusBadge.textContent = project.status;
      statusBadge.className = `status-badge ${project.status.toUpperCase() === 'COMPLETED' ? 'completed' : 'ongoing'}`;
    }

    updateTextContent('modal-project-category', project.category);
    updateTextContent('modal-project-title', project.title);
    updateTextContent('modal-project-location', `📍 ${project.location}`);
    updateTextContent('modal-project-specs', project.specs || 'N/A');
    updateTextContent('modal-project-desc', project.description);

    const img = document.getElementById('modal-project-img');
    if (img) {
      img.src = project.image;
      img.alt = `${project.title} detailed view`;
    }

    // Dynamic WhatsApp inquiry link
    const waCta = document.getElementById('modal-wa-cta');
    if (waCta && state.site) {
      const rawWa = (state.site.whatsapp || state.site.phone || '').replace(/[^\d]/g, '');
      const message = encodeURIComponent(`Hi Malik RCC Construction, I want to inquire about the project "${project.title}" in ${project.location}.`);
      waCta.href = `https://wa.me/${rawWa}?text=${message}`;
    }

    if (typeof modal.showModal === 'function') {
      modal.showModal();
    } else {
      modal.setAttribute('open', 'true');
    }
  }

  function closeProjectModal() {
    const modal = document.getElementById('project-modal');
    if (!modal) return;

    if (typeof modal.close === 'function') {
      modal.close();
    } else {
      modal.removeAttribute('open');
    }

    if (state.triggerElement) {
      state.triggerElement.focus();
      state.triggerElement = null;
    }
  }

  function setupModalEvents() {
    const modal = document.getElementById('project-modal');
    const closeBtn = document.getElementById('modal-close-btn');
    const closeFooter = document.getElementById('modal-close-footer');

    if (closeBtn) closeBtn.addEventListener('click', closeProjectModal);
    if (closeFooter) closeFooter.addEventListener('click', closeProjectModal);

    // Fallback light-dismiss backdrop click for Safari/older browsers
    if (modal && !('closedBy' in HTMLDialogElement.prototype)) {
      modal.addEventListener('click', (e) => {
        if (e.target === modal) {
          closeProjectModal();
        }
      });
    }

    if (modal) {
      modal.addEventListener('close', () => {
        if (state.triggerElement) {
          state.triggerElement.focus();
          state.triggerElement = null;
        }
      });
    }
  }

  // 8. Theme Toggle Handler
  function setupThemeToggle() {
    const toggleBtn = document.getElementById('theme-toggle');
    if (!toggleBtn) return;

    toggleBtn.addEventListener('click', () => {
      const current = document.documentElement.getAttribute('data-theme') || 'system';
      let next = 'dark';

      if (current === 'dark') {
        next = 'light';
      } else if (current === 'light') {
        next = 'dark';
      } else {
        // system preference
        const isDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
        next = isDark ? 'light' : 'dark';
      }

      document.documentElement.setAttribute('data-theme', next);
      try {
        localStorage.setItem('malik_rcc_theme', next);
      } catch (e) {}
    });
  }

  // Helper Utility Functions
  function updateTextContent(id, text) {
    if (text === null || text === undefined) return;
    const el = document.getElementById(id);
    if (el) el.textContent = text;
  }

  function setAttribute(id, attr, val) {
    if (!val) return;
    const el = document.getElementById(id);
    if (el) el.setAttribute(attr, val);
  }

  function escapeHtml(str) {
    if (!str) return '';
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }
});
