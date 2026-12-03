/**
 * =====================================================================
 *  QUINIENTOS · TALLER SABER 11 — BACKEND (Google Apps Script)
 *  Base de datos: Google Sheets "QUINIENTOS ICFES"
 *
 *  Hojas (se crean solas con setupQuinientos):
 *    Users        → profesores que pueden entrar
 *    Questions    → preguntas propias de los profes (banco compartido)
 *    Collections  → colecciones ordenadas de preguntas para juegos/clases
 *    Class_Log    → diario de clases ("Marcar como dictado")
 *    Game_Scores  → resultados de Millonario, Tablero, Ruleta y Duelo
 *    Simulacros   → resultados de simulacros por grupo
 *
 *  Endpoints (sin CORS: el front manda el body como texto plano):
 *    GET   ?action=ping
 *    GET   ?action=bootstrap&token=…   (preguntas + colecciones en 1 llamada)
 *    GET   ?action=questions|collections|log|scores|simulacros&token=…
 *    POST  { action: login | password_change | question_save | question_bulk | question_delete |
 *            collection_save | collection_delete | log_save | score_save | simulacro_save, … }
 *
 *  PASOS RÁPIDOS:
 *   1) Crea una Google Sheet llamada "QUINIENTOS ICFES" → Extensiones → Apps Script.
 *   2) Pega TODO este archivo en Code.gs y guarda.
 *   3) Ejecuta la función setupQuinientos() UNA vez (acepta los permisos).
 *   4) Implementar → Nueva implementación → Aplicación web
 *        Ejecutar como: Yo · Quién tiene acceso: Cualquier usuario.
 *   5) Copia la URL que termina en /exec y pégala en src/api.js (SCRIPT_URL)
 *      o en Vercel como variable VITE_SCRIPT_URL.
 *   ⚠️ Cada vez que cambies este código: Implementar → Gestionar implementaciones →
 *      editar (lápiz) → Versión: "Nueva versión" → Implementar. (La URL no cambia.)
 * =====================================================================
 */

/* Si el script está VINCULADO a la hoja (Extensiones → Apps Script) deja esto vacío.
   Si es un proyecto independiente, pega aquí el ID de la Google Sheet. */
const SHEET_ID = '';
const ss = SHEET_ID ? SpreadsheetApp.openById(SHEET_ID) : SpreadsheetApp.getActiveSpreadsheet();

const TOKEN_DAYS = 7;
const AREAS = ['mat', 'lec', 'soc', 'cie', 'ing', 'unal'];

const SCHEMA = {
  Users:       ['User_Id', 'Nombre', 'Email', 'Password', 'Rol', 'Areas', 'Activo', 'Ultimo_Login', 'Creado'],
  Questions:   ['Id', 'Area', 'Competencia', 'Tema', 'Nivel', 'Contexto', 'Pregunta', 'Opcion_A', 'Opcion_B', 'Opcion_C', 'Opcion_D', 'Correcta', 'Explicacion', 'Tip', 'Etiquetas', 'Autor', 'Activa', 'Creado', 'Actualizado'],
  Collections: ['Id', 'Nombre', 'Area', 'Descripcion', 'Items_JSON', 'Color', 'Email', 'Compartida', 'Creado', 'Actualizado'],
  Class_Log:   ['Id', 'Fecha', 'Email', 'Area', 'Tema', 'Recurso', 'Notas'],
  Game_Scores: ['Id', 'Fecha', 'Email', 'Juego', 'Area', 'Equipo', 'Puntos', 'Detalle_JSON'],
  Simulacros:  ['Id', 'Fecha', 'Email', 'Grupo', 'Areas', 'Preguntas', 'Correctas', 'Puntaje', 'Detalle_JSON'],
};

const COLORS = { Users: '#1f2328', Questions: '#c93b3b', Collections: '#2b59c3', Class_Log: '#17866b', Game_Scores: '#f2b705', Simulacros: '#6b4fbb' };

/* =====================================================================
   SETUP: crea hojas, encabezados, formato, validaciones y usuario demo
   ▶ Ejecuta esta función UNA vez desde el editor.
   ===================================================================== */
