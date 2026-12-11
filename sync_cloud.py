"""
============================================================================
GEOMATH TECH v6.0 — PERSISTENCIA DE AULA, PREFERENCIAS DUA Y SINCRONIZACIÓN
============================================================================
"""

import base64
import datetime
import json
import os
import platform
import subprocess
import threading
import urllib.request
import zlib

LOCAL_DB_FILE = "geomath_mobile_data.json"
FIREBASE_DB_URL = "https://geomath-tech-default-rtdb.firebaseio.com"

DEFAULT_A11Y_PREFS = {
    "font_scale": 1.0,
    "easy_read": False,
    "high_contrast": False,
    "simple_canvas": False,
    "voice_readout": False,
}


def _now_iso() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def _sanitize_key(raw: str) -> str:
    cleaned = "".join(ch if ch.isalnum() or ch in ("_", "-") else "_" for ch in raw.strip().lower())
    return cleaned or "estudiante"


def load_local_db() -> dict:
    if not os.path.exists(LOCAL_DB_FILE):
        return {"active_user": "", "users": {}}
    try:
        with open(LOCAL_DB_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            return {"active_user": "", "users": {}}
        data.setdefault("active_user", "")
        data.setdefault("users", {})
        return data
    except Exception:
        return {"active_user": "", "users": {}}


def save_local_db(db: dict) -> None:
    try:
        with open(LOCAL_DB_FILE, "w", encoding="utf-8") as f:
            json.dump(db, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def _normalize_user_record(username: str, raw: dict | None = None) -> dict:
    rec = dict(raw) if isinstance(raw, dict) else {}
    rec.pop("points", None)
    rec.pop("xp", None)
    rec.pop("badges", None)

    a11y = dict(DEFAULT_A11Y_PREFS)
    if isinstance(rec.get("a11y_prefs"), dict):
        a11y.update({k: v for k, v in rec["a11y_prefs"].items() if k in DEFAULT_A11Y_PREFS})

    return {
        "username": rec.get("username") or username.strip() or "estudiante",
        "role": rec.get("role", "student"),
        "grade": rec.get("grade", "6°"),
        "class_code": rec.get("class_code", ""),
        "pin": rec.get("pin", ""),
        "completed_exercises": rec.get("completed_exercises", {}) if isinstance(rec.get("completed_exercises"), dict) else {},
        "completed_modules": rec.get("completed_modules", []) if isinstance(rec.get("completed_modules"), list) else [],
        "attempts_by_module": rec.get("attempts_by_module", {}) if isinstance(rec.get("attempts_by_module"), dict) else {},
        "error_patterns": rec.get("error_patterns", {}) if isinstance(rec.get("error_patterns"), dict) else {},
        "a11y_prefs": a11y,
        "updated_at": rec.get("updated_at") or _now_iso(),
    }


def get_or_create_user(
    username: str,
    role: str = "student",
    grade: str = "6°",
    class_code: str = "",
    pin: str = "",
) -> dict:
    db = load_local_db()
    key = _sanitize_key(username)
    existing = db["users"].get(key)
    user = _normalize_user_record(username, existing)
    if not existing:
        user["role"] = role
        user["grade"] = grade
        user["class_code"] = class_code.strip().upper()
        user["pin"] = pin.strip()
    db["active_user"] = key
    db["users"][key] = user
    save_local_db(db)
    return user


def get_active_user() -> dict:
    db = load_local_db()
    active_key = db.get("active_user") or "estudiante"
    if active_key in db["users"]:
        user = _normalize_user_record(active_key, db["users"][active_key])
        db["users"][active_key] = user
        save_local_db(db)
        return user
    return get_or_create_user("estudiante")


def save_user_profile(user: dict, background_sync: bool = True) -> dict:
    db = load_local_db()
    clean = _normalize_user_record(user.get("username", "estudiante"), user)
    clean["updated_at"] = _now_iso()
    key = _sanitize_key(clean["username"])
    db["active_user"] = key
    db["users"][key] = clean
    save_local_db(db)
    if background_sync:
        threading.Thread(target=sync_user_to_cloud, args=(clean,), daemon=True).start()
    return clean


def update_a11y_prefs(username: str, prefs_update: dict) -> dict:
    user = get_or_create_user(username)
    prefs = dict(user.get("a11y_prefs", DEFAULT_A11Y_PREFS))
    for k, v in prefs_update.items():
        if k in DEFAULT_A11Y_PREFS:
            prefs[k] = v
    user["a11y_prefs"] = prefs
    return save_user_profile(user, background_sync=True)


def link_student_to_class(username: str, class_code: str) -> dict:
    user = get_or_create_user(username)
    user["class_code"] = class_code.strip().upper()
    return save_user_profile(user, background_sync=True)


def record_exercise_progress(
    username: str,
    mod_id: str,
    ex_index: int,
    is_correct: bool = True,
    total_in_module: int = 5,
    error_tag: str = "",
) -> dict:
    user = get_or_create_user(username)
    attempts = user["attempts_by_module"]
    attempts[mod_id] = int(attempts.get(mod_id, 0)) + 1

    if is_correct:
        done_map = user["completed_exercises"]
        done_list = list(done_map.get(mod_id, []))
        if ex_index not in done_list:
            done_list.append(ex_index)
            done_list.sort()
        done_map[mod_id] = done_list

        if len(done_list) >= max(1, total_in_module) and mod_id not in user["completed_modules"]:
            user["completed_modules"].append(mod_id)
    elif error_tag:
        err_map = user["error_patterns"]
        mod_errs = dict(err_map.get(mod_id, {}))
        mod_errs[error_tag] = int(mod_errs.get(error_tag, 0)) + 1
        err_map[mod_id] = mod_errs

    return save_user_profile(user, background_sync=True)


def export_portable_code(username: str) -> str:
    user = get_or_create_user(username)
    raw_bytes = json.dumps(user, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    compressed = zlib.compress(raw_bytes, level=6)
    encoded = base64.urlsafe_b64encode(compressed).decode("ascii")
    return f"GMT-{encoded}"


def import_portable_code(code: str) -> dict | None:
    token = code.strip()
    if not token.startswith("GMT-"):
        return None
    try:
        payload = base64.urlsafe_b64decode(token[4:].encode("ascii"))
        raw = json.loads(zlib.decompress(payload).decode("utf-8"))
        if not isinstance(raw, dict):
            return None
        clean = _normalize_user_record(raw.get("username", "estudiante"), raw)
        return save_user_profile(clean, background_sync=True)
    except Exception:
        return None


def sync_user_to_cloud(user_data: dict) -> bool:
    try:
        key = _sanitize_key(user_data.get("username", "estudiante"))
        url = f"{FIREBASE_DB_URL}/geomath_aula/users/{key}.json"
        body = json.dumps(user_data, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=body,
            headers={"Content-Type": "application/json"},
            method="PUT",
        )
        with urllib.request.urlopen(req, timeout=4) as resp:
            return 200 <= resp.status < 300
    except Exception:
        return False


def fetch_class_students(class_code: str) -> list[dict]:
    target = class_code.strip().upper()
    merged: dict[str, dict] = {}

    local_db = load_local_db()
    for k, rec in local_db.get("users", {}).items():
        norm = _normalize_user_record(k, rec)
        if norm.get("role") == "student" and (not target or norm.get("class_code", "").upper() == target):
            merged[k] = norm

    try:
        url = f"{FIREBASE_DB_URL}/geomath_aula/users.json"
        with urllib.request.urlopen(url, timeout=4) as resp:
            remote_users = json.loads(resp.read().decode("utf-8")) or {}
        if isinstance(remote_users, dict):
            for k, rec in remote_users.items():
                norm = _normalize_user_record(k, rec)
                if norm.get("role") == "student" and (not target or norm.get("class_code", "").upper() == target):
                    merged[k] = norm
    except Exception:
        pass

    return sorted(merged.values(), key=lambda u: u.get("username", "").lower())


def speak_text_offline(text: str) -> None:
    clean_text = " ".join(str(text).replace("°", " grados ").split()).strip()
    if not clean_text:
        return

    def _run_tts():
        sys_name = platform.system()
        try:
            if sys_name == "Windows":
                escaped = clean_text.replace("'", "''")
                ps_cmd = (
                    "Add-Type -AssemblyName System.Speech; "
                    "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
                    "$s.Rate = 0; "
                    f"$s.Speak('{escaped}')"
                )
                subprocess.run(
                    ["powershell", "-NoProfile", "-Command", ps_cmd],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                )
            elif sys_name == "Darwin":
                subprocess.run(["say", clean_text], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                subprocess.run(["espeak", "-v", "es", clean_text], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            pass

    threading.Thread(target=_run_tts, daemon=True).start()