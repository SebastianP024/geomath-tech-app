"""
============================================================================
GEOMATH TECH v6.0 — SINCRONIZACIÓN AUTOMÁTICA EN SEGUNDO PLANO
============================================================================
"""

import json
import threading
import time
import urllib.parse
import urllib.request

FIREBASE_URL = "https://geomath-tech-app-default-rtdb.firebaseio.com/"


def ensure_account_schema(acc: dict) -> dict:
    """Garantiza que todos los campos dinámicos existan tras leer JSON de Firebase."""
    if not isinstance(acc, dict):
        return acc
    acc.setdefault("name", "Usuario")
    acc.setdefault("pin", "1234")
    acc.setdefault("role", "Estudiante")
    acc.setdefault("grade", "6°")
    acc.setdefault("class_name", "")
    acc.setdefault("class_code", "")
    acc.setdefault("teacher_user", "")
    acc.setdefault("xp", 0)
    if not isinstance(acc.get("mastered"), list):
        acc["mastered"] = []
    if not isinstance(acc.get("failed"), list):
        acc["failed"] = []
    if not isinstance(acc.get("attempts"), dict):
        acc["attempts"] = {}
    if not isinstance(acc.get("exercise_progress"), dict):
        acc["exercise_progress"] = {}
    acc.setdefault("quick_done", False)
    acc.setdefault("quick_score", 0)
    acc.setdefault("updated_at", 0.0)
    return acc


def _http_json(url: str, method: str = "GET", payload=None, timeout: int = 7):
    data = None
    headers = {"Content-Type": "application/json"}
    if payload is not None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8")
        return json.loads(raw) if raw else None


class AutoSyncManager:
    def __init__(self, state: dict, save_cb, on_remote_update=None, interval_sec: int = 12):
        self.state = state
        self.save_cb = save_cb
        self.on_remote_update = on_remote_update
        self.interval_sec = interval_sec
        self._lock = threading.Lock()
        self._wake_event = threading.Event()
        self._running = False
        self.online = False
        self.last_sync_ts = 0.0

    def start(self):
        if self._running:
            return
        self._running = True
        threading.Thread(target=self._worker, daemon=True).start()

    def trigger_now(self):
        self._wake_event.set()

    def status_label(self) -> str:
        pending = len(self.state.get("pending_push", [])) + len(self.state.get("pending_delete", []))
        if self.online and pending == 0:
            return "Nube sincronizada"
        if pending > 0:
            return f"Guardado local ({pending} pendiente)"
        return "Modo sin conexión activo"

    def _base_node(self) -> str:
        base = (self.state.get("firebase_url") or FIREBASE_URL).rstrip("/")
        return f"{base}/geomath_accounts"

    def _worker(self):
        time.sleep(0.8)
        while self._running:
            self.sync_once()
            self._wake_event.wait(timeout=self.interval_sec)
            self._wake_event.clear()

    def sync_once(self):
        with self._lock:
            changed_ui = False
            base_node = self._base_node()

            # 1. Procesar eliminaciones pendientes
            for del_user in list(self.state.get("pending_delete", [])):
                try:
                    safe_key = urllib.parse.quote(del_user, safe="")
                    _http_json(f"{base_node}/{safe_key}.json", method="DELETE")
                    self.state["pending_delete"].remove(del_user)
                    self.online = True
                except Exception:
                    self.online = False
                    return

            # 2. Subir cuentas modificadas localmente
            for push_user in list(self.state.get("pending_push", [])):
                acc = self.state.get("accounts", {}).get(push_user)
                if not acc:
                    self.state["pending_push"].remove(push_user)
                    continue
                try:
                    ensure_account_schema(acc)
                    safe_key = urllib.parse.quote(push_user, safe="")
                    _http_json(f"{base_node}/{safe_key}.json", method="PUT", payload=acc)
                    self.state["pending_push"].remove(push_user)
                    self.online = True
                except Exception:
                    self.online = False
                    return

            # 3. Descargar y fusionar cambios remotos
            try:
                remote = _http_json(f"{base_node}.json", method="GET")
                self.online = True
                self.last_sync_ts = time.time()
                if isinstance(remote, dict):
                    local_accs = self.state.setdefault("accounts", {})
                    for uname, r_acc in remote.items():
                        if not isinstance(r_acc, dict):
                            continue
                        if uname in self.state.get("pending_delete", []):
                            continue
                        ensure_account_schema(r_acc)
                        l_acc = local_accs.get(uname)
                        if l_acc is None:
                            local_accs[uname] = r_acc
                            changed_ui = True
                        else:
                            ensure_account_schema(l_acc)
                            if float(r_acc.get("updated_at", 0)) > float(l_acc.get("updated_at", 0)) + 0.5:
                                local_accs[uname] = r_acc
                                changed_ui = True

                    # Si hay cuentas locales que aún no existen en la nube, subirlas
                    for uname, l_acc in local_accs.items():
                        if uname not in remote and uname not in self.state.get("pending_push", []):
                            self.state["pending_push"].append(uname)

                if changed_ui:
                    self.save_cb()
                    if callable(self.on_remote_update):
                        try:
                            self.on_remote_update()
                        except Exception:
                            pass
                elif self.state.get("pending_push") or self.state.get("pending_delete"):
                    self.save_cb()
            except Exception:
                self.online = False