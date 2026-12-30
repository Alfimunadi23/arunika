// Arunika untuk laptop: menampilkan berkas web yang ikut terpasang, tanpa internet.
const { app, BrowserWindow, protocol, net, session, Menu } = require('electron');
const path = require('path');
const { pathToFileURL } = require('url');
const WEB = path.join(__dirname, 'web');
const ASAL = 'arunika://app';
let win = null;

// Asal tetap, supaya data di localStorage selalu ditemukan lagi setelah pembaruan.
protocol.registerSchemesAsPrivileged([{ scheme: 'arunika', privileges: { standard: true, secure: true, supportFetchAPI: true } }]);
app.setAppUserModelId('id.arunika.laptop');

if (!app.requestSingleInstanceLock()) app.quit();
else {
  app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.show(); win.focus(); } });
  app.whenReady().then(() => {
    protocol.handle('arunika', async q => {
      const u = new URL(q.url);
      const f = path.normalize(path.join(WEB, decodeURIComponent(u.pathname === '/' ? '/index.html' : u.pathname)));
      if (u.host !== 'app' || !f.startsWith(WEB + path.sep)) return new Response('Tidak ditemukan', { status: 404 });
      try { return await net.fetch(pathToFileURL(f).toString()); } catch { return new Response('Tidak ditemukan', { status: 404 }); }
    });
    const boleh = new Set(['notifications', 'fullscreen', 'clipboard-sanitized-write']);
    session.defaultSession.setPermissionRequestHandler((w, izin, jawab) => jawab(boleh.has(izin)));
    session.defaultSession.setPermissionCheckHandler((w, izin) => boleh.has(izin));
    // Menu bawaan disembunyikan, tetapi salin, tempel, dan perbesar tetap jalan.
    Menu.setApplicationMenu(Menu.buildFromTemplate([
      ...(process.platform === 'darwin' ? [{ role: 'appMenu' }] : []),
      { label: 'Edit', submenu: [{ role: 'undo', label: 'Urungkan' }, { role: 'redo', label: 'Ulangi' }, { type: 'separator' }, { role: 'cut', label: 'Potong' }, { role: 'copy', label: 'Salin' }, { role: 'paste', label: 'Tempel' }, { role: 'selectAll', label: 'Pilih semua' }] },
      { label: 'Tampilan', submenu: [{ role: 'zoomIn', label: 'Perbesar' }, { role: 'zoomOut', label: 'Perkecil' }, { role: 'resetZoom', label: 'Ukuran asli' }, { role: 'togglefullscreen', label: 'Layar penuh' }] }]));
    buka();
    app.on('activate', () => { if (!win) buka(); });
  });
  app.on('window-all-closed', () => app.quit());
}

function buka() {
  win = new BrowserWindow({ width: 1280, height: 820, minWidth: 380, minHeight: 480, show: false, backgroundColor: '#eee8db', autoHideMenuBar: true, title: 'Arunika', icon: path.join(WEB, 'ikon', '512.png'),
    webPreferences: { contextIsolation: true, sandbox: true, nodeIntegration: false, spellcheck: false, autoplayPolicy: 'no-user-gesture-required', backgroundThrottling: false } }); // timer tetap tepat saat jendela diperkecil
  win.once('ready-to-show', () => { win.maximize(); win.show(); }); // langsung memenuhi layar, berapa pun ukurannya
  win.on('close', () => session.defaultSession.flushStorageData()); // perubahan terakhir ditulis dulu sebelum aplikasi tutup
  win.on('closed', () => { win = null; });
  win.webContents.setWindowOpenHandler(() => ({ action: 'deny' }));
  win.webContents.on('will-navigate', (e, u) => { if (!u.startsWith(ASAL + '/')) e.preventDefault(); });
  win.loadURL(ASAL + '/');
}
