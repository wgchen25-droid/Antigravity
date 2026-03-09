// app.js
const state = {
  currentMonth: 'Jan',
  types: ['Lokal', 'Deutschland', 'Europa'],
  tags: [],
  viewPremium: false,
  lang: 'zh'
};

const monthNames = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

const i18n = {
  zh: {
    "app-title": "Essen 亲子出行规划师",
    "app-subtitle": "专为 2.5 岁幼儿家庭定制的 12 个月旅行日历，覆盖本地游、短途自驾、长途精选及欧洲飞行。",
    "quick-decision-title": "💡 家长快速决策",
    "scen-rain": "只有半天且下雨",
    "scen-energy": "天气好，想让孩子放电",
    "scen-fly": "想体验一次轻松飞行",
    "scen-drive": "不想飞，查看 5 个长途自驾精选",
    "label-month": "选择月份",
    "label-type": "地点类型",
    "type-local": "本地/周边 (当日往返)",
    "type-germany": "全德短途 (1-3天)",
    "type-europe": "欧洲飞机 (短途飞行)",
    "label-tag": "快速标签",
    "tag-indoor": "室内",
    "tag-outdoor": "室外",
    "tag-stroller": "推车友好",
    "tag-zoo": "动物相关",
    "tag-energy": "放电",
    "tag-relax": "适合躺平",
    "section-recommend": "本月推荐地点",
    "section-premium": "⭐ 5个优质长途自驾精选库 (3-12小时车程)",
    "disclaimer": "⚠️ 免责声明：价格、开放时间、航班和天气等信息可能随时间变化，出发前请再次核实官网。带 2.5 岁幼儿旅行请随时根据孩子的情绪和体能调整行程，预留充足的休息时间。",
    "label-go": "🚦 怎么去 (从 Essen)",
    "label-cost": "💰 预算与花费",
    "label-weather": "⛅ 天气友好度",
    "label-fit": "👶 2.5岁适配点",
    "label-diff": "⚡ 带娃难度 (1轻松 - 5折腾)",
    "label-fly": "✈️ 飞行提示",
    "no-results": "没有找到符合条件的地点，请减少筛选标签或切换月份。",
    "premium-tag": "年度自驾精选",
    "label-scenario": "核心场景",
    "label-drive-time": "🚗 自驾时间 (从 Essen)",
    "label-drive-diff": "🛣️ 开车难度 (1轻松 - 5折腾)",
    "label-fit-score": "👶 带娃友好度 (1差 - 5极好)",
    "label-est-cost": "💰 成本估算",
    "label-best-months": "📅 最佳月份",
    "reason-title": "适合原因",
    "month-suffix": "月"
  },
  de: {
    "app-title": "Familienreiseplaner Essen",
    "app-subtitle": "Ein maßgeschneiderter 12-Monats-Reisekalender für Familien mit 2,5-jährigen Kleinkindern: Lokal, Kurzreisen, Premium-Fahrten und Europa-Flüge.",
    "quick-decision-title": "💡 Schnelle Entscheidungshilfe",
    "scen-rain": "Nur halber Tag & Regen",
    "scen-energy": "Schönes Wetter & Auspowern",
    "scen-fly": "Entspannter Kurzflug",
    "scen-drive": "Kein Flug: 5 Premium-Fahrten",
    "label-month": "Monat wählen",
    "label-type": "Art der Reise",
    "type-local": "Lokal/Umgebung (Tagestrip)",
    "type-germany": "Deutschland (1-3 Tage)",
    "type-europe": "Europa (Kurzflug)",
    "label-tag": "Filter-Tags",
    "tag-indoor": "Indoor",
    "tag-outdoor": "Outdoor",
    "tag-stroller": "Kinderwagen",
    "tag-zoo": "Zoo/Tiere",
    "tag-energy": "Auspowern",
    "tag-relax": "Entspannung",
    "section-recommend": "Empfehlungen für diesen Monat",
    "section-premium": "⭐ 5 Premium-Langstreckenziele (3-12 Std. Fahrt)",
    "disclaimer": "⚠️ Hinweis: Preise, Öffnungszeiten und Wetter können sich ändern. Bitte prüfen Sie vorab die offiziellen Websiten. Reisen mit Kleinkindern erfordern Flexibilität.",
    "label-go": "🚦 Anfahrt (ab Essen)",
    "label-cost": "💰 Budget & Kosten",
    "label-weather": "⛅ Wetter-Eignung",
    "label-fit": "👶 Für 2,5-Jährige",
    "label-diff": "⚡ Schwierigkeit (1 leicht - 5 anstrengend)",
    "label-fly": "✈️ Flug-Tipps",
    "no-results": "Keine Ziele gefunden. Bitte Filter anpassen oder Monat wechseln.",
    "premium-tag": "Jahres-Highlight",
    "label-scenario": "Szenario",
    "label-drive-time": "🚗 Fahrtzeit (ab Essen)",
    "label-drive-diff": "🛣️ Schwierigkeit Fahrt (1-5)",
    "label-fit-score": "👶 Familienfreundlichkeit (1-5)",
    "label-est-cost": "💰 Kosten-Schätzung",
    "label-best-months": "📅 Beste Monate",
    "reason-title": "Grund für Empfehlung",
    "month-suffix": ""
  }
};

