// app.js
const state = {
  currentMonth: 'Jan',
  types: ['本地/周边', '全德短途', '欧洲飞机'],
  tags: [],
  viewPremium: false
};

const monthNames = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

function init() {
  renderMonthNav();
  setupFilters();
  setupQuickDecisions();
  renderCards();
}

function renderMonthNav() {
  const nav = document.getElementById('month-nav');
  nav.innerHTML = monthNames.map(m => `
    <button class="month-btn ${m === state.currentMonth ? 'active' : ''}" data-month="${m}">${m}月</button>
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

function setupQuickDecisions() {
  document.querySelectorAll('.d-tag').forEach(tag => {
    tag.addEventListener('click', (e) => {
      // Clear filters
      state.tags = [];
      state.types = ['本地/周边', '全德短途', '欧洲飞机'];
      document.querySelectorAll('.tag-checkbox').forEach(cb => cb.checked = false);
      document.querySelectorAll('.type-checkbox').forEach(cb => cb.checked = true);
      
      const scenario = e.target.dataset.scenario;
      if (scenario === 'half-day-rain') {
        state.tags.push('室内', '半日游');
        state.types = ['本地/周边'];
      } else if (scenario === 'burn-energy') {
        state.tags.push('放电');
      } else if (scenario === 'lazy-fly') {
        state.types = ['欧洲飞机'];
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
    const matchType = state.types.includes(d.type);
    const matchTags = state.tags.length === 0 || state.tags.every(tag => d.tags.includes(tag));
    return matchMonth && matchType && matchTags;
  });

  grid.innerHTML = filtered.map(d => `
    <div class="card">
      <div class="card-header">
        <span class="card-type">${d.type}</span>
        <h3 class="card-title">${d.name}</h3>
        <div class="card-location">📍 ${d.location}</div>
      </div>
      <div class="card-body">
        <div class="reason-box"><strong>适合原因：</strong>${d.reason}</div>
        
        <div class="info-item">
          <span class="info-label">🚦 怎么去 (从 Essen)</span>
          <span class="info-value">${d.howToGo}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">💰 预算与花费</span>
          <span class="info-value">${d.cost} <span class="tag">${d.budgetLevel}</span></span>
        </div>
        
        <div class="info-item">
          <span class="info-label">⛅ 天气友好度</span>
          <span class="info-value">${d.weather}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">👶 2.5岁适配点</span>
          <span class="info-value">${d.toddlerFit}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">⚡ 带娃难度 (1轻松 - 5折腾)</span>
          <span class="info-value">${d.difficulty}/5 ${renderScore(d.difficulty)}</span>
        </div>

        ${d.flyNotes ? `
        <div class="info-item" style="background: #f0fdf4; padding: 0.5rem; border-radius: 8px;">
          <span class="info-label">✈️ 飞行提示</span>
          <span class="info-value">${d.flyNotes}</span>
        </div>
        ` : ''}

        <div class="tags">
          ${d.tags.map(t => `<span class="tag">#${t}</span>`).join('')}
        </div>
      </div>
    </div>
  `).join('');
  
  if(filtered.length === 0) {
    grid.innerHTML = '<div style="padding: 2rem; text-align: center; color: #64748b; grid-column: 1/-1;">没有找到符合条件的地点，请减少筛选标签或切换月份。</div>';
  }
}

function renderPremiumCards(grid) {
  grid.innerHTML = premiumDestinations.map(d => `
    <div class="card premium-card">
      <div class="card-header">
        <span class="card-type">年度自驾精选</span>
        <h3 class="card-title">${d.name}</h3>
        <div class="card-location">📍 ${d.location}</div>
      </div>
      <div class="card-body">
        <div class="reason-box"><strong>核心场景：</strong>${d.scenario}</div>
        
        <div class="info-item">
          <span class="info-label">🚗 自驾时间 (从 Essen)</span>
          <span class="info-value">${d.driveTime}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">🛣️ 开车难度 (1轻松 - 5折腾)</span>
          <span class="info-value">${d.driveDiff}/5 ${renderScore(d.driveDiff)}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">👶 带娃友好度 (1差 - 5极好)</span>
          <span class="info-value">${d.toddlerFriendliness}/5 ${renderScore(d.toddlerFriendliness, true)}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">💰 成本估算</span>
          <span class="info-value">${d.cost}</span>
        </div>
        
        <div class="info-item">
          <span class="info-label">📅 最佳月份</span>
          <span class="info-value">${d.bestMonths}</span>
        </div>
      </div>
    </div>
  `).join('');
}

window.addEventListener('DOMContentLoaded', init);