function setupQuinientos() {
  Object.keys(SCHEMA).forEach(function (name) {
    const headers = SCHEMA[name];
    let sh = ss.getSheetByName(name);
    if (!sh) sh = ss.insertSheet(name);

    // encabezados (si faltan columnas, las agrega al final sin borrar datos)
    const lastCol = Math.max(sh.getLastColumn(), 1);
    const current = sh.getRange(1, 1, 1, lastCol).getValues()[0].map(String);
    if (!current[0]) {
      sh.getRange(1, 1, 1, headers.length).setValues([headers]);
    } else {
      headers.forEach(function (h) {
        if (current.indexOf(h) === -1) sh.getRange(1, sh.getLastColumn() + 1).setValue(h);
      });
    }
    const n = sh.getLastColumn();
    sh.getRange(1, 1, 1, n)
      .setFontWeight('bold').setFontColor(name === 'Game_Scores' ? '#1f2328' : '#ffffff')
      .setBackground(COLORS[name]).setHorizontalAlignment('center');
    sh.setFrozenRows(1);
    sh.setRowHeight(1, 32);
    sh.getRange('A:A').setNumberFormat('@'); // IDs como texto
  });

  // ---------- Users ----------
  const u = ss.getSheetByName('Users');
  const uh = SCHEMA.Users;
  u.setColumnWidth(uh.indexOf('Nombre') + 1, 200);
  u.setColumnWidth(uh.indexOf('Email') + 1, 240);
  u.getRange(2, uh.indexOf('Password') + 1, 500, 1).setNumberFormat('@');
  u.getRange(2, uh.indexOf('Rol') + 1, 500, 1).setDataValidation(
    SpreadsheetApp.newDataValidation().requireValueInList(['teacher', 'admin'], true).build());
  u.getRange(2, uh.indexOf('Activo') + 1, 500, 1).setDataValidation(
    SpreadsheetApp.newDataValidation().requireValueInList(['TRUE', 'FALSE'], true).setAllowInvalid(true).build());
  if (u.getLastRow() < 2) {
    u.appendRow(['U001', 'Profe Demo', 'profe@quinientos.app', 'icfes500', 'admin', 'mat,lec,soc,cie,ing', true, '', new Date()]);
  }

  // ---------- Questions ----------
  const q = ss.getSheetByName('Questions');
  const qh = SCHEMA.Questions;
  q.setColumnWidth(qh.indexOf('Contexto') + 1, 260);
  q.setColumnWidth(qh.indexOf('Pregunta') + 1, 380);
  ['Opcion_A', 'Opcion_B', 'Opcion_C', 'Opcion_D'].forEach(function (c) { q.setColumnWidth(qh.indexOf(c) + 1, 170); });
  q.setColumnWidth(qh.indexOf('Explicacion') + 1, 260);
  q.setColumnWidth(qh.indexOf('Tip') + 1, 240);
  q.getRange(2, qh.indexOf('Area') + 1, 3000, 1).setDataValidation(
    SpreadsheetApp.newDataValidation().requireValueInList(AREAS, true).setHelpText('mat · lec · soc · cie · ing · unal').build());
  q.getRange(2, qh.indexOf('Nivel') + 1, 3000, 1).setDataValidation(
    SpreadsheetApp.newDataValidation().requireValueInList(['1', '2', '3'], true).setHelpText('1 = Básico · 2 = Medio · 3 = Avanzado').build());
  q.getRange(2, qh.indexOf('Correcta') + 1, 3000, 1).setDataValidation(
    SpreadsheetApp.newDataValidation().requireValueInList(['A', 'B', 'C', 'D'], true).build());
  q.getRange(2, qh.indexOf('Activa') + 1, 3000, 1).setDataValidation(
    SpreadsheetApp.newDataValidation().requireValueInList(['TRUE', 'FALSE'], true).setAllowInvalid(true).build());
  q.getRange(2, qh.indexOf('Pregunta') + 1, 3000, 1).setWrap(true);
  if (q.getLastRow() < 2) {
    q.appendRow(['Q-EJEMPLO', 'mat', 'FE', 'm-porc', 2, '', 'Un celular de $ 800.000 sube 10 % y luego baja 10 %. ¿Cuál es su precio final?', '$ 800.000', '$ 792.000', '$ 880.000', '$ 720.000', 'B',
      '800.000 × 1,1 × 0,9 = 792.000. Los porcentajes sucesivos se multiplican.', 'Subir y bajar el mismo % nunca regresa al precio inicial.', 'porcentajes', 'profe@quinientos.app', true, new Date(), new Date()]);
  }

  // ---------- Collections & otras ----------
  const c = ss.getSheetByName('Collections');
  c.setColumnWidth(SCHEMA.Collections.indexOf('Nombre') + 1, 220);
  c.setColumnWidth(SCHEMA.Collections.indexOf('Items_JSON') + 1, 320);
  ss.getSheetByName('Class_Log').setColumnWidth(SCHEMA.Class_Log.indexOf('Notas') + 1, 360);
  ss.getSheetByName('Game_Scores').setColumnWidth(SCHEMA.Game_Scores.indexOf('Detalle_JSON') + 1, 260);
  ss.getSheetByName('Simulacros').setColumnWidth(SCHEMA.Simulacros.indexOf('Detalle_JSON') + 1, 320);

  // borra la "Hoja 1" vacía si existe
  ['Hoja 1', 'Sheet1', 'Hoja1'].forEach(function (nm) {
    const s = ss.getSheetByName(nm);
    if (s && s.getLastRow() === 0 && ss.getSheets().length > 1) ss.deleteSheet(s);
  });
  clearCache_();
  Logger.log('✅ QUINIENTOS listo. Usuario demo: profe@quinientos.app / icfes500 (cámbialo en la hoja Users).');
}

