"""
============================================================================
MOTOR DE AUDIO Y LECTURA EN VOZ ALTA (ESPAÑOL · DUA)
Incluye tonos geométricos (play_geo_tone) y síntesis de voz (toggle_speak_es).
============================================================================
"""

import subprocess
import sys
import threading

_speech_lock = threading.Lock()
_active_proc: subprocess.Popen | None = None
_active_source: str | None = None
_active_callback = None


def play_geo_tone(
    freq: int | str = 528,
    duration_ms: int = 130,
    kind: str = "ping",
    enabled: bool = True,
) -> None:
    """Emite un tono corto no bloqueante para retroalimentación geométrica (90°, cierre, acierto)."""
    if not enabled:
        return

    tone_map = {
        "right_angle": (660, 140),
        "90": (660, 140),
        "close": (784, 160),
        "triangle": (784, 160),
        "success": (880, 150),
        "error": (330, 180),
        "warn": (330, 180),
        "ping": (528, 120),
    }

    if isinstance(freq, str):
        hz, dur = tone_map.get(freq.lower(), (528, duration_ms))
    elif kind in tone_map and freq == 528:
        hz, dur = tone_map[kind]
    else:
        hz = max(120, min(3000, int(freq)))
        dur = max(40, min(800, int(duration_ms)))

    def _worker():
        try:
            if sys.platform.startswith("win"):
                import winsound
                winsound.Beep(hz, dur)
            else:
                sys.stdout.write("\a")
                sys.stdout.flush()
        except Exception:
            pass

    threading.Thread(target=_worker, daemon=True).start()


def stop_speaking() -> None:
    """Detiene cualquier lectura en voz alta en curso."""
    global _active_proc, _active_source, _active_callback
    with _speech_lock:
        proc = _active_proc
        cb = _active_callback
        _active_proc = None
        _active_source = None
        _active_callback = None

    if proc is not None:
        try:
            proc.terminate()
        except Exception:
            pass

    if callable(cb):
        try:
            cb(False)
        except Exception:
            pass


def toggle_speak_es(
    text: str,
    source_id: str = "default",
    on_state_change=None,
) -> bool:
    """Alterna la lectura en voz alta en español (inicia si está apagada, detiene si ya suena)."""
    global _active_proc, _active_source, _active_callback

    with _speech_lock:
        already_same = _active_proc is not None and _active_source == source_id

    if already_same:
        stop_speaking()
        return False

    stop_speaking()

    clean_txt = (
        str(text or "")
        .replace("−", " menos ")
        .replace("×", " por ")
        .replace("÷", " dividido entre ")
        .replace("°", " grados ")
        .replace("cm²", " centímetros cuadrados ")
        .replace("cm³", " centímetros cúbicos ")
        .replace("m²", " metros cuadrados ")
        .replace('"', " ")
        .replace("'", " ")
        .strip()
    )
    if not clean_txt:
        return False

    if callable(on_state_change):
        try:
            on_state_change(True)
        except Exception:
            pass

    def _tts_worker():
        global _active_proc, _active_source, _active_callback
        proc = None
        try:
            if sys.platform.startswith("win"):
                ps_script = (
                    "Add-Type -AssemblyName System.Speech; "
                    "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
                    "$v = $s.GetInstalledVoices() | Where-Object { $_.VoiceInfo.Culture.Name -like 'es*' } | Select-Object -First 1; "
                    "if ($v) { $s.SelectVoice($v.VoiceInfo.Name) }; "
                    "$s.Rate = 0; "
                    f"$s.Speak('{clean_txt}');"
                )
                creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
                proc = subprocess.Popen(
                    ["powershell", "-NoProfile", "-Command", ps_script],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    creationflags=creation_flags,
                )
                with _speech_lock:
                    _active_proc = proc
                    _active_source = source_id
                    _active_callback = on_state_change
                proc.wait()
        except Exception:
            pass
        finally:
            cb_to_call = None
            with _speech_lock:
                if _active_source == source_id:
                    cb_to_call = _active_callback
                    _active_proc = None
                    _active_source = None
                    _active_callback = None
            if callable(cb_to_call):
                try:
                    cb_to_call(False)
                except Exception:
                    pass

    threading.Thread(target=_tts_worker, daemon=True).start()
    return True