function t(key) {
  const trans = i18n[state.lang][key];
  return trans !== undefined ? trans : key;
}

function getVal(obj, key) {
  if (state.lang === 'zh') return obj[key];
  return obj[key + '_de'] || obj[key];
}

function init() {
  updateUITranslations();
  renderMonthNav();
  setupFilters();
  setupQuickDecisions();
  setupLangSwitcher();
  renderCards();
}

function setupLangSwitcher() {
  document.querySelectorAll('.lang-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
      state.lang = e.target.dataset.lang;
      document.querySelectorAll('.lang-btn').forEach(b => b.classList.remove('active'));
      e.target.classList.add('active');
      updateUITranslations();
      renderMonthNav();
      renderCards();
    });
  });
}

function updateUITranslations() {
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const key = el.dataset.i18n;
    el.innerText = t(key);
  });
}

function renderMonthNav() {
  const nav = document.getElementById('month-nav');
  nav.innerHTML = monthNames.map(m => `
    <button class="month-btn ${m === state.currentMonth ? 'active' : ''}" data-month="${m}">${m}${t('month-suffix')}</button>
  `).join('');
  
  nav.querySelectorAll('.month-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
      state.currentMonth = e.target.dataset.month;
      state.viewPremium = false;
      document.querySelectorAll('.month-btn').forEach(b => b.classList.remove('active'));
      e.target.classList.add('active');
      renderCards();
    });
  });
}

function setupFilters() {
  document.querySelectorAll('.type-checkbox').forEach(cb => {
    cb.addEventListener('change', (e) => {
      const val = e.target.value;
      if (e.target.checked) {
        if (!state.types.includes(val)) state.types.push(val);
      } else {
        state.types = state.types.filter(t => t !== val);
      }
      renderCards();
    });
  });

  document.querySelectorAll('.tag-checkbox').forEach(cb => {
    cb.addEventListener('change', (e) => {
      const val = e.target.value;
      if (e.target.checked) {
        if (!state.tags.includes(val)) state.tags.push(val);
      } else {
        state.tags = state.tags.filter(t => t !== val);
      }
      renderCards();
    });
  });
}

const typeMap = {
  'Lokal': '本地/周边',
  'Deutschland': '全德短途',
  'Europa': '欧洲飞机'
};

const tagMap = {
  'Indoor': '室内',
  'Outdoor': '室外',
  'Stroller': '推车友好',
  'Zoo': '动物相关',
  'Energy': '放电',
  'Relax': '适合躺平'
};

function setupQuickDecisions() {
  document.querySelectorAll('.d-tag').forEach(tag => {
    tag.addEventListener('click', (e) => {
      // Clear filters
      state.tags = [];
      state.types = ['Lokal', 'Deutschland', 'Europa'];
      document.querySelectorAll('.tag-checkbox').forEach(cb => cb.checked = false);
      document.querySelectorAll('.type-checkbox').forEach(cb => cb.checked = true);
      
      const scenario = e.target.dataset.scenario;
      if (scenario === 'half-day-rain') {
        state.tags.push('Indoor');
        state.types = ['Lokal'];
        // Update checkboxes visually
        document.querySelector('.tag-checkbox[value="Indoor"]').checked = true;
        document.querySelectorAll('.type-checkbox').forEach(cb => cb.checked = (cb.value === 'Lokal'));
      } else if (scenario === 'burn-energy') {
        state.tags.push('Energy');
        document.querySelector('.tag-checkbox[value="Energy"]').checked = true;
      } else if (scenario === 'lazy-fly') {
        state.types = ['Europa'];
        document.querySelectorAll('.type-checkbox').forEach(cb => cb.checked = (cb.value === 'Europa'));
      } else if (scenario === 'long-drive') {
        state.viewPremium = true;
      }
      
      renderCards();
    });
  });
}