/* =====================================================================
   HELPERS
   ===================================================================== */
function json_(data) {
  return ContentService.createTextOutput(JSON.stringify(data)).setMimeType(ContentService.MimeType.JSON);
}
function sheet_(name) {
  const sh = ss.getSheetByName(name);
  if (!sh) throw new Error('Falta la hoja "' + name + '". Ejecuta setupQuinientos().');
  return sh;
}
function headers_(sh) {
  return sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0].map(function (h) { return String(h).trim(); });
}
function rows_(name) {
  const sh = sheet_(name);
  if (sh.getLastRow() < 2) return [];
  const values = sh.getDataRange().getValues();
  const h = values[0].map(function (x) { return String(x).trim(); });
  const out = [];
  for (let r = 1; r < values.length; r++) {
    if (values[r].every(function (c) { return c === '' || c === null; })) continue;
    const o = { _row: r + 1 };
    h.forEach(function (k, i) { if (k) o[k] = values[r][i] instanceof Date ? values[r][i].toISOString() : values[r][i]; });
    out.push(o);
  }
  return out;
}
function append_(name, obj) {
  const sh = sheet_(name);
  const h = headers_(sh);
  sh.appendRow(h.map(function (k) { return obj[k] === undefined ? '' : obj[k]; }));
}
function newId_(prefix) {
  return prefix + Date.now().toString(36).toUpperCase() + Math.floor(Math.random() * 1296).toString(36).toUpperCase();
}
function sha256_(s) {
  const bytes = Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, String(s), Utilities.Charset.UTF_8);
  return bytes.map(function (b) { return ('0' + (b & 0xff).toString(16)).slice(-2); }).join('');
}
function truthy_(v) { return !(v === false || String(v).toUpperCase() === 'FALSE'); }
function strip_(o) { delete o._row; return o; }

