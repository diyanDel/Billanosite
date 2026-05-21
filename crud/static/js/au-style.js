const auStyles = `
  @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

  body { font-family: 'Plus Jakarta Sans', sans-serif !important; background: #e8e8d0 !important; }

  .au-bg { position: fixed; inset: 0; z-index: 0; pointer-events: none;
      background: radial-gradient(ellipse 55% 80% at 15% 50%, rgba(122,140,90,0.18) 0%, transparent 55%),
                  radial-gradient(ellipse 40% 60% at 85% 20%, rgba(90,120,70,0.13) 0%, transparent 50%), #e8e8d0; }

  .au-grid-bg { position: fixed; inset: 0; z-index: 0; pointer-events: none;
      background-image: linear-gradient(rgba(122,140,90,0.08) 1px, transparent 1px),
                        linear-gradient(90deg, rgba(122,140,90,0.08) 1px, transparent 1px);
      background-size: 32px 32px; }

  .au-card { background: rgba(240,242,220,0.85); border: 1px solid rgba(122,140,90,0.25);
      border-radius: 16px; backdrop-filter: blur(14px); padding: 20px 22px;
      box-shadow: 0 6px 32px rgba(90,110,60,0.12), inset 0 1px 0 rgba(255,255,255,0.5); }

  .au-page-title { font-size: 20px; font-weight: 700; color: #3b4a2a; margin: 0 0 3px; }
  .au-page-sub   { font-size: 12px; color: #6b7a4a; margin: 0; }

  .au-sec-lbl { font-size: 9px; font-weight: 700; color: #7a8c5a; letter-spacing: 1.2px;
      text-transform: uppercase; display: flex; align-items: center; gap: 7px; margin-bottom: 12px; }
  .au-sec-lbl::after { content: ''; flex: 1; height: 1px; background: rgba(122,140,90,0.2); }

  .au-g2 { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 14px; }
  .au-field { display: flex; flex-direction: column; gap: 5px; }
  .au-label { font-size: 11px; font-weight: 600; color: #5a6a3a; }

  .au-card input, .au-card select, .au-card textarea {
      width: 100% !important; background: rgba(255,255,255,0.7) !important;
      border: 1px solid rgba(122,140,90,0.3) !important; border-radius: 9px !important;
      padding: 8px 12px !important; font-size: 12px !important; color: #3b4a2a !important;
      font-family: 'Plus Jakarta Sans', sans-serif !important; outline: none !important; }

  .au-card input:focus, .au-card select:focus, .au-card textarea:focus {
      border-color: rgba(122,140,90,0.6) !important; background: rgba(255,255,255,0.95) !important;
      box-shadow: 0 0 0 3px rgba(122,140,90,0.12) !important; }

  .au-divider { height: 1px; background: rgba(122,140,90,0.15); margin: 6px 0 14px; }

  .au-foot { display: flex; align-items: center; justify-content: flex-end; gap: 8px; }

  .au-btn-back { padding: 8px 16px; border-radius: 8px; background: transparent;
      border: 1px solid rgba(122,140,90,0.35); color: #5a6a3a; font-size: 12px;
      font-weight: 600; cursor: pointer; text-decoration: none;
      display: inline-flex; align-items: center; gap: 5px; }
  .au-btn-back:hover { background: rgba(122,140,90,0.1); }

  .au-btn-save { padding: 8px 20px; border-radius: 8px;
      background: linear-gradient(135deg, #7a8c5a, #5a6a3a);
      border: none; color: #fff; font-size: 12px; font-weight: 700; cursor: pointer;
      box-shadow: 0 4px 16px rgba(122,140,90,0.35); }

  .au-search { width: 100%; max-width: 300px; background: rgba(255,255,255,0.7);
      border: 1px solid rgba(122,140,90,0.3); border-radius: 9px;
      padding: 8px 12px; font-size: 12px; color: #3b4a2a; outline: none; }
  .au-search:focus { border-color: rgba(122,140,90,0.6); box-shadow: 0 0 0 3px rgba(122,140,90,0.12); }

  .au-filter { background: rgba(255,255,255,0.7); border: 1px solid rgba(122,140,90,0.3);
      border-radius: 9px; padding: 8px 12px; font-size: 12px; color: #3b4a2a; outline: none; }

  .au-btn-add { padding: 8px 18px; border-radius: 8px;
      background: linear-gradient(135deg, #7a8c5a, #5a6a3a);
      border: none; color: #fff; font-size: 12px; font-weight: 700;
      cursor: pointer; text-decoration: none; display: inline-flex; align-items: center; gap: 6px;
      box-shadow: 0 4px 16px rgba(122,140,90,0.35); }

  table { width: 100%; border-collapse: collapse; font-size: 12px; }
  thead { background: linear-gradient(135deg, #7a8c5a, #5a6a3a); color: #fff; }
  thead th { padding: 10px 14px; font-weight: 600; letter-spacing: 0.5px; }
  tbody tr { border-bottom: 1px solid rgba(122,140,90,0.15); transition: background .15s; }
  tbody tr:hover { background: rgba(122,140,90,0.07); }
  tbody td { padding: 10px 14px; color: #3b4a2a; }

  .badge { padding: 3px 10px; border-radius: 99px; font-size: 11px; font-weight: 600; }
  .badge-active    { background: rgba(122,140,90,0.15); color: #4a6a2a; }
  .badge-inactive  { background: rgba(180,60,60,0.10);  color: #a04040; }
  .badge-open      { background: rgba(180,60,60,0.12);  color: #a04040; }
  .badge-under     { background: rgba(180,140,60,0.15); color: #7a6a2a; }
  .badge-resolved  { background: rgba(122,140,90,0.15); color: #4a6a2a; }
  .badge-pending   { background: rgba(180,140,60,0.15); color: #7a6a2a; }
  .badge-approved  { background: rgba(122,140,90,0.15); color: #4a6a2a; }
  .badge-rejected  { background: rgba(180,60,60,0.12);  color: #a04040; }
  .badge-general   { background: rgba(122,140,90,0.15); color: #4a6a2a; }
  .badge-health    { background: rgba(60,140,180,0.12);  color: #2a6a8a; }
  .badge-safety    { background: rgba(180,140,60,0.15); color: #7a6a2a; }
  .badge-event     { background: rgba(140,60,180,0.12);  color: #6a2a8a; }
  .badge-emergency { background: rgba(180,60,60,0.12);  color: #a04040; }

  .btn-edit { padding: 5px 12px; border-radius: 7px; font-size: 11px; font-weight: 600;
      background: rgba(122,140,90,0.15); color: #4a6a2a; border: none; cursor: pointer;
      text-decoration: none; transition: background .15s; }
  .btn-edit:hover { background: rgba(122,140,90,0.3); }

  .btn-del { padding: 5px 12px; border-radius: 7px; font-size: 11px; font-weight: 600;
      background: rgba(180,60,60,0.10); color: #a04040; border: none; cursor: pointer;
      text-decoration: none; transition: background .15s; }
  .btn-del:hover { background: rgba(180,60,60,0.2); }

  .btn-approve { padding: 5px 12px; border-radius: 7px; font-size: 11px; font-weight: 600;
      background: rgba(122,140,90,0.15); color: #4a6a2a; border: none; cursor: pointer;
      text-decoration: none; transition: background .15s; }
  .btn-approve:hover { background: rgba(122,140,90,0.3); }

  .btn-reject { padding: 5px 12px; border-radius: 7px; font-size: 11px; font-weight: 600;
      background: rgba(180,60,60,0.10); color: #a04040; border: none; cursor: pointer;
      text-decoration: none; transition: background .15s; }
  .btn-reject:hover { background: rgba(180,60,60,0.2); }

  .au-pg-btn { padding: 6px 14px; border-radius: 8px; font-size: 12px; font-weight: 600;
      background: rgba(122,140,90,0.15); color: #4a6a2a; border: none; cursor: pointer; }
  .au-pg-btn:disabled { opacity: 0.4; cursor: not-allowed; }

  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-bottom: 20px; }
  .grid-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 14px; margin-bottom: 20px; }

  @media (max-width: 900px) { .grid-2, .grid-3 { grid-template-columns: 1fr; } }
  @media (max-width: 640px) { .au-g2 { grid-template-columns: 1fr; } }
`;

// Inject styles into the page
const styleTag = document.createElement('style');
styleTag.innerHTML = auStyles;
document.head.appendChild(styleTag);