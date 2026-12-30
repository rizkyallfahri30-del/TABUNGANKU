
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = r"""
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#171416">
<title>ALLVARY. | Private Finance</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@500;600;700&display=swap" rel="stylesheet">

<style>
:root {
 --bg:#171416;
 --surface:#211C1F;
 --surface2:#292326;
 --burgundy:#512B38;
 --burgundy2:#693D4E;
 --gold:#C6A66B;
 --gold-light:#E1C99D;
 --ivory:#E8E0D9;
 --muted:#A69A9E;
 --border:#393034;
 --green:#A6C9AE;
 --red:#D69A9A;
}

* {
 margin:0;
 padding:0;
 box-sizing:border-box;
}

html,body {
 width:100%;
 height:100%;
 overflow:hidden;
}

body {
 background:var(--bg);
 color:var(--ivory);
 font-family:'DM Sans',sans-serif;
}

button,input,select {
 font:inherit;
}

button {
 border:0;
 cursor:pointer;
}

.app {
 width:100%;
 height:100dvh;
 display:flex;
 flex-direction:column;
}

/* HEADER */

.header {
 height:75px;
 flex-shrink:0;
 display:flex;
 align-items:center;
 justify-content:space-between;
 padding:0 5%;
 background:rgba(23,20,22,.96);
 border-bottom:1px solid var(--border);
 backdrop-filter:blur(20px);
 z-index:20;
}

.logo {
 font-size:24px;
 font-weight:800;
 letter-spacing:4px;
}

.logo span {
 color:var(--gold);
}

.header-center {
 display:flex;
 gap:9px;
 align-items:center;
 color:var(--muted);
 font-size:11px;
 letter-spacing:2px;
}

.status-dot {
 width:7px;
 height:7px;
 border-radius:50%;
 background:var(--green);
 box-shadow:0 0 10px var(--green);
}

.profile {
 display:flex;
 align-items:center;
 gap:11px;
}

.profile-text {
 text-align:right;
}

.profile-text strong {
 display:block;
 font-size:12px;
}

.profile-text small {
 color:var(--muted);
 font-size:10px;
}

.avatar {
 width:39px;
 height:39px;
 border-radius:50%;
 background:linear-gradient(135deg,#754657,#33202A);
 display:grid;
 place-items:center;
 color:var(--gold-light);
 font-family:'Playfair Display',serif;
 font-size:19px;
 border:1px solid #9B7180;
}

/* MAIN HORIZONTAL */

.main {
 flex:1;
 min-height:0;
 display:flex;
 overflow-x:auto;
 overflow-y:hidden;
 scroll-snap-type:x mandatory;
 scroll-behavior:smooth;
 scrollbar-width:none;
 overscroll-behavior-x:contain;
}

.main::-webkit-scrollbar {
 display:none;
}

.page {
 flex:0 0 100%;
 width:100%;
 min-width:0;
 height:100%;
 overflow-y:auto;
 overflow-x:hidden;
 padding:35px 5% 40px;
 scroll-snap-align:start;
 scroll-snap-stop:always;
 scrollbar-width:thin;
 scrollbar-color:#53434A transparent;
}

.page-inner {
 width:100%;
 max-width:1250px;
 margin:auto;
}

.eyebrow {
 color:var(--gold);
 font-size:10px;
 font-weight:700;
 letter-spacing:3px;
}

.page-title {
 font-family:'Playfair Display',serif;
 font-size:clamp(28px,3vw,43px);
 font-weight:500;
 margin-top:12px;
 letter-spacing:-.7px;
}

.subtitle {
 font-size:12px;
 color:var(--muted);
 margin-top:8px;
 line-height:1.8;
}

/* HOME GRID */

.dashboard-grid {
 display:grid;
 grid-template-columns:1.5fr .9fr;
 gap:20px;
 margin-top:28px;
}

.balance-card {
 min-height:260px;
 position:relative;
 overflow:hidden;
 border:1px solid #896071;
 border-radius:25px;
 padding:30px;
 background:
 radial-gradient(circle at 90% 0%,#C6A66B25,transparent 35%),
 linear-gradient(130deg,#693D4E,#402532 70%,#2C1D24);
}

.balance-card:after {
 content:'A';
 position:absolute;
 right:20px;
 bottom:-90px;
 font-family:'Playfair Display',serif;
 font-size:270px;
 color:#FFFFFF08;
 pointer-events:none;
}

.balance-top {
 display:flex;
 justify-content:space-between;
 align-items:center;
}

.balance-label {
 color:#D9C5CC;
 font-size:11px;
 letter-spacing:2px;
}

.private-tag {
 color:var(--gold-light);
 font-size:9px;
 letter-spacing:1.5px;
}

.balance-number {
 font-size:clamp(32px,4vw,49px);
 font-weight:700;
 margin:32px 0;
 position:relative;
 z-index:1;
 letter-spacing:-1.5px;
}

.balance-bottom {
 display:flex;
 gap:45px;
}

.balance-bottom small {
 display:block;
 color:#D2BFC5;
 font-size:10px;
 margin-bottom:8px;
}

.balance-bottom strong {
 font-size:14px;
}

.positive {color:var(--green)}
.negative {color:var(--red)}

/* QUICK ACTIONS */

.quick-card {
 background:var(--surface);
 border:1px solid var(--border);
 border-radius:23px;
 padding:23px;
 display:flex;
 flex-direction:column;
 justify-content:space-between;
}

.quick-grid {
 display:grid;
 grid-template-columns:1fr 1fr;
 gap:13px;
 margin-top:20px;
}

.quick-action {
 padding:15px 10px;
 border-radius:15px;
 text-align:left;
 background:var(--surface2);
 color:var(--ivory);
 border:1px solid var(--border);
 transition:.2s;
}

.quick-action:hover {
 border-color:var(--gold);
 transform:translateY(-2px);
}

.quick-action span {
 display:block;
 font-size:21px;
 color:var(--gold);
 margin-bottom:9px;
}

.quick-action strong {
 font-size:11px;
}

/* CARD */

.card {
 background:var(--surface);
 border:1px solid var(--border);
 border-radius:21px;
 padding:23px;
}

.section-heading {
 display:flex;
 justify-content:space-between;
 align-items:center;
 margin-bottom:17px;
}

.section-heading h2 {
 font-size:16px;
}

.text-btn {
 color:var(--gold);
 background:none;
 font-size:10px;
 letter-spacing:1px;
 font-weight:700;
}

.lower-grid {
 display:grid;
 grid-template-columns:1.1fr .9fr;
 gap:20px;
 margin-top:20px;
}

/* PROGRESS */

.progress {
 height:7px;
 background:#44363C;
 border-radius:20px;
 overflow:hidden;
 margin:17px 0 12px;
}

.progress-fill {
 width:0%;
 height:100%;
 background:linear-gradient(90deg,#A88650,#E2C99B);
 border-radius:20px;
 transition:width .5s;
}

.goal-number {
 font-family:'Playfair Display',serif;
 font-size:30px;
 color:var(--gold-light);
 margin-top:10px;
}

/* TRANSACTION */

.transaction {
 display:flex;
 align-items:center;
 gap:13px;
 padding:13px 0;
 border-bottom:1px solid var(--border);
}

.transaction:last-child {
 border-bottom:none;
}

.tx-icon {
 width:42px;
 height:42px;
 flex-shrink:0;
 display:grid;
 place-items:center;
 border-radius:14px;
 background:#35272E;
 color:var(--gold);
 font-size:18px;
}

.tx-info {
 flex:1;
 min-width:0;
}

.tx-info strong {
 font-size:12px;
}

.tx-info small {
 display:block;
 color:var(--muted);
 font-size:10px;
 margin-top:5px;
}

.tx-amount {
 font-size:12px;
 font-weight:700;
 white-space:nowrap;
}

/* HISTORY PAGE */

.history-layout {
 display:grid;
 grid-template-columns:1fr 1fr;
 gap:20px;
 margin-top:28px;
}

.stat-card {
 padding:25px;
 border:1px solid var(--border);
 background:var(--surface);
 border-radius:20px;
}

.stat-card small {
 color:var(--muted);
 font-size:11px;
}

.stat-card strong {
 display:block;
 font-size:25px;
 margin-top:12px;
}

/* TARGET PAGE */

.target-layout {
 display:grid;
 grid-template-columns:1fr 1fr;
 gap:20px;
 margin-top:28px;
}

.target-hero {
 padding:35px;
 border-radius:25px;
 border:1px solid #795365;
 background:linear-gradient(135deg,#603B4B,#2F2027);
}

.target-big {
 font-size:55px;
 font-family:'Playfair Display',serif;
 color:var(--gold-light);
 margin:20px 0;
}

.target-form {
 background:var(--surface);
 border:1px solid var(--border);
 padding:28px;
 border-radius:23px;
}

/* FORM */

.field {
 margin-top:17px;
}

.field label {
 display:block;
 font-size:11px;
 color:#C8B9BE;
 margin-bottom:8px;
}

.field input,.field select {
 width:100%;
 padding:14px;
 color:var(--ivory);
 background:#171416;
 border:1px solid #493B41;
 border-radius:12px;
 outline:none;
}

.field input:focus {
 border-color:var(--gold);
}

.submit-btn {
 width:100%;
 margin-top:22px;
 padding:15px;
 border-radius:12px;
 color:#21191C;
 font-weight:800;
 background:linear-gradient(135deg,#D8BD87,#AC8954);
}

/* CONTACT */

.contact-layout {
 display:grid;
 grid-template-columns:1fr 1fr;
 gap:20px;
 margin-top:28px;
}

.contact-item {
 display:flex;
 gap:15px;
 align-items:center;
 padding:19px 0;
 border-bottom:1px solid var(--border);
}

.contact-item:last-child {
 border-bottom:none;
}

.contact-item a {
 color:var(--ivory);
 text-decoration:none;
 font-size:12px;
}

.contact-item small {
 display:block;
 color:var(--muted);
 margin-top:5px;
}

/* BOTTOM NAV */

.bottom-nav {
 height:75px;
 flex-shrink:0;
 display:flex;
 align-items:center;
 justify-content:center;
 gap:10px;
 background:#211C1F;
 border-top:1px solid var(--border);
 z-index:20;
}

.nav-item {
 min-width:115px;
 padding:11px 17px;
 display:flex;
 align-items:center;
 justify-content:center;
 gap:9px;
 background:none;
 color:#887D81;
 border-radius:13px;
 font-size:11px;
 transition:.25s;
}

.nav-item span:first-child {
 font-size:17px;
}

.nav-item.active {
 color:var(--gold);
 background:#3A2D32;
}

/* FAB */

.fab {
 position:fixed;
 right:35px;
 bottom:98px;
 width:57px;
 height:57px;
 border-radius:19px;
 background:linear-gradient(135deg,#D8BD87,#AC8954);
 color:#21191C;
 font-size:28px;
 box-shadow:0 7px 25px #0005;
 z-index:25;
}

/* BOTTOM SHEET */

.sheet-overlay {
 position:fixed;
 inset:0;
 z-index:50;
 background:#000A;
 opacity:0;
 visibility:hidden;
 transition:.3s;
}

.sheet-overlay.show {
 opacity:1;
 visibility:visible;
}

.bottom-sheet {
 position:fixed;
 bottom:0;
 left:50%;
 transform:translate(-50%,110%);
 width:min(520px,100%);
 z-index:51;
 background:#251E22;
 border:1px solid var(--border);
 border-radius:27px 27px 0 0;
 padding:13px 26px calc(28px + env(safe-area-inset-bottom));
 transition:transform .35s cubic-bezier(.2,.8,.2,1);
 touch-action:pan-y;
}

.bottom-sheet.show {
 transform:translate(-50%,0);
}

.sheet-handle {
 width:42px;
 height:4px;
 border-radius:20px;
 background:#77666D;
 margin:0 auto 22px;
}

.sheet-title {
 font-family:'Playfair Display',serif;
 font-size:26px;
}

.type-switch {
 display:grid;
 grid-template-columns:1fr 1fr;
 gap:10px;
 margin-top:20px;
}

.type-switch button {
 padding:13px;
 border-radius:12px;
 background:#35292F;
 color:var(--ivory);
 font-size:12px;
}

.type-switch button.selected {
 background:var(--burgundy2);
 border:1px solid #967080;
 color:var(--gold-light);
}

/* SKELETON */

.skeleton {
 background:linear-gradient(90deg,#292226 25%,#403239 50%,#292226 75%);
 background-size:200% 100%;
 animation:loading 1.2s infinite;
 border-radius:14px;
}

@keyframes loading {
 to {background-position:-200% 0}
}

.loading-card {
 height:230px;
 margin-top:25px;
}

.loading-line {
 height:14px;
 width:55%;
 margin-top:15px;
}

.refresh-indicator {
 position:fixed;
 top:80px;
 left:50%;
 transform:translateX(-50%);
 color:var(--gold);
 font-size:11px;
 z-index:40;
 opacity:0;
 transition:.2s;
}

.refresh-indicator.show {
 opacity:1;
}

.empty {
 text-align:center;
 padding:30px;
 color:var(--muted);
 font-size:12px;
}

/* RESPONSIVE */

@media(max-width:760px) {

 .header {
  height:65px;
  padding:0 19px;
 }

 .header-center {
  display:none;
 }

 .page {
  padding:25px 19px;
 }

 .dashboard-grid {
  grid-template-columns:1fr;
 }

 .balance-card {
  min-height:230px;
  padding:24px;
 }

 .quick-card {
  min-height:190px;
 }

 .lower-grid {
  grid-template-columns:1fr;
 }

 .history-layout {
  grid-template-columns:1fr 1fr;
 }

 .target-layout,.contact-layout {
  grid-template-columns:1fr;
 }

 .target-big {
  font-size:43px;
 }

 .bottom-nav {
  height:69px;
  gap:0;
  justify-content:space-around;
 }

 .nav-item {
  min-width:0;
  padding:11px 13px;
 }

 .nav-item .nav-label {
  display:none;
 }

 .fab {
  right:20px;
  bottom:85px;
 }

 .profile-text {
  display:none;
 }

 .balance-number {
  font-size:32px;
 }

}

@media(max-width:380px) {
 .history-layout {
  grid-template-columns:1fr;
 }

 .balance-bottom {
  gap:20px;
 }

 .private-tag {
  font-size:8px;
 }
}

</style>
</head>

<body>

<div class="app">

<!-- STICKY HEADER -->

<header class="header">

 <div class="logo">ALLVARY<span>.</span></div>

 <div class="header-center">
  <span class="status-dot"></span>
  PRIVATE FINANCE SPACE
 </div>

 <div class="profile">
  <div class="profile-text">
   <strong>Allvary</strong>
   <small>Personal account</small>
  </div>
  <div class="avatar">A</div>
 </div>

</header>

<div class="refresh-indicator" id="refreshText">
 ↻ Refreshing your savings...
</div>

<!-- HORIZONTAL CONTENT -->

<main class="main" id="main">

<!-- PAGE 1 HOME -->

<section class="page" id="home">

<div class="page-inner">

 <div class="eyebrow">YOUR PERSONAL FINANCE</div>
 <h1 class="page-title">Welcome back, Allvary.</h1>
 <p class="subtitle">A better way to manage your money. Enjoy your progress.</p>

 <div id="skeleton">
  <div class="skeleton loading-card"></div>
  <div class="skeleton loading-line"></div>
 </div>

 <div id="mainContent" style="display:none">

  <div class="dashboard-grid">

   <div class="balance-card">

    <div class="balance-top">
     <span class="balance-label">TOTAL SAVINGS</span>
     <span class="private-tag">✦ PRIVATE ACCOUNT</span>
    </div>

    <div class="balance-number" id="balance">Rp 0</div>

    <div class="balance-bottom">
     <div>
      <small>TOTAL INCOME</small>
      <strong class="positive" id="income">Rp 0</strong>
     </div>

     <div>
      <small>TOTAL EXPENSE</small>
      <strong class="negative" id="expense">Rp 0</strong>
     </div>
    </div>

   </div>

   <div class="quick-card">

    <div>
     <div class="eyebrow">QUICK ACTIONS</div>
     <h2 style="margin-top:9px">Manage your money.</h2>
    </div>

    <div class="quick-grid">

     <button class="quick-action" onclick="openSheet('income')">
      <span>↙</span>
      <strong>Deposit</strong>
     </button>

     <button class="quick-action" onclick="openSheet('expense')">
      <span>↗</span>
      <strong>Expense</strong>
     </button>

     <button class="quick-action" onclick="goPage('history')">
      <span>▤</span>
      <strong>History</strong>
     </button>

     <button class="quick-action" onclick="goPage('target')">
      <span>◎</span>
      <strong>Goals</strong>
     </button>

    </div>

   </div>

  </div>

  <div class="lower-grid">

   <div class="card">

    <div class="section-heading">
     <h2>My savings goal</h2>
     <button class="text-btn" onclick="goPage('target')">VIEW ALL ↗</button>
    </div>

    <div class="row">
     <div>
      <div class="eyebrow" style="letter-spacing:1px">CURRENT GOAL</div>
      <h2 id="goalName" style="margin-top:9px">My Dream</h2>
     </div>
     <span style="color:var(--gold);font-size:24px">◎</span>
    </div>

    <div class="goal-number" id="goalPercent">0%</div>

    <div class="progress">
     <div class="progress-fill" id="goalBar"></div>
    </div>

    <div class="row">
     <span class="muted" id="goalSaved">Rp 0</span>
     <span class="muted" id="goalTotal">of Rp 0</span>
    </div>

   </div>

   <div class="card">

    <div class="section-heading">
     <h2>Recent activity</h2>
     <button class="text-btn" onclick="goPage('history')">SEE ALL</button>
    </div>

    <div id="recentList"></div>

   </div>

  </div>

 </div>

</div>
</section>

<!-- PAGE 2 HISTORY -->

<section class="page" id="history">

<div class="page-inner">

 <div class="eyebrow">YOUR FINANCIAL STORY</div>
 <h1 class="page-title">Transaction history.</h1>
 <p class="subtitle">Track every step of your financial journey.</p>

 <div class="history-layout">

  <div class="stat-card">
   <small>TOTAL INCOME</small>
   <strong class="positive" id="historyIncome">Rp 0</strong>
  </div>

  <div class="stat-card">
   <small>TOTAL EXPENSE</small>
   <strong class="negative" id="historyExpense">Rp 0</strong>
  </div>

 </div>

 <div class="card" style="margin-top:22px">

  <div class="section-heading">
   <h2>All transactions</h2>
   <span class="muted" id="txCount">0 transactions</span>
  </div>

  <div id="historyList"></div>

 </div>

</div>
</section>

<!-- PAGE 3 TARGET -->

<section class="page" id="target">

<div class="page-inner">

 <div class="eyebrow">DREAM IT. SAVE IT.</div>
 <h1 class="page-title">Make it happen.</h1>
 <p class="subtitle">Every little step brings you closer to your dreams.</p>

 <div class="target-layout">

  <div class="target-hero">

   <div class="eyebrow">MY SAVINGS GOAL</div>

   <h2 id="targetName" style="margin-top:15px">My Dream</h2>

   <div class="target-big" id="targetPercent">0%</div>

   <div class="progress">
    <div class="progress-fill" id="targetBar"></div>
   </div>

   <div class="row">
    <span class="muted" id="targetSaved">Rp 0</span>
    <span class="muted" id="targetTotal">Rp 0</span>
   </div>

  </div>

  <div class="target-form">

   <div class="eyebrow">CUSTOMIZE YOUR FUTURE</div>
   <h2 style="margin-top:12px">Set your goal.</h2>
   <p class="subtitle">Choose something worth saving for.</p>

   <div class="field">
    <label>Goal name</label>
    <input id="newGoalName" placeholder="Dream laptop">
   </div>

   <div class="field">
    <label>Target amount (Rp)</label>
    <input id="newGoalAmount" type="number" min="1" placeholder="5000000">
   </div>

   <button class="submit-btn" onclick="saveGoal()">SAVE YOUR GOAL ✦</button>

  </div>

 </div>

</div>
</section>

<!-- PAGE 4 CONTACT -->

<section class="page" id="contact">

<div class="page-inner">

 <div class="eyebrow">LET'S CONNECT</div>
 <h1 class="page-title">Get in touch.</h1>
 <p class="subtitle">A little conversation goes a long way.</p>

 <div class="contact-layout">

  <div class="card">

   <div class="eyebrow">CONTACT INFORMATION</div>
   <h2 style="margin-top:12px">Let's talk.</h2>

   <div class="contact-item">
    <div class="tx-icon">⌕</div>
    <div>
     <strong>Phone / WhatsApp</strong>
     <small>
      <a href="tel:0881027343345">0881-0273-43345</a>
     </small>
    </div>
   </div>

   <div class="contact-item">
    <div class="tx-icon">✉</div>
    <div>
     <strong>Email address</strong>
     <small>
      <a href="mailto:rizky.allfahri.30@gmail.com">
       rizky.allfahri.30@gmail.com
      </a>
     </small>
    </div>
   </div>

  </div>

  <div class="target-hero" style="display:flex;flex-direction:column;justify-content:center;min-height:260px">

   <div class="eyebrow">PERSONAL FINANCE SPACE</div>

   <div style="font-family:'Playfair Display',serif;font-size:65px;color:var(--gold);margin-top:20px">
    A.
   </div>

   <h2 style="font-size:25px;letter-spacing:4px">ALLVARY.</h2>

   <p class="subtitle">Your money. Your goals. Your future.</p>

   <div style="width:55px;height:1px;background:var(--gold);margin-top:25px"></div>

   <p class="muted" style="margin-top:17px;letter-spacing:2px">
    STAY CONSISTENT.
   </p>

  </div>

 </div>

</div>
</section>

</main>

<!-- BOTTOM NAVIGATION -->

<nav class="bottom-nav">

 <button class="nav-item active" data-page="home" onclick="goPage('home')">
  <span>⌂</span><span class="nav-label">Overview</span>
 </button>

 <button class="nav-item" data-page="history" onclick="goPage('history')">
  <span>▤</span><span class="nav-label">History</span>
 </button>

 <button class="nav-item" data-page="target" onclick="goPage('target')">
  <span>◎</span><span class="nav-label">Goals</span>
 </button>

 <button class="nav-item" data-page="contact" onclick="goPage('contact')">
  <span>♡</span><span class="nav-label">Contact</span>
 </button>

</nav>

<!-- FLOATING BUTTON -->

<button class="fab" onclick="openSheet('income')" aria-label="Add transaction">+</button>

<!-- BOTTOM SHEET -->

<div class="sheet-overlay" id="overlay" onclick="closeSheet()"></div>

<div class="bottom-sheet" id="sheet">

 <div class="sheet-handle"></div>

 <div class="sheet-title">New transaction.</div>
 <p class="subtitle">Keep your finances organized.</p>

 <div class="type-switch">
  <button id="incomeBtn" class="selected" onclick="setType('income')">↙ Income</button>
  <button id="expenseBtn" onclick="setType('expense')">↗ Expense</button>
 </div>

 <div class="field">
  <label>Transaction name</label>
  <input id="txName" placeholder="Example: Monthly savings">
 </div>

 <div class="field">
  <label>Amount (Rp)</label>
  <input id="txAmount" type="number" min="1" placeholder="50000">
 </div>

 <div class="field">
  <label>Category</label>
  <select id="txCategory">
   <option>Savings</option>
   <option>Allowance</option>
   <option>Food</option>
   <option>Transport</option>
   <option>Shopping</option>
   <option>Other</option>
  </select>
 </div>

 <button class="submit-btn" onclick="addTransaction()">SAVE TRANSACTION</button>

</div>

<script>

/* DATA */

let transactions=JSON.parse(
 localStorage.getItem('allvary_transactions')||'[]'
);

let goal=JSON.parse(
 localStorage.getItem('allvary_goal')||
 '{"name":"My Dream","amount":5000000}'
);

let currentType='income';

const main=document.getElementById('main');

const money=n=>'Rp '+Math.max(0,n).toLocaleString('id-ID');

function saveData(){
 localStorage.setItem('allvary_transactions',JSON.stringify(transactions));
 localStorage.setItem('allvary_goal',JSON.stringify(goal));
}

/* BALANCE */

function totals(){

 let income=transactions
 .filter(t=>t.type==='income')
 .reduce((a,t)=>a+t.amount,0);

 let expense=transactions
 .filter(t=>t.type==='expense')
 .reduce((a,t)=>a+t.amount,0);

 return {income,expense,balance:income-expense};
}

/* SAFE TEXT */

function escapeHTML(s){
 return String(s).replace(/[&<>"']/g,c=>({
  '&':'&amp;','<':'&lt;','>':'&gt;',
  '"':'&quot;',"'":'&#39;'
 })[c]);
}

/* TRANSACTION LIST */

function renderList(id,list){

 let el=document.getElementById(id);

 if(!list.length){
  el.innerHTML='<div class="empty">No transactions yet.<br>Your journey starts here.</div>';
  return;
 }

 el.innerHTML=list.map(t=>`
  <div class="transaction">
   <div class="tx-icon">${t.type==='income'?'↙':'↗'}</div>
   <div class="tx-info">
    <strong>${escapeHTML(t.name)}</strong>
    <small>${escapeHTML(t.category)} · ${escapeHTML(t.date)}</small>
   </div>
   <div class="tx-amount ${t.type==='income'?'positive':'negative'}">
    ${t.type==='income'?'+':'-'}${money(t.amount)}
   </div>
  </div>
 `).join('');
}

/* RENDER ALL */

function render(){

 let {income,expense,balance}=totals();

 document.getElementById('balance').textContent=money(balance);
 document.getElementById('income').textContent=money(income);
 document.getElementById('expense').textContent=money(expense);

 document.getElementById('historyIncome').textContent=money(income);
 document.getElementById('historyExpense').textContent=money(expense);

 let percent=goal.amount>0
 ? Math.min(100,Math.max(0,balance/goal.amount*100))
 : 0;

 document.getElementById('goalName').textContent=goal.name;
 document.getElementById('goalPercent').textContent=percent.toFixed(1)+'%';
 document.getElementById('goalBar').style.width=percent+'%';
 document.getElementById('goalSaved').textContent=money(balance);
 document.getElementById('goalTotal').textContent='of '+money(goal.amount);

 document.getElementById('targetName').textContent=goal.name;
 document.getElementById('targetPercent').textContent=percent.toFixed(1)+'%';
 document.getElementById('targetBar').style.width=percent+'%';
 document.getElementById('targetSaved').textContent=money(balance);
 document.getElementById('targetTotal').textContent=money(goal.amount);

 document.getElementById('txCount').textContent=
 transactions.length+' transactions';

 renderList('recentList',transactions.slice(0,4));
 renderList('historyList',transactions);
}

/* HORIZONTAL NAVIGATION */

const pages=['home','history','target','contact'];

function goPage(page){

 const index=pages.indexOf(page);
 if(index<0)return;

 main.scrollTo({
  left:index*main.clientWidth,
  behavior:'smooth'
 });

 updateNav(page);
}

function updateNav(page){

 document.querySelectorAll('.nav-item').forEach(btn=>{
  btn.classList.toggle('active',btn.dataset.page===page);
 });
}

/* UPDATE NAV WHEN SWIPING */

let scrollTimer;

main.addEventListener('scroll',()=>{

 clearTimeout(scrollTimer);

 scrollTimer=setTimeout(()=>{

  const index=Math.round(main.scrollLeft/main.clientWidth);
  const page=pages[index];

  if(page)updateNav(page);

 },70);

},{passive:true});

/* RESIZE */

window.addEventListener('resize',()=>{
 const index=Math.round(main.scrollLeft/main.clientWidth);
 main.scrollLeft=index*main.clientWidth;
});

/* BOTTOM SHEET */

const sheet=document.getElementById('sheet');
const overlay=document.getElementById('overlay');

function openSheet(type='income'){
 setType(type);
 sheet.classList.add('show');
 overlay.classList.add('show');
}

function closeSheet(){
 sheet.classList.remove('show');
 overlay.classList.remove('show');
}

function setType(type){

 currentType=type;

 document.getElementById('incomeBtn')
 .classList.toggle('selected',type==='income');

 document.getElementById('expenseBtn')
 .classList.toggle('selected',type==='expense');
}

/* SWIPE TO DISMISS */

let startY=0;
let moveY=0;

sheet.addEventListener('touchstart',e=>{
 startY=e.touches[0].clientY;
 moveY=0;
},{passive:true});

sheet.addEventListener('touchmove',e=>{

 let diff=e.touches[0].clientY-startY;

 if(diff>0){
  moveY=diff;
  sheet.style.transition='none';
  sheet.style.transform=`translate(-50%,${moveY}px)`;
 }

},{passive:true});

sheet.addEventListener('touchend',()=>{

 sheet.style.transition='';

 if(moveY>100){
  closeSheet();
 }else{
  sheet.style.transform='';
 }

 moveY=0;

});

/* TRANSACTION */

function addTransaction(){

 let name=document.getElementById('txName').value.trim();
 let amount=Number(document.getElementById('txAmount').value);
 let category=document.getElementById('txCategory').value;

 if(!name||!Number.isFinite(amount)||amount<=0){
  alert('Masukkan nama dan nominal yang benar.');
  return;
 }

 transactions.unshift({
  id:Date.now(),
  name,
  amount,
  category,
  type:currentType,
  date:new Date().toLocaleDateString('id-ID')
 });

 saveData();
 render();

 document.getElementById('txName').value='';
 document.getElementById('txAmount').value='';

 closeSheet();
}

/* TARGET */

function saveGoal(){

 let name=document.getElementById('newGoalName').value.trim();
 let amount=Number(document.getElementById('newGoalAmount').value);

 if(!name||!Number.isFinite(amount)||amount<=0){
  alert('Masukkan target dengan benar.');
  return;
 }

 goal={name,amount};

 saveData();
 render();

 document.getElementById('newGoalName').value='';
 document.getElementById('newGoalAmount').value='';

 alert('Target berhasil diperbarui.');
}

/* SKELETON */

window.addEventListener('load',()=>{

 setTimeout(()=>{

  document.getElementById('skeleton').style.display='none';
  document.getElementById('mainContent').style.display='block';

  render();

 },850);

});

/* PULL TO REFRESH */

let pullStart=0;
let refreshing=false;

main.addEventListener('touchstart',e=>{

 const page=main.children[Math.round(main.scrollLeft/main.clientWidth)];

 if(page&&page.scrollTop===0){
  pullStart=e.touches[0].clientY;
 }

},{passive:true});

main.addEventListener('touchend',e=>{

 let distance=e.changedTouches[0].clientY-pullStart;

 const page=main.children[Math.round(main.scrollLeft/main.clientWidth)];

 if(distance>100&&page&&page.scrollTop===0&&!refreshing){

  refreshing=true;

  let indicator=document.getElementById('refreshText');

  indicator.classList.add('show');

  setTimeout(()=>{
   render();
   indicator.classList.remove('show');
   refreshing=false;
  },800);

 }

},{passive:true});

/* ESC */

document.addEventListener('keydown',e=>{
 if(e.key==='Escape')closeSheet();
});

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