/* ---------- caché (Apps Script es lento leyendo hojas: guardamos el JSON 10 min) ---------- */
function cacheGet_(key) {
  const c = CacheService.getScriptCache();
  const n = Number(c.get(key + ':n') || 0);
  if (!n) return null;
  const parts = c.getAll(Array.from({ length: n }, function (_, i) { return key + ':' + i; }));
  let s = '';
  for (let i = 0; i < n; i++) { const p = parts[key + ':' + i]; if (p == null) return null; s += p; }
  try { return JSON.parse(s); } catch (e) { return null; }
}
function cachePut_(key, data) {
  const c = CacheService.getScriptCache();
  const s = JSON.stringify(data);
  const size = 90000, n = Math.ceil(s.length / size) || 1;
  const obj = {};
  for (let i = 0; i < n; i++) obj[key + ':' + i] = s.substr(i * size, size);
  obj[key + ':n'] = String(n);
  try { c.putAll(obj, 600); } catch (e) { /* demasiado grande: sin caché */ }
}
function clearCache_() {
  const c = CacheService.getScriptCache();
  ['qs', 'cols'].forEach(function (k) { c.remove(k + ':n'); });
}

function questions_() {
  const cached = cacheGet_('qs');
  if (cached) return cached;
  const qs = rows_('Questions').filter(function (q) { return q.Pregunta && truthy_(q.Activa); }).map(strip_);
  cachePut_('qs', qs);
  return qs;
}
function collections_(email) {
  let all = cacheGet_('cols');
  if (!all) { all = rows_('Collections').map(strip_); cachePut_('cols', all); }
  const me = String(email).toLowerCase();
  return all.filter(function (c) { return String(c.Email).toLowerCase() === me || truthy_(c.Compartida) && String(c.Compartida) !== ''; });
}

/* ---------- sesiones (tokens de 7 días en Script Properties) ---------- */
function createToken_(user) {
  const token = Utilities.getUuid();
  PropertiesService.getScriptProperties().setProperty('QN_' + token, JSON.stringify({
    email: user.Email, nombre: user.Nombre, rol: user.Rol || 'teacher', exp: Date.now() + TOKEN_DAYS * 864e5,
  }));
  return token;
}
function session_(token) {
  if (!token) return null;
  const props = PropertiesService.getScriptProperties();
  const raw = props.getProperty('QN_' + token);
  if (!raw) return null;
  const s = JSON.parse(raw);
  if (Date.now() > s.exp) { props.deleteProperty('QN_' + token); return null; }
  return s;
}
const NO_SESSION = { status: 'error', message: 'Sesión expirada (token). Cierra sesión y vuelve a entrar.' };

/* =====================================================================
   GET
   ===================================================================== */
function doGet(e) {
  try {
    const p = e.parameter || {};
    if (!p.action || p.action === 'ping') return json_({ status: 'success', app: 'Quinientos · Taller Saber 11', time: new Date() });

    const s = session_(p.token);
    if (!s) return json_(NO_SESSION);

    if (p.action === 'bootstrap') return json_({ status: 'success', questions: questions_(), collections: collections_(s.email) });
    if (p.action === 'questions') return json_({ status: 'success', questions: questions_() });
    if (p.action === 'collections') return json_({ status: 'success', collections: collections_(s.email) });

    if (p.action === 'log') {
      const log = rows_('Class_Log').filter(function (l) { return String(l.Email).toLowerCase() === String(s.email).toLowerCase(); }).map(strip_);
      return json_({ status: 'success', log: log.slice(-60) });
    }
    if (p.action === 'scores') return json_({ status: 'success', scores: rows_('Game_Scores').map(strip_).slice(-150) });
    if (p.action === 'simulacros') {
      const sm = rows_('Simulacros').filter(function (l) { return s.rol === 'admin' || String(l.Email).toLowerCase() === String(s.email).toLowerCase(); }).map(strip_);
      return json_({ status: 'success', simulacros: sm.slice(-150) });
    }
    return json_({ status: 'error', message: 'Acción desconocida' });
  } catch (err) {
    return json_({ status: 'error', message: err.message });
  }
}

/* =====================================================================
   POST
   ===================================================================== */