function renderScore(score, reverseColors = false) {
  let html = '<div class="score">';
  for(let i=1; i<=5; i++) {
    let activeClass = i <= score ? 'active' : '';
    if (activeClass && !reverseColors && score >= 4) activeClass += ' bad'; // Red if high difficulty
    if (activeClass && reverseColors && score >= 4) activeClass += ' good'; // Green if high kid-friendliness
    html += `<span class="score-dot ${activeClass}"></span>`;
  }
  html += '</div>';
  return html;
}

function renderCards() {
  const grid = document.getElementById('cards-grid');
  const premiumGrid = document.getElementById('premium-grid');
  
  if (state.viewPremium) {
    document.getElementById('regular-drives').classList.add('hidden');
    document.getElementById('premium-drives').classList.remove('hidden');
    renderPremiumCards(premiumGrid);
    return;
  }
  
  document.getElementById('regular-drives').classList.remove('hidden');
  document.getElementById('premium-drives').classList.add('hidden');

  const filtered = destinations.filter(d => {
    const matchMonth = d.months.includes(state.currentMonth);
    const zhType = d.type;
    const matchType = state.types.some(t => typeMap[t] === zhType);
    
    const mappedStateTags = state.tags.map(t => tagMap[t]);
    const matchTags = state.tags.length === 0 || mappedStateTags.every(tag => d.tags.includes(tag));
    return matchMonth && matchType && matchTags;
  });

  grid.innerHTML = filtered.map(d => `
    <div class="card">
      <div class="card-header">
        <span class="card-type">${getVal(d, 'type')}</span>
        <h3 class="card-title">${getVal(d, 'name')}</h3>
        <div class="card-location">📍 ${getVal(d, 'location')}</div>
      </div>
      <div class="card-body">
        <div class="reason-box"><strong>${t('reason-title')}：</strong>${getVal(d, 'reason')}</div>
        
        <div class="info-item">
          <span class="info-label">${t('label-go')}</span>
          <span class="info-value">${getVal(d, 'howToGo')}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">${t('label-cost')}</span>
          <span class="info-value">${getVal(d, 'cost')} <span class="tag">${getVal(d, 'budgetLevel')}</span></span>
        </div>
        
        <div class="info-item">
          <span class="info-label">${t('label-weather')}</span>
          <span class="info-value">${getVal(d, 'weather')}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">${t('label-fit')}</span>
          <span class="info-value">${getVal(d, 'toddlerFit')}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">${t('label-diff')}</span>
          <span class="info-value">${d.difficulty}/5 ${renderScore(d.difficulty)}</span>
        </div>

        ${d.flyNotes ? `
        <div class="info-item" style="background: #f0fdf4; padding: 0.5rem; border-radius: 8px;">
          <span class="info-label">${t('label-fly')}</span>
          <span class="info-value">${getVal(d, 'flyNotes')}</span>
        </div>
        ` : ''}

        <div class="tags">
          ${(state.lang === 'zh' ? d.tags : d.tags_de).map(t => `<span class="tag">#${t}</span>`).join('')}
        </div>
      </div>
    </div>
  `).join('');
  
  if(filtered.length === 0) {
    grid.innerHTML = `<div style="padding: 2rem; text-align: center; color: #64748b; grid-column: 1/-1;">${t('no-results')}</div>`;
  }
}

function renderPremiumCards(grid) {
  grid.innerHTML = premiumDestinations.map(d => `
    <div class="card premium-card">
      <div class="card-header">
        <span class="card-type">${t('premium-tag')}</span>
        <h3 class="card-title">${getVal(d, 'name')}</h3>
        <div class="card-location">📍 ${getVal(d, 'location')}</div>
      </div>
      <div class="card-body">
        <div class="reason-box"><strong>${t('label-scenario')}：</strong>${getVal(d, 'scenario')}</div>
        
        <div class="info-item">
          <span class="info-label">${t('label-drive-time')}</span>
          <span class="info-value">${getVal(d, 'driveTime')}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">${t('label-drive-diff')}</span>
          <span class="info-value">${d.driveDiff}/5 ${renderScore(d.driveDiff)}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">${t('label-fit-score')}</span>
          <span class="info-value">${d.toddlerFriendliness}/5 ${renderScore(d.toddlerFriendliness, true)}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">${t('label-est-cost')}</span>
          <span class="info-value">${getVal(d, 'cost')}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">${t('label-best-months')}</span>
          <span class="info-value">${getVal(d, 'bestMonths')}</span>
        </div>

        <div class="info-item" style="margin-top: 0.5rem; font-size: 0.9rem; border-top: 1px solid #fee2e2; padding-top: 0.5rem;">
           ${getVal(d, 'reason')}
        </div>
      </div>
    </div>
  `).join('');
}

window.addEventListener('DOMContentLoaded', init);