function doPost(e) {
  try {
    const p = JSON.parse(e.postData.contents || '{}');

    /* ---------- LOGIN ---------- */
    if (p.action === 'login') {
      const email = String(p.email || '').trim().toLowerCase();
      const pass = String(p.password || '');
      const user = rows_('Users').find(function (u) { return String(u.Email).trim().toLowerCase() === email; });
      const stored = user ? String(user.Password) : '';
      const ok = user && (stored === pass || stored === 'sha256:' + sha256_(pass));
      if (!ok) return json_({ status: 'error', message: 'Correo o contraseña incorrectos.' });
      if (!truthy_(user.Activo)) return json_({ status: 'error', message: 'Este usuario está inactivo.' });
      const sh = sheet_('Users');
      const col = headers_(sh).indexOf('Ultimo_Login') + 1;
      if (col > 0) sh.getRange(user._row, col).setValue(new Date());
      return json_({
        status: 'success', token: createToken_(user),
        user: { Nombre: user.Nombre, Email: user.Email, Rol: user.Rol || 'teacher', Areas: String(user.Areas || AREAS.join(',')) },
      });
    }

    const s = session_(p.token);
    if (!s) return json_(NO_SESSION);

    const lock = LockService.getScriptLock();
    if (!lock.tryLock(15000)) return json_({ status: 'error', message: 'Servidor ocupado, intenta de nuevo.' });
    try {
      /* ---------- CAMBIAR CONTRASEÑA ---------- */
      if (p.action === 'password_change') {
        const sh = sheet_('Users'); const h = headers_(sh);
        const user = rows_('Users').find(function (u) { return String(u.Email).toLowerCase() === String(s.email).toLowerCase(); });
        if (!user) return json_({ status: 'error', message: 'Usuario no encontrado.' });
        const stored = String(user.Password);
        if (!(stored === String(p.old || '') || stored === 'sha256:' + sha256_(p.old || ''))) return json_({ status: 'error', message: 'La contraseña actual no coincide.' });
        if (String(p.nueva || '').length < 6) return json_({ status: 'error', message: 'La nueva contraseña debe tener al menos 6 caracteres.' });
        sh.getRange(user._row, h.indexOf('Password') + 1).setValue('sha256:' + sha256_(p.nueva));
        return json_({ status: 'success' });
      }

      /* ---------- GUARDAR / EDITAR PREGUNTA ---------- */
      if (p.action === 'question_save') {
        const q = clean_(p.question || {}, s);
        if (!q.Pregunta) return json_({ status: 'error', message: 'Escribe la pregunta.' });
        const sh = sheet_('Questions'); const h = headers_(sh);
        if (q.Id) {
          const found = rows_('Questions').find(function (r) { return String(r.Id) === String(q.Id); });
          if (found) {
            if (s.rol !== 'admin' && String(found.Autor).toLowerCase() !== String(s.email).toLowerCase()) return json_({ status: 'error', message: 'Solo el autor puede editar esta pregunta.' });
            q.Autor = found.Autor || s.email;
            const merged = h.map(function (k) { return q[k] !== undefined && q[k] !== '' ? q[k] : (found[k] === undefined ? '' : found[k]); });
            ['Contexto', 'Tip', 'Explicacion', 'Etiquetas', 'Opcion_C', 'Opcion_D'].forEach(function (k) { if (h.indexOf(k) >= 0 && q[k] !== undefined) merged[h.indexOf(k)] = q[k]; });
            merged[h.indexOf('Actualizado')] = new Date();
            sh.getRange(found._row, 1, 1, h.length).setValues([merged]);
            clearCache_();
            return json_({ status: 'success', question: q });
          }
        }
        q.Id = newId_('Q'); q.Creado = new Date(); q.Actualizado = new Date(); q.Activa = true;
        append_('Questions', q);
        clearCache_();
        return json_({ status: 'success', question: q });
      }

      /* ---------- PEGAR MUCHAS PREGUNTAS ---------- */
      if (p.action === 'question_bulk') {
        const list = (p.questions || []).slice(0, 400).map(function (x) { return clean_(x, s); }).filter(function (x) { return x.Pregunta && x.Opcion_A && x.Opcion_B; });
        if (!list.length) return json_({ status: 'error', message: 'No hay preguntas válidas.' });
        const sh = sheet_('Questions'); const h = headers_(sh); const now = new Date();
        const rows = list.map(function (q, i) {
          q.Id = newId_('Q') + i; q.Creado = now; q.Actualizado = now; q.Activa = true;
          return h.map(function (k) { return q[k] === undefined ? '' : q[k]; });
        });
        sh.getRange(sh.getLastRow() + 1, 1, rows.length, h.length).setValues(rows);
        clearCache_();
        return json_({ status: 'success', saved: rows.length, ids: list.map(function (q) { return q.Id; }) });
      }

      /* ---------- BORRAR PREGUNTA ---------- */
      if (p.action === 'question_delete') {
        const found = rows_('Questions').find(function (r) { return String(r.Id) === String(p.id); });
        if (!found) return json_({ status: 'error', message: 'Pregunta no encontrada.' });
        if (s.rol !== 'admin' && String(found.Autor).toLowerCase() !== String(s.email).toLowerCase()) return json_({ status: 'error', message: 'Solo el autor puede borrarla.' });
        sheet_('Questions').deleteRow(found._row);
        clearCache_();
        return json_({ status: 'success' });
      }

      /* ---------- COLECCIONES ---------- */
      if (p.action === 'collection_save') {
        const c = p.collection || {};
        const items = (c.items || c.Items || []).map(String).slice(0, 300);
        const obj = {
          Id: c.Id ? String(c.Id) : '', Nombre: String(c.Nombre || 'Sin nombre').slice(0, 80), Area: String(c.Area || '').slice(0, 20),
          Descripcion: String(c.Descripcion || '').slice(0, 300), Items_JSON: JSON.stringify(items), Color: String(c.Color || '').slice(0, 12),
          Compartida: c.Compartida ? true : false,
        };
        const sh = sheet_('Collections'); const h = headers_(sh);
        if (obj.Id) {
          const found = rows_('Collections').find(function (r) { return String(r.Id) === obj.Id; });
          if (found) {
            if (s.rol !== 'admin' && String(found.Email).toLowerCase() !== String(s.email).toLowerCase()) return json_({ status: 'error', message: 'Solo quien creó la colección puede editarla.' });
            obj.Email = found.Email; obj.Creado = found.Creado; obj.Actualizado = new Date();
            sh.getRange(found._row, 1, 1, h.length).setValues([h.map(function (k) { return obj[k] === undefined ? (found[k] === undefined ? '' : found[k]) : obj[k]; })]);
            clearCache_();
            return json_({ status: 'success', collection: obj });
          }
        }
        obj.Id = newId_('C'); obj.Email = s.email; obj.Creado = new Date(); obj.Actualizado = new Date();
        append_('Collections', obj);
        clearCache_();
        return json_({ status: 'success', collection: obj });
      }
      if (p.action === 'collection_delete') {
        const found = rows_('Collections').find(function (r) { return String(r.Id) === String(p.id); });
        if (!found) return json_({ status: 'error', message: 'Colección no encontrada.' });
        if (s.rol !== 'admin' && String(found.Email).toLowerCase() !== String(s.email).toLowerCase()) return json_({ status: 'error', message: 'Solo quien la creó puede borrarla.' });
        sheet_('Collections').deleteRow(found._row);
        clearCache_();
        return json_({ status: 'success' });
      }

      /* ---------- DIARIO DE CLASE ---------- */
      if (p.action === 'log_save') {
        const en = p.entry || {};
        append_('Class_Log', {
          Id: newId_('L'), Fecha: new Date(), Email: s.email, Area: String(en.Area || '').slice(0, 10),
          Tema: String(en.Tema || '').slice(0, 120), Recurso: String(en.Recurso || '').slice(0, 60), Notas: String(en.Notas || '').slice(0, 1000),
        });
        return json_({ status: 'success' });
      }

      /* ---------- PUNTAJES DE JUEGOS ---------- */
      if (p.action === 'score_save') {
        const sc = p.score || {};
        append_('Game_Scores', {
          Id: newId_('S'), Fecha: new Date(), Email: s.email, Juego: String(sc.Juego || ''), Area: String(sc.Area || '').slice(0, 40),
          Equipo: String(sc.Equipo || '').slice(0, 60), Puntos: Number(sc.Puntos) || 0, Detalle_JSON: String(sc.Detalle_JSON || '').slice(0, 2000),
        });
        return json_({ status: 'success' });
      }

      /* ---------- SIMULACROS ---------- */
      if (p.action === 'simulacro_save') {
        const sm = p.simulacro || {};
        append_('Simulacros', {
          Id: newId_('M'), Fecha: new Date(), Email: s.email, Grupo: String(sm.Grupo || '').slice(0, 60), Areas: String(sm.Areas || '').slice(0, 40),
          Preguntas: Number(sm.Preguntas) || 0, Correctas: Number(sm.Correctas) || 0, Puntaje: Number(sm.Puntaje) || 0, Detalle_JSON: String(sm.Detalle_JSON || '').slice(0, 4000),
        });
        return json_({ status: 'success' });
      }

      return json_({ status: 'error', message: 'Acción desconocida' });
    } finally {
      lock.releaseLock();
    }
  } catch (err) {
    return json_({ status: 'error', message: err.message });
  }
}

/* limpia y valida una pregunta que viene del front */
function clean_(x, s) {
  const L = String(x.Correcta || 'A').trim().toUpperCase().charAt(0);
  const area = AREAS.indexOf(String(x.Area || '').toLowerCase()) >= 0 ? String(x.Area).toLowerCase() : 'mat';
  return {
    Id: x.Id ? String(x.Id) : '',
    Area: area,
    Competencia: String(x.Competencia || '').slice(0, 6),
    Tema: String(x.Tema || '').slice(0, 80),
    Nivel: Math.min(3, Math.max(1, Number(x.Nivel) || 2)),
    Contexto: String(x.Contexto || '').slice(0, 3000),
    Pregunta: String(x.Pregunta || '').trim().slice(0, 900),
    Opcion_A: String(x.Opcion_A || '').slice(0, 300),
    Opcion_B: String(x.Opcion_B || '').slice(0, 300),
    Opcion_C: String(x.Opcion_C || '').slice(0, 300),
    Opcion_D: String(x.Opcion_D || '').slice(0, 300),
    Correcta: 'ABCD'.indexOf(L) >= 0 ? L : 'A',
    Explicacion: String(x.Explicacion || '').slice(0, 800),
    Tip: String(x.Tip || '').slice(0, 400),
    Etiquetas: String(x.Etiquetas || '').slice(0, 120),
    Autor: s.email,
  };
}

/* =====================================================================
   UTILIDADES MANUALES (ejecútalas desde el editor cuando las necesites)
   ===================================================================== */
/* Convierte todas las contraseñas en texto plano de Users a SHA-256 (recomendado) */
function hashPasswords() {
  const sh = sheet_('Users'); const h = headers_(sh);
  const col = h.indexOf('Password') + 1; const n = sh.getLastRow() - 1;
  if (n < 1) return;
  const vals = sh.getRange(2, col, n, 1).getValues();
  const out = vals.map(function (r) { const v = String(r[0]); return [v && v.indexOf('sha256:') !== 0 ? 'sha256:' + sha256_(v) : v]; });
  sh.getRange(2, col, n, 1).setValues(out);
  Logger.log('🔒 Contraseñas convertidas: ' + n);
}
/* Borra todas las sesiones guardadas (obliga a todos a volver a entrar) */
function clearSessions() {
  const props = PropertiesService.getScriptProperties(); const all = props.getProperties(); let n = 0;
  Object.keys(all).forEach(function (k) { if (k.indexOf('QN_') === 0) { props.deleteProperty(k); n++; } });
  Logger.log('Sesiones borradas: ' + n);
}
/* Vacía la caché si editaste la hoja a mano y quieres ver los cambios ya */
function limpiarCache() { clearCache_(); Logger.log('Caché limpia'); }
/* Prueba rápida desde el editor: muestra cuántas filas tiene cada hoja */
function testQuinientos() {
  Object.keys(SCHEMA).forEach(function (n) { Logger.log(n + ': ' + rows_(n).length + ' filas'); });
}
