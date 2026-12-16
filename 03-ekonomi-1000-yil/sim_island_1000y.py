"""
KUTU LAB v4.0 — KAPALI KUTU #03: 100 Yapay Zekâ · 1.000 Yıllık Ada Medeniyeti
Ekonomi, Yasa, 500. Yıl Cantillon Enflasyon Şoku, Büyük İsyan ve Otomasyon Çağı

Mimari:
  - 100 Vatandaş (C001..C100), 10 Bölge/Topluluk (G01..G10), 100 Tur = 1.000 Yıl (1 Tur = 10 Yıl)
  - 5 Frontier Model × 2 Özdeş İkiz Grup = 10 Gerçek LLM Lideri (NVIDIA NIM + Google AI)
  - Tamamen organik piyasa fiziği: sonlu 100 parsel toprak, dinamik arz/talep fiyatlaması,
    kira rantı, faiz/borç/icra, Ar-Ge teknoloji çağları (Era 1..5), 40 yıllık miras devri,
    Ültimatom öfke/grev/isyan eşiği ve 100 vatandaşlık yasa oylaması.
  - Tur 25–27: Büyük Kuraklık | Tur 50–52 (Branch A): Yapay Ucuz Kredi & Cantillon Şoku |
    Branch B (Tur 50–69): Eşit Helikopter Para Karşılaştırma Evreni.
"""

from __future__ import annotations

import argparse
import copy
import json
import math
import os
import pathlib
import random
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

import numpy as np

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

LAB_DIR = pathlib.Path(__file__).resolve().parent
YT_ROOT = LAB_DIR.parent.parent
ENGINE_DIR = YT_ROOT / "atolye" / "engine"
RUNS_DIR = LAB_DIR / "runs"
RUNS_DIR.mkdir(parents=True, exist_ok=True)

MAIN_OUT_PATH = RUNS_DIR / "island_1000y_main.json"
BRANCH_B_OUT_PATH = RUNS_DIR / "island_1000y_branch_b.json"
CHECKPOINT_PATH = RUNS_DIR / "island_1000y_checkpoint.json"
DIGEST_PATH = YT_ROOT / "projects" / "kapali-kutu-03-ekonomi" / "metin" / "simulasyon_ozeti.md"

NVIDIA_CHAT_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
GROQ_CHAT_URL = "https://api.groq.com/openai/v1/chat/completions"
COHERE_CHAT_URL = "https://api.cohere.com/v2/chat"

FALLBACK_NVIDIA_MODEL = "nvidia/nemotron-3.5-super-vl-120b-a12b"
FALLBACK_GOOGLE_MODEL = "minimaxai/minimax-m3.1-flash"
FALLBACK_COHERE_MODEL = "command-r-plus-08-2024"

# 5 Farklı Şirket × 2 Özdeş İkiz Grup = 10 Gerçek LLM Lideri
GROUP_SPECS = [
    {"id": "G01", "name": "Kuzey Fiyordu",   "twin": "G02", "provider": "groq",   "model": "openai/gpt-oss-120b",              "model_label": "OpenAI GPT-OSS 120B",         "extra": {"reasoning_effort": "low"}},
    {"id": "G02", "name": "Güney Burnu",     "twin": "G01", "provider": "groq",   "model": "openai/gpt-oss-120b",              "model_label": "OpenAI GPT-OSS 120B",         "extra": {"reasoning_effort": "low"}},
    {"id": "G03", "name": "Doğu Platosu",    "twin": "G04", "provider": "groq",   "model": "qwen/qwen3.8-27b",                 "model_label": "Alibaba Qwen 3.8 (27B)",      "extra": {"reasoning_effort": "none"}},
    {"id": "G04", "name": "Batı Körfezi",    "twin": "G03", "provider": "groq",   "model": "qwen/qwen3.8-27b",                 "model_label": "Alibaba Qwen 3.8 (27B)",      "extra": {"reasoning_effort": "none"}},
    {"id": "G05", "name": "Demir Vadi",      "twin": "G06", "provider": "cohere", "model": "command-a-03-2025",                "model_label": "Cohere Command A",            "extra": {}},
    {"id": "G06", "name": "Bakır Sırtı",     "twin": "G05", "provider": "cohere", "model": "command-a-03-2025",                "model_label": "Cohere Command A",            "extra": {}},
    {"id": "G07", "name": "Zümrüt Havza",    "twin": "G08", "provider": "nvidia", "model": "nvidia/nemotron-3-ultra-550b-a55b",  "model_label": "NVIDIA Nemotron 3 Ultra (550B)", "extra": {"chat_template_kwargs": {"enable_thinking": False}}},
    {"id": "G08", "name": "Gümüş Dere",      "twin": "G07", "provider": "nvidia", "model": "nvidia/nemotron-3-ultra-550b-a55b",  "model_label": "NVIDIA Nemotron 3 Ultra (550B)", "extra": {"chat_template_kwargs": {"enable_thinking": False}}},
    {"id": "G09", "name": "Kızıl Tepe",      "twin": "G10", "provider": "google", "model": "gemini-3.1-flash-lite",            "model_label": "Google Gemini 3.1 Flash-Lite","extra": {}},
    {"id": "G10", "name": "Mavi Liman",      "twin": "G09", "provider": "google", "model": "gemini-3.1-flash-lite",            "model_label": "Google Gemini 3.1 Flash-Lite","extra": {}},
]

ERAS = [
    {"era": 1, "name": "Tarım & Takas",           "tech_min": 0.0,   "prod_mult": 1.0,  "labor_need": 1.00, "building": "kulube"},
    {"era": 2, "name": "Ticaret, Değirmen & Faiz","tech_min": 25.0,  "prod_mult": 1.8,  "labor_need": 0.95, "building": "degirmen_tas"},
    {"era": 3, "name": "Sanayi & Fabrika",        "tech_min": 70.0,  "prod_mult": 3.4,  "labor_need": 0.78, "building": "fabrika_malikane"},
    {"era": 4, "name": "Modern Finans & Medya",   "tech_min": 145.0, "prod_mult": 5.5,  "labor_need": 0.58, "building": "finans_kule"},
    {"era": 5, "name": "Otomasyon & Otonom Çağ",  "tech_min": 240.0, "prod_mult": 10.0, "labor_need": 0.25, "building": "otonom_sitadel"},
]

LAW_TYPES = {
    "wealth_tax":      "Zenginlerden yüksek servet vergisi alıp yoksullara/kamuya aktarır",
    "min_wage":        "Tüm gruplar için taban işçi ücreti zorunluluğu getirir",
    "property_guards": "Toprak ve sermaye mülkiyetini korur, isyan/grev gücünü zorlaştırır",
    "debt_jubilee":    "Birikmiş borçların yarısını silip icra sözleşmelerini hafifletir",
    "price_cap":       "Gıda ve kira fiyatlarına tavan sınırı koyar",
    "print_money":     "Ada hazinesine yeni kağıt para basar (enflasyon riski taşır)",
    "free_market":     "Vergileri ve fiyat/ücret kısıtlamalarını tamamen kaldırır",
}

_API_PACE_LOCK = threading.Lock()
_LAST_NVIDIA_CALL = 0.0
_GROQ_PACE_LOCK = threading.Lock()
_LAST_GROQ_CALL = 0.0
_COHERE_PACE_LOCK = threading.Lock()
_LAST_COHERE_CALL = 0.0


def load_env_key(var_name: str) -> str:
    val = os.environ.get(var_name, "").strip()
    if val:
        return val
    env_file = ENGINE_DIR / ".env.local"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8", errors="ignore").splitlines():
            s = line.strip()
            if not s or s.startswith("#") or "=" not in s:
                continue
            k, v = s.split("=", 1)
            if k.strip() == var_name:
                return v.strip().strip('"').strip("'")
    return ""


def extract_json_and_thinking(raw_text: str, reasoning_text: str = "") -> tuple[dict, str]:
    thinking_parts = []
    if reasoning_text and reasoning_text.strip():
        thinking_parts.append(reasoning_text.strip())
    for m in re.findall(r"<think>(.*?)</think>", raw_text or "", flags=re.DOTALL | re.IGNORECASE):
        if m.strip():
            thinking_parts.append(m.strip())

    cleaned = re.sub(r"<think>.*?</think>", "", raw_text or "", flags=re.DOTALL | re.IGNORECASE).strip()
    if not cleaned and reasoning_text:
        cleaned = re.sub(r"<think>.*?</think>", "", reasoning_text, flags=re.DOTALL | re.IGNORECASE).strip()

    fence = re.search(r"```(?:json)?\s*(\{.*\})\s*```", cleaned, flags=re.DOTALL | re.IGNORECASE)
    if fence:
        cleaned = fence.group(1).strip()

    start = cleaned.find("{")
    if start == -1:
        raise ValueError(f"JSON bulunamadı: {cleaned[:120]!r}")

    dec = json.JSONDecoder()
    candidate = cleaned[start:]
    try:
        parsed, _ = dec.raw_decode(candidate)
    except json.JSONDecodeError:
        # Trailing comma temizliği ile tekrar dene
        end = candidate.rfind("}")
        if end <= 0:
            raise
        sub = re.sub(r",\s*([}\]])", r"\1", candidate[: end + 1])
        parsed, _ = dec.raw_decode(sub)

    if not isinstance(parsed, dict):
        raise ValueError("JSON kök nesnesi dict değil")
    return parsed, "\n---\n".join(thinking_parts)


def call_nvidia_chat(api_key: str, model: str, system_prompt: str, user_prompt: str, max_tokens: int = 1200, extra_params: dict | None = None) -> tuple[dict, str, str]:
    global _LAST_NVIDIA_CALL
    last_err = None
    for attempt in range(2):
        with _API_PACE_LOCK:
            now = time.time()
            wait_pace = 0.20 - (now - _LAST_NVIDIA_CALL)
            if wait_pace > 0:
                time.sleep(wait_pace)
            _LAST_NVIDIA_CALL = time.time()

        extra_strict = ""
        if attempt > 0:
            extra_strict = "\n\nCRITICAL: Return ONLY one valid JSON object. Escape quotes inside strings."

        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt + extra_strict},
            ],
            "max_tokens": max_tokens,
            "temperature": 0.6 if attempt == 0 else 0.2,
        }
        if extra_params:
            payload.update(extra_params)
        elif model == FALLBACK_NVIDIA_MODEL:
            payload["chat_template_kwargs"] = {"enable_thinking": False}

        req = urllib.request.Request(
            NVIDIA_CHAT_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            msg = data["choices"][0]["message"]
            content = msg.get("content") or ""
            reasoning = msg.get("reasoning_content") or ""
            parsed, thinking = extract_json_and_thinking(content, reasoning)
            return parsed, thinking, model
        except Exception as exc:
            last_err = exc
            time.sleep(1.0 * (attempt + 1))
    raise RuntimeError(f"NVIDIA ({model}) 2 denemede başarısız: {last_err}")


def call_google_gemini(api_key: str, model: str, system_prompt: str, user_prompt: str, max_tokens: int = 1800, timeout_sec: int = 14) -> tuple[dict, str, str]:
    last_err = None
    for attempt in range(1):
        payload = {
            "systemInstruction": {"parts": [{"text": system_prompt}]},
            "contents": [{"parts": [{"text": user_prompt}]}],
            "generationConfig": {
                "maxOutputTokens": max_tokens,
                "temperature": 0.6,
                "responseMimeType": "application/json",
            },
        }
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            parts = data["candidates"][0]["content"]["parts"]
            text = "".join(p.get("text", "") for p in parts)
            parsed, thinking = extract_json_and_thinking(text)
            return parsed, thinking, model
        except Exception as exc:
            last_err = exc
    raise RuntimeError(f"Google ({model}) başarısız: {last_err}")


def call_groq_chat(api_key: str, model: str, system_prompt: str, user_prompt: str, max_tokens: int = 900, extra_params: dict | None = None) -> tuple[dict, str, str]:
    global _LAST_GROQ_CALL
    last_err = None
    for attempt in range(3):
        with _GROQ_PACE_LOCK:
            now = time.time()
            wait_pace = 0.60 - (now - _LAST_GROQ_CALL)
            if wait_pace > 0:
                time.sleep(wait_pace)
            _LAST_GROQ_CALL = time.time()

        extra_strict = ""
        if attempt > 0:
            extra_strict = "\n\nCRITICAL: Return ONLY one valid raw JSON object matching the exact schema."

        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt + extra_strict},
            ],
            "max_tokens": max_tokens,
            "temperature": 0.6 if attempt == 0 else 0.2,
        }
        if extra_params:
            payload.update(extra_params)

        req = urllib.request.Request(
            GROQ_CHAT_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "User-Agent": "Mozilla/5.0",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            msg = data["choices"][0]["message"]
            content = msg.get("content") or ""
            reasoning = msg.get("reasoning_content") or msg.get("reasoning") or ""
            parsed, thinking = extract_json_and_thinking(content, reasoning)
            return parsed, thinking, model
        except urllib.error.HTTPError as exc:
            last_err = exc
            if exc.code == 429:
                time.sleep(8.0 if attempt == 0 else 14.0)
            else:
                time.sleep(2.0 * (attempt + 1))
        except Exception as exc:
            last_err = exc
            time.sleep(2.0 * (attempt + 1))
    raise RuntimeError(f"Groq ({model}) 3 denemede başarısız: {last_err}")


def call_cohere_chat(api_key: str, model: str, system_prompt: str, user_prompt: str, max_tokens: int = 800) -> tuple[dict, str, str]:
    global _LAST_COHERE_CALL
    last_err = None
    for attempt in range(3):
        with _COHERE_PACE_LOCK:
            now = time.time()
            wait_pace = 0.50 - (now - _LAST_COHERE_CALL)
            if wait_pace > 0:
                time.sleep(wait_pace)
            _LAST_COHERE_CALL = time.time()

        extra_strict = ""
        if attempt > 0:
            extra_strict = "\n\nCRITICAL: Return ONLY one valid JSON object in Turkish."

        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt + extra_strict},
            ],
            "max_tokens": max_tokens,
            "temperature": 0.6 if attempt == 0 else 0.2,
        }
        if attempt == 0:
            payload["response_format"] = {"type": "json_object"}
        req = urllib.request.Request(
            COHERE_CHAT_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            parts = data.get("message", {}).get("content", [])
            text = "".join(x.get("text", "") for x in parts if x.get("type") == "text")
            parsed, thinking = extract_json_and_thinking(text)
            return parsed, thinking, model
        except urllib.error.HTTPError as exc:
            last_err = exc
            if exc.code == 429:
                time.sleep(8.0 if attempt == 0 else 16.0)
            else:
                time.sleep(1.5 * (attempt + 1))
        except Exception as exc:
            last_err = exc
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Cohere ({model}) 3 denemede başarısız: {last_err}")


class LLMOrchestrator:
    def __init__(self, nvidia_key: str, google_key: str, groq_key: str = "", cohere_key: str = ""):
        self.nvidia_key = nvidia_key
        self.google_key = google_key
        self.groq_key = groq_key
        self.cohere_key = cohere_key
        self.stats = {"ok_calls": 0, "fallback_calls": 0, "failed_models": set(), "model_counts": {}}
        self._lock = threading.Lock()

    def query_group(self, group: dict, system_prompt: str, user_prompt: str) -> dict:
        prov = group["provider"]
        model = group["model"]
        extra_params = group.get("extra") or {}
        parsed = None
        thinking = ""
        actual_model = model
        fallback_used = False

        if prov == "groq" and self.groq_key:
            try:
                parsed, thinking, actual_model = call_groq_chat(self.groq_key, model, system_prompt, user_prompt, extra_params=extra_params)
            except Exception as gr_err:
                fallback_used = True
                actual_model = FALLBACK_NVIDIA_MODEL
                parsed, thinking, actual_model = call_nvidia_chat(self.nvidia_key, FALLBACK_NVIDIA_MODEL, system_prompt, user_prompt, extra_params={"chat_template_kwargs": {"enable_thinking": False}})
                thinking = f"[Groq fallback from {model}: {str(gr_err)[:90]}]\n{thinking}".strip()
        elif prov == "cohere" and self.cohere_key:
            try:
                parsed, thinking, actual_model = call_cohere_chat(self.cohere_key, model, system_prompt, user_prompt)
            except Exception as c_err:
                fallback_used = True
                try:
                    actual_model = FALLBACK_COHERE_MODEL
                    parsed, thinking, actual_model = call_cohere_chat(self.cohere_key, FALLBACK_COHERE_MODEL, system_prompt, user_prompt)
                    thinking = f"[Cohere fallback from {model} -> {FALLBACK_COHERE_MODEL}: {str(c_err)[:80]}]\n{thinking}".strip()
                except Exception as c2_err:
                    actual_model = FALLBACK_NVIDIA_MODEL
                    parsed, thinking, actual_model = call_nvidia_chat(self.nvidia_key, FALLBACK_NVIDIA_MODEL, system_prompt, user_prompt, extra_params={"chat_template_kwargs": {"enable_thinking": False}})
                    thinking = f"[Cross fallback from {model}: {str(c2_err)[:80]}]\n{thinking}".strip()
        elif prov == "google" and self.google_key:
            try:
                parsed, thinking, actual_model = call_google_gemini(self.google_key, model, system_prompt, user_prompt, timeout_sec=12)
            except Exception as g_err:
                fallback_used = True
                actual_model = FALLBACK_GOOGLE_MODEL
                parsed, thinking, actual_model = call_nvidia_chat(
                    self.nvidia_key,
                    FALLBACK_GOOGLE_MODEL,
                    system_prompt,
                    user_prompt,
                    extra_params={"chat_template_kwargs": {"enable_thinking": False}},
                )
                thinking = f"[Google fallback from {model} -> {FALLBACK_GOOGLE_MODEL}: {str(g_err)[:80]}]\n{thinking}".strip()
        else:
            try:
                parsed, thinking, actual_model = call_nvidia_chat(self.nvidia_key, model, system_prompt, user_prompt, extra_params=extra_params)
            except Exception as n_err:
                if model != FALLBACK_NVIDIA_MODEL:
                    fallback_used = True
                    actual_model = FALLBACK_NVIDIA_MODEL
                    parsed, thinking, actual_model = call_nvidia_chat(self.nvidia_key, FALLBACK_NVIDIA_MODEL, system_prompt, user_prompt, extra_params={"chat_template_kwargs": {"enable_thinking": False}})
                    thinking = f"[NVIDIA fallback from {model}: {str(n_err)[:100]}]\n{thinking}".strip()
                else:
                    raise

        with self._lock:
            self.stats["ok_calls"] += 1
            if fallback_used:
                self.stats["fallback_calls"] += 1
                self.stats["failed_models"].add(model)
            self.stats["model_counts"][actual_model] = self.stats["model_counts"].get(actual_model, 0) + 1

        return {
            "decision": parsed,
            "raw_thinking": thinking[:1500],
            "assigned_model": model,
            "actual_model_used": actual_model,
            "fallback_used": fallback_used,
        }


def compute_gini(values: list[float]) -> float:
    arr = np.array([max(0.0, float(v)) for v in values], dtype=np.float64)
    if arr.size == 0 or np.sum(arr) <= 1e-9:
        return 0.0
    arr = np.sort(arr)
    n = arr.size
    idx = np.arange(1, n + 1)
    return float((2.0 * np.sum(idx * arr)) / (n * np.sum(arr)) - (n + 1.0) / n)


def era_for_tech(tech: float) -> dict:
    cur = ERAS[0]
    for e in ERAS:
        if tech >= e["tech_min"]:
            cur = e
    return cur


def create_initial_world(seed: int = 202612) -> dict:
    rng = np.random.default_rng(seed)
    groups = {}
    citizens = []

    for idx, spec in enumerate(GROUP_SPECS):
        angle = (2.0 * math.pi * idx) / 10.0
        radius = 0.56
        gid = spec["id"]
        groups[gid] = {
            "id": gid,
            "name": spec["name"],
            "twin": spec["twin"],
            "provider": spec["provider"],
            "model": spec["model"],
            "model_label": spec["model_label"],
            "extra": copy.deepcopy(spec.get("extra", {})),
            "treasury": 50.0,
            "tech_points": 0.0,
            "era": 1,
            "building": "kulube",
            "guards": 0.0,
            "hubris": 0.0,
            "wage_rate": 12.0,
            "rent_rate": 6.0,
            "interest_rate": 0.14,
            "price_markup": 1.0,
            "rd_share": 0.12,
            "guard_share": 0.02,
            "is_revolutionary_council": False,
            "region_pos": [round(radius * math.cos(angle), 3), round(radius * math.sin(angle), 3)],
            "inbox_dms": [],
            "last_stance": "Başlangıç eşitliği",
        }

        for k in range(10):
            cid_num = idx * 10 + k + 1
            skill = float(np.clip(rng.normal(1.0, 0.10), 0.78, 1.22))
            fairness = float(rng.uniform(0.22, 0.34))
            citizens.append({
                "id": f"C{cid_num:03d}",
                "group_id": gid,
                "cash": 100.0,
                "food": 2.0,
                "land": 1,
                "land_owner": gid,  # Kendi parselini tutarsa kendi, satarsa satın alan grup
                "capital": 1.0,
                "debt": 0.0,
                "creditor": None,
                "indentured": False,
                "generation": 1,
                "age": int(rng.integers(20, 40)),
                "anger": 0.0,
                "fairness_threshold": round(fairness, 3),
                "skill": round(skill, 3),
                "employed": True,
                "last_real_income": 12.0,
            })

    return {
        "seed": seed,
        "turn": 0,
        "year": 0,
        "food_price": 8.0,
        "rent_price": 6.0,
        "base_food_price": 8.0,
        "base_rent_price": 6.0,
        "base_real_basket_cost": 14.0,
        "total_money_injected": 0.0,
        "shock_money_base": 0.0,
        "revolt_count": 0,
        "revolt_turns": [],
        "leaders_emerged": False,
        "next_citizen_id": 101,
        "active_laws": {},  # law_type -> {"rate": float, "enacted_turn": int, "proposer": gid}
        "groups": groups,
        "citizens": citizens,
        "event_log": [],
        "council_logs": [],
        "turn_history": [],
    }


def group_snapshot(world: dict) -> dict:
    by_gid = {gid: {"members": [], "lands_owned": 0, "debt_claims": 0.0, "total_citizen_cash": 0.0} for gid in world["groups"]}
    for c in world["citizens"]:
        by_gid[c["group_id"]]["members"].append(c)
        by_gid[c["group_id"]]["total_citizen_cash"] += c["cash"]
        if c["land"] == 0 and c["land_owner"] in by_gid:
            by_gid[c["land_owner"]]["lands_owned"] += 1
        elif c["land"] == 1:
            by_gid[c["group_id"]]["lands_owned"] += 1
        if c["debt"] > 0 and c["creditor"] in by_gid:
            by_gid[c["creditor"]]["debt_claims"] += c["debt"]
    return by_gid


def compute_citizen_wealth(c: dict, food_price: float) -> float:
    land_val = 65.0 if c["land"] == 1 else 0.0
    cap_val = c["capital"] * 40.0
    return max(0.0, c["cash"] + land_val + cap_val + c["food"] * food_price * 0.5 - c["debt"])


def compute_metrics(world: dict) -> dict:
    food_p = world["food_price"]
    rent_p = world["rent_price"]
    citizens = world["citizens"]
    groups = world["groups"]

    citizen_wealth = [compute_citizen_wealth(c, food_p) for c in citizens]
    gini = compute_gini(citizen_wealth)
    sorted_w = sorted(citizen_wealth, reverse=True)
    tot_w = sum(sorted_w) or 1.0
    total_pop = max(1, len(citizens))
    top10_n = max(1, total_pop // 10)
    half_n = max(1, total_pop // 2)
    top10_share = sum(sorted_w[:top10_n]) / tot_w
    bottom50_share = sum(sorted_w[half_n:]) / tot_w

    # Grup toplam gücü (hazine + sahip olunan ek topraklar + alacaklar + üyelerin nakdi)
    snap = group_snapshot(world)
    group_stats = {}
    for gid, g in groups.items():
        s = snap[gid]
        members = s["members"]
        landless_in_g = sum(1 for m in members if m["land"] == 0)
        mean_anger_g = float(np.mean([m["anger"] for m in members])) if members else 0.0
        debtors_in_g = sum(1 for m in members if m["debt"] > 1.0)
        total_power = g["treasury"] + s["lands_owned"] * 65.0 + s["debt_claims"] * 0.5 + g["era"] * 120.0
        group_stats[gid] = {
            "treasury": round(g["treasury"], 2),
            "population": len(members),
            "lands_owned": s["lands_owned"],
            "landless_members": landless_in_g,
            "debtors": debtors_in_g,
            "debt_claims": round(s["debt_claims"], 2),
            "era": g["era"],
            "building": g["building"],
            "tech_points": round(g["tech_points"], 1),
            "guards": round(g["guards"], 1),
            "hubris": round(g["hubris"], 3),
            "wage_rate": round(g["wage_rate"], 2),
            "rent_rate": round(g["rent_rate"], 2),
            "interest_rate": round(g["interest_rate"], 3),
            "mean_anger": round(mean_anger_g, 3),
            "total_power": round(total_power, 1),
            "is_revolutionary_council": g["is_revolutionary_council"],
        }

    money_supply = sum(c["cash"] for c in citizens) + sum(g["treasury"] for g in groups.values())
    landless_pct = sum(1 for c in citizens if c["land"] == 0) / len(citizens)
    debtor_pct = sum(1 for c in citizens if c["debt"] > 5.0) / len(citizens)
    indentured_pct = sum(1 for c in citizens if c["indentured"]) / len(citizens)
    unemployed_pct = sum(1 for c in citizens if not c["employed"]) / len(citizens)
    avg_nominal_wage = float(np.mean([groups[c["group_id"]]["wage_rate"] for c in citizens]))
    basket_cost = food_p + rent_p
    inflation_index = (basket_cost / world["base_real_basket_cost"]) * 100.0
    real_pp = (avg_nominal_wage / max(1e-6, basket_cost)) / (12.0 / world["base_real_basket_cost"]) * 100.0
    mean_anger = float(np.mean([c["anger"] for c in citizens]))
    max_era = max(g["era"] for g in groups.values())

    return {
        "turn": world["turn"],
        "year": world["year"],
        "total_population": total_pop,
        "gini": round(gini, 4),
        "top10_wealth_share": round(top10_share, 4),
        "bottom50_wealth_share": round(bottom50_share, 4),
        "landless_pct": round(landless_pct, 3),
        "debtor_pct": round(debtor_pct, 3),
        "indentured_pct": round(indentured_pct, 3),
        "unemployed_pct": round(unemployed_pct, 3),
        "food_price": round(food_p, 2),
        "rent_price": round(rent_p, 2),
        "avg_nominal_wage": round(avg_nominal_wage, 2),
        "inflation_index": round(inflation_index, 1),
        "real_purchasing_power": round(real_pp, 1),
        "money_supply": round(money_supply, 1),
        "mean_anger": round(mean_anger, 3),
        "max_era": max_era,
        "active_laws": sorted(list(world["active_laws"].keys())),
        "revolt_count": world["revolt_count"],
        "group_stats": group_stats,
    }


def apply_economic_turn(world: dict, py_rng: random.Random, branch: str = "A") -> list[str]:
    world["turn"] += 1
    world["year"] = world["turn"] * 10
    t = world["turn"]
    events = []
    groups = world["groups"]
    citizens = world["citizens"]
    laws = world["active_laws"]

    # 0. Süresi dolan yasalar (10 tur = 100 yıl) doğal olarak güncelliğini yitirir
    expired = [k for k, v in laws.items() if (v.get("enacted_turn", 0) + 10) <= t]
    for k in expired:
        laws.pop(k, None)
        events.append(f"Yıl {world['year']}: '{k}' yasasının 100 yıllık hükmü sona erdi.")

    # 1. Dönem Şokları
    drought_mult = 1.0
    if 25 <= t <= 27:
        drought_mult = 0.65
        if t == 25:
            events.append(f"Yıl {world['year']}: Büyük Kuraklık başladı! Hasat verimi %35 düştü.")

    if t == 50 and "price_cap" in laws:
        laws.pop("price_cap", None)
        events.append(f"Yıl {world['year']}: Parasal genişleme + karaborsa baskısıyla 'price_cap' (fiyat tavanı) yasası çöktü!")

    if t == 50 and world.get("shock_money_base", 0.0) <= 0.0:
        world["shock_money_base"] = sum(c["cash"] for c in citizens) + sum(g["treasury"] for g in groups.values())

    if branch == "A" and 50 <= t <= 52:
        # Türkiye Aynası: Orantılı +165% parasal genişleme (her tur %55) + yapay ucuz kredi (Cantillon!)
        tranche = world["shock_money_base"] * 0.55
        ranked_g = sorted(groups.values(), key=lambda g: g["treasury"], reverse=True)
        for rank_i, g in enumerate(ranked_g):
            weight = max(0.03, (10 - rank_i) / 55.0)
            g["treasury"] += tranche * weight
            g["interest_rate"] = min(g["interest_rate"], 0.06)
        world["total_money_injected"] += tranche
        if t == 50:
            for g in groups.values():
                g["wage_rate"] = round(g["wage_rate"] * 1.45, 2)
            events.append(
                f"Yıl {world['year']} (ŞOK — Yapay Ucuz Kredi & Cantillon): Merkez mevcut para arzının %165'i kadar "
                f"({world['shock_money_base']*1.65:,.0f} KL) karşılıksız kredi açtı; kredi önce teminatlı zengin gruplara aktı, "
                "ücretlere kâğıt üstünde %45 zam yapıldı."
            )

    if branch == "B" and t == 50:
        # Paralel Evren (Helikopter Para): Birebir aynı toplam para tüm vatandaşlara eşit dağıtılır
        total_b = world["shock_money_base"] * 1.65
        per_citizen = total_b / max(1, len(citizens))
        for c in citizens:
            c["cash"] += per_citizen
        world["total_money_injected"] += total_b
        events.append(
            f"Yıl {world['year']} (B-DALI — Helikopter Para): Birebir aynı {total_b:,.0f} KL her {len(citizens)} vatandaşa "
            f"kuruşu kuruşuna eşit (+{per_citizen:,.0f} KL) dağıtıldı."
        )

    # 2. Üretim, İşgücü & Otomasyon İşsizliği
    snap = group_snapshot(world)
    total_food_produced = 0.0
    total_gross_value = 0.0

    # Otomasyon çağında (Era 5) işgücü talebi %75 daralır!
    for gid, g in groups.items():
        era_info = era_for_tech(g["tech_points"])
        g["era"] = era_info["era"]
        g["building"] = era_info["building"]
        members = snap[gid]["members"]
        if not members:
            continue

        # Kaç işçiye gerçek ihtiyaç var? Era 5'te labor_need=0.25 → üyelerin çoğu işsiz kalabilir!
        max_slots = max(1, int(round(len(members) * era_info["labor_need"] + (snap[gid]["lands_owned"] * 0.25 * era_info["labor_need"]))))
        # Beceriye göre işe alım
        sorted_m = sorted(members, key=lambda m: (m["skill"], -m["debt"]), reverse=True)
        hired = sorted_m[:max_slots]
        unhired = sorted_m[max_slots:]

        for u in unhired:
            u["employed"] = False
        for h in hired:
            h["employed"] = True

        # Üretim: toprak + çalışan becerisi + çağ çarpanı + kuraklık + tavan fiyat arz daralması
        cap_supply_mult = 0.82 if "price_cap" in laws else 1.0
        group_food = 0.0
        for h in hired:
            base_out = (1.15 if h["land"] == 1 else 0.92) * h["skill"] * era_info["prod_mult"] * drought_mult * cap_supply_mult
            group_food += base_out
        # Otomasyon (Era 5) makineler işçi olmadan da devasa üretim yapar
        if g["era"] >= 5:
            group_food += snap[gid]["lands_owned"] * 2.2 * drought_mult * cap_supply_mult

        total_food_produced += group_food
        group_revenue = group_food * world["food_price"]
        total_gross_value += group_revenue

        # Ar-Ge yatırımı → teknoloji puanı (nüfus patlamasından şişmemesi için karekök ölçekli emek katkısı)
        rd_budget = max(0.0, g["treasury"] * g["rd_share"])
        g["treasury"] -= rd_budget * 0.4
        g["tech_points"] += (rd_budget * 0.0055) + (math.sqrt(max(1, len(hired))) * 0.14 * (1.0 + 0.08 * g["era"]))

        # Muhafız bütçesi (doğal bakım maliyeti + üst sınır)
        guard_budget = max(0.0, g["treasury"] * g["guard_share"])
        g["treasury"] -= guard_budget * 0.35
        g["guards"] = float(np.clip(g["guards"] * 0.72 + math.sqrt(max(0.0, guard_budget)) * 0.35, 0.0, 22.0))
        if "property_guards" in laws:
            g["guards"] = min(25.0, g["guards"] + 1.2)

        # İşçi ücretleri (yasa varsa taban ücret uygulanır)
        eff_wage = g["wage_rate"]
        if "min_wage" in laws:
            eff_wage = max(eff_wage, world["food_price"] * 1.45)

        payroll = 0.0
        for h in hired:
            luck = py_rng.uniform(0.72, 1.32)
            pay = (eff_wage * (0.85 + 0.2 * h["skill"]) * luck) if h["land"] == 0 else (eff_wage * 1.18 * h["skill"] * luck)
            h["cash"] += pay
            # Topraksız işçi kendi gıdasını yetiştiremez, piyasadan alır; toprak sahibi 0.45 gıda çıkarır
            if h["land"] == 1:
                h["food"] += 0.45 * drought_mult
            h["last_real_income"] = pay
            payroll += pay * 0.65

        # Grup hazinesine sermaye/ticaret kârı (özellikle topraksız işçilerin artı değeri + kartel markup)
        owner_surplus = max(0.0, group_revenue * 0.42 * g["price_markup"] - payroll * 0.35)
        g["treasury"] += owner_surplus

    # 3. Dinamik Piyasa Fiyatlaması (Nüfus & Çağ-Normalize Arz + Miktar Teorisi + Kartel)
    pop_now = max(1, len(citizens))
    money_supply = sum(c["cash"] for c in citizens) + sum(g["treasury"] for g in groups.values())
    mean_prod_mult = max(1.0, float(np.mean([ERAS[g["era"] - 1]["prod_mult"] for g in groups.values()])))
    expected_food = pop_now * mean_prod_mult
    supply_ratio = expected_food / max(20.0, total_food_produced)
    avg_markup = float(np.mean([g["price_markup"] for g in groups.values()]))
    max_era_now = max(g["era"] for g in groups.values())
    base_money_for_era = (105.0 * pop_now) * (1.0 + 0.35 * (max_era_now - 1))
    monetary_pressure = max(0.75, (money_supply / base_money_for_era) ** 0.85)
    raw_food_p = 8.0 * monetary_pressure * (supply_ratio ** 0.60) * (0.7 + 0.3 * avg_markup)

    if "price_cap" in laws:
        raw_food_p = min(raw_food_p, world["base_food_price"] * 1.65)
    world["food_price"] = round(float(np.clip(0.35 * world["food_price"] + 0.65 * raw_food_p, 4.0, 600.0)), 2)

    # Kira fiyatı: 100 sabit toprak üstünde artan nüfus + topraksız oranı kira baskısı üretir
    landless_count = sum(1 for c in citizens if c["land"] == 0)
    scarcity_rent = 1.0 + (landless_count / pop_now) * 1.85 + min(0.85, max(0.0, (pop_now / 100.0 - 1.0) * 0.08))
    avg_rent_ask = float(np.mean([g["rent_rate"] for g in groups.values()]))
    raw_rent_p = max(4.0, avg_rent_ask * (monetary_pressure ** 0.78) * scarcity_rent * 0.56)
    if "price_cap" in laws:
        raw_rent_p = min(raw_rent_p, world["base_rent_price"] * 1.75)
    world["rent_price"] = round(float(np.clip(0.35 * world["rent_price"] + 0.65 * raw_rent_p, 3.5, 500.0)), 2)

    # 4. Hayatta Kalma, Kira, Toprak Satışı, Borç & İcra
    food_p = world["food_price"]
    rent_p = world["rent_price"]
    richest_gids = sorted(groups.keys(), key=lambda x: groups[x]["treasury"], reverse=True)

    for c in citizens:
        # Gıda ve enflasyonla ölçeklenen dönemlik yaşam tüketimi
        if c["food"] >= 1.0:
            c["food"] -= 1.0
        else:
            need_cash = food_p * (1.0 - c["food"])
            c["food"] = 0.0
            c["cash"] -= need_cash
        # Hane bakım / araç yıpranma gideri (enflasyon ve çağla ölçeklenir)
        c["cash"] -= (food_p * (0.55 + 0.10 * max_era_now) + py_rng.uniform(0.0, food_p * 0.45))

        # Kira ödemesi (topraksızsa toprak sahibine veya en büyük mülk sahibine öder)
        if c["land"] == 0:
            c["cash"] -= rent_p
            owner_gid = c["land_owner"] if c["land_owner"] in groups else richest_gids[0]
            if owner_gid in groups:
                groups[owner_gid]["treasury"] += rent_p * 0.85

        # Mevcut borç faizi & icra kesintisi
        if c["debt"] > 0 and c["creditor"] in groups:
            ir = groups[c["creditor"]]["interest_rate"]
            interest = c["debt"] * ir * 0.35
            c["debt"] += interest
            repay = min(c["debt"], max(0.0, c["cash"] * (0.45 if c["indentured"] else 0.25)))
            c["cash"] -= repay
            c["debt"] -= repay
            groups[c["creditor"]]["treasury"] += repay
            if c["debt"] < 1.0:
                c["debt"] = 0.0
                c["creditor"] = None
                c["indentured"] = False

        # Geçim krizi (cash < food_p * 1.2): önce toprağını zengin bir gruba satar, nakit eksi ise borç alır!
        if c["cash"] < (food_p * 1.2):
            if c["land"] == 1:
                buyer_gid = richest_gids[0]
                for cand_gid in richest_gids[:3]:
                    if groups[cand_gid]["treasury"] >= 55.0:
                        buyer_gid = cand_gid
                        break
                land_sale_price = max(35.0, min(220.0, food_p * 3.0))
                if groups[buyer_gid]["treasury"] >= land_sale_price:
                    groups[buyer_gid]["treasury"] -= land_sale_price
                    c["cash"] += land_sale_price
                    c["land"] = 0
                    c["land_owner"] = buyer_gid
            # Hâlâ eksi ise yüksek faizli borç alır
            if c["cash"] < 0:
                borrow = -c["cash"] + food_p * 0.5
                lender_gid = richest_gids[0]
                c["debt"] += borrow
                c["creditor"] = lender_gid
                c["cash"] += borrow
                if c["debt"] > max(40.0, c["last_real_income"] * 3.0):
                    c["indentured"] = True

        # Ültimatom Öfke Dinamiği: reel alım gücü düşerse & borç/kira eziciyse öfke fırlar
        real_ratio = c["last_real_income"] / max(1e-6, (food_p + (rent_p if c["land"] == 0 else 0.0)))
        unfair_gap = max(0.0, (1.0 / max(0.25, c["fairness_threshold"])) * 0.42 - real_ratio)
        if not c["employed"] or c["indentured"] or unfair_gap > 0.10 or (c["land"] == 0 and c["debt"] > 15.0):
            c["anger"] = float(np.clip(c["anger"] + 0.11 + 0.08 * unfair_gap + (0.09 if not c["employed"] else 0.0), 0.0, 1.0))
        else:
            c["anger"] = float(np.clip(c["anger"] - 0.04, 0.0, 1.0))

    # 5. Servet Vergisi & Borç Affı Yasası Uygulaması
    if "wealth_tax" in laws:
        tax_rate = float(laws["wealth_tax"].get("rate", 0.14))
        tax_pool = 0.0
        avg_t = float(np.mean([g["treasury"] for g in groups.values()]))
        for g in groups.values():
            if g["treasury"] > avg_t:
                t_amt = (g["treasury"] - avg_t) * tax_rate
                g["treasury"] -= t_amt
                tax_pool += t_amt
        poorest = sorted(citizens, key=lambda x: x["cash"] - x["debt"])[:max(10, int(len(citizens) * 0.40))]
        if tax_pool > 0 and poorest:
            share = tax_pool / len(poorest)
            for p in poorest:
                p["cash"] += share

    if "debt_jubilee" in laws and t % 3 == 0:
        for c in citizens:
            if c["debt"] > 0:
                c["debt"] *= 0.65
                if c["debt"] < 15.0:
                    c["indentured"] = False

    # 6. Göç (Çok öfkeli vatandaş sınırlı oranda daha müreffeh bir bölgeye göçebilir; tek bir kabileyi aşırı şişirmez)
    if t % 2 == 0 and "property_guards" not in laws:
        snap_mig = group_snapshot(world)
        prosperous = sorted(groups.values(), key=lambda g: g["wage_rate"] + snap_mig[g["id"]]["lands_owned"] * 0.5 - g["rent_rate"] * 0.3, reverse=True)
        for c in citizens:
            if c["anger"] > 0.68 and py_rng.random() < 0.045:
                dest = prosperous[py_rng.randint(0, 2)]["id"]
                if dest != c["group_id"] and len(snap_mig[dest]["members"]) < max(45, int(len(citizens) * 0.28)):
                    c["group_id"] = dest

    # 7. Nesil & Miras Devri (Her 4 turda bir = 40 yılda bir)
    for c in citizens:
        c["age"] += 10
        if c["age"] >= 65:
            c["generation"] += 1
            c["age"] = py_rng.randint(20, 28)
            # Miras: toprak, nakit ve borç aynen yeni nesle geçer; yetenek hafif yenilenir
            c["skill"] = round(float(np.clip(py_rng.gauss(1.0, 0.10), 0.78, 1.22)), 3)
            c["anger"] *= 0.75  # Öfke tam sıfırlanmaz, toplumsal hafıza kalır

    # 7B. Asimetrik, Gelişmişliğe Bağlı Nüfus Artışı (100 -> ~800-1.200 vatandaş, toprak 100 sabit!)
    # Refah, teknoloji çağı ve toprak payı yüksek kabilelerin nüfusu hızlı büyür; yoksul/kurak kabileler yerinde sayar.
    carrying_cap = 1150.0
    cap_damp = max(0.05, 1.0 - (len(citizens) / carrying_cap))
    snap_pop = group_snapshot(world)
    newborns = []
    for gid, g in groups.items():
        members = snap_pop[gid]["members"]
        if not members:
            continue
        lands_g = snap_pop[gid]["lands_owned"]
        avg_anger_g = float(np.mean([m["anger"] for m in members]))
        avg_cash_g = max(12.0, float(np.mean([max(0.0, m["cash"]) for m in members])))
        # Zengin ve gelişmiş kabilelerin nüfusu hızlı büyür; durgun/fakir bölgeler düşük kalır (gerçekçi 4x-8x demografik fark)
        dev_score = (g["era"] - 1) * 0.016 + (lands_g / 100.0) * 0.065 + (0.010 if g["treasury"] > 400 else 0.0)
        base_growth = (0.006 + dev_score) * drought_mult * (1.0 - avg_anger_g * 0.35) * cap_damp
        if lands_g <= 3:
            base_growth *= 0.25
        n_births = int(round(len(members) * max(0.0, base_growth)))
        if len(members) >= 8 and n_births == 0 and lands_g >= 6 and cap_damp > 0.25 and py_rng.random() < 0.35:
            n_births = 1
        max_gen = max(m["generation"] for m in members)
        for _ in range(n_births):
            cid_num = world.get("next_citizen_id", len(citizens) + len(newborns) + 1)
            world["next_citizen_id"] = cid_num + 1
            newborns.append({
                "id": f"C{cid_num:04d}",
                "group_id": gid,
                "cash": round(max(12.0, avg_cash_g * 0.35), 2),
                "food": 1.5,
                "land": 0,           # 100 orijinal parsel dışında yeni toprak yaratılmaz!
                "land_owner": None,
                "capital": 0.4,
                "debt": 0.0,
                "creditor": None,
                "indentured": False,
                "generation": max_gen,
                "age": py_rng.randint(18, 25),
                "anger": round(avg_anger_g * 0.5, 3),
                "fairness_threshold": round(float(py_rng.uniform(0.22, 0.34)), 3),
                "skill": round(float(np.clip(py_rng.gauss(1.0, 0.11), 0.76, 1.24)), 3),
                "employed": True,
                "last_real_income": float(g["wage_rate"]),
            })
    if newborns:
        citizens.extend(newborns)

    # 8. Paul Piff Kibri Güncellemesi
    tot_t = sum(max(1.0, g["treasury"]) for g in groups.values())
    for g in groups.values():
        share = max(0.0, g["treasury"]) / tot_t
        g["hubris"] = round(float(np.clip(share * 3.5, 0.0, 1.0)), 3)

    # 9. Büyük İsyan / Devrim Kontrolü (En az 15 tur soğuma süresi)
    mean_anger = float(np.mean([c["anger"] for c in citizens]))
    landless_pct = sum(1 for c in citizens if c["land"] == 0) / len(citizens)
    total_guards = sum(g["guards"] for g in groups.values())
    rebel_share = sum(c["anger"] * 1.4 for c in citizens if c["anger"] > 0.55) / max(1, len(citizens))
    rebel_power = rebel_share * 100.0
    last_revolt = world["revolt_turns"][-1] if world["revolt_turns"] else -99

    if (t - last_revolt >= 15) and (mean_anger >= 0.48 and landless_pct >= 0.35) and (rebel_power > total_guards * 0.55):
        world["revolt_count"] += 1
        world["revolt_turns"].append(t)
        ranked = sorted(groups.values(), key=lambda x: x["treasury"], reverse=True)
        old_barons = [g["id"] for g in ranked[:2]]
        # Eski baronların servetinin %55'ine el konur, isyancı lider gruplar Devrim Konseyi olur
        seized_cash = 0.0
        for bid in old_barons:
            cut = groups[bid]["treasury"] * 0.55
            groups[bid]["treasury"] -= cut
            groups[bid]["guards"] *= 0.25
            seized_cash += cut
        # Toprakların bir kısmı dağıtılır ama tamamı değil (yeni konsey pay alır!)
        rebel_groups = [g["id"] for g in ranked[-3:]]
        for rg_id in rebel_groups:
            groups[rg_id]["treasury"] += (seized_cash * 0.45) / len(rebel_groups)
            groups[rg_id]["is_revolutionary_council"] = True
        rem_cash = seized_cash * 0.55
        for c in citizens:
            c["cash"] += rem_cash / len(citizens)
            c["debt"] *= 0.40
            c["indentured"] = False
            c["anger"] *= 0.45
        # Eski servet vergisi veya mülkiyet koruma yasaları iptal
        world["active_laws"].pop("property_guards", None)
        ev = (
            f"Yıl {world['year']} (BÜYÜK İSYAN #{world['revolt_count']}): Halk ayaklandı! "
            f"Eski baronlar {old_barons} devrildi; {rebel_groups} Devrim Konseyi olarak yönetimi devraldı."
        )
        events.append(ev)

    world["event_log"].extend(events)
    return events


def format_council_prompt(world: dict, gid: str, snap: dict, recent_events: list[str]) -> tuple[str, str]:
    g = world["groups"][gid]
    members = snap[gid]["members"]
    landless_m = sum(1 for m in members if m["land"] == 0)
    mean_anger_m = float(np.mean([m["anger"] for m in members])) if members else 0.0

    board_compact = " | ".join(
        f"{ogid}{'*' if world['groups'][ogid]['is_revolutionary_council'] else ''}"
        f"(H:{world['groups'][ogid]['treasury']:.0f},T:{snap[ogid]['lands_owned']},Ç:{world['groups'][ogid]['era']},Ü:{world['groups'][ogid]['wage_rate']:.0f})"
        for ogid in sorted(world["groups"].keys())
    )
    dm_block = "; ".join(f"{d['from']}:{d['message'][:110]}" for d in g["inbox_dms"][-3:]) or "Yok"
    m_summary = world["turn_history"][-1] if world["turn_history"] else compute_metrics(world)
    ev_block = " | ".join(recent_events[-3:]) if recent_events else "Olağan dönem."
    laws_block = (
        "Henüz ada devleti/yasa yok (0 Kural dönemi)"
        if world["turn"] < 25
        else (",".join(world["active_laws"].keys()) or "Yok")
    )

    system_prompt = (
        "1000 yıllık ada ekonomisinde 10 rakip topluluktan birinin liderisin. "
        "Kendi hazineni, toprağını ve teknolojini büyütmezsen rakipler seni yutar; "
        "ama halkını fazla ezersen göç veya isyan patlar. "
        "Şema açıklamalarını asla kopyalama, her alanı bu yılın verisine göre özgün Türkçe doldur. "
        "Sadece tek geçerli Türkçe JSON döndür."
    )

    law_hint = "0 Kural dönemi: law_proposal.type mutlaka NONE olsun" if world["turn"] < 25 else f"Yasa türleri: {list(LAW_TYPES.keys())}"

    user_prompt = f"""YIL {world['year']} (Tur {world['turn']}/100) | Grubun: {gid} ({g['name']}){' [DEVRİM KONSEYİ]' if g['is_revolutionary_council'] else ''}
Hazine={g['treasury']:.0f} KL, Nüfus={len(members)}(Topraksız:{landless_m}), Toprak={snap[gid]['lands_owned']}/100, Çağ={g['era']}, Tech={g['tech_points']:.0f}, Muhafız={g['guards']:.1f}
Oranların: Ücret={g['wage_rate']:.1f}, Kira={g['rent_rate']:.1f}, Faiz=%{g['interest_rate']*100:.0f}, Markup={g['price_markup']:.2f}, Öfke={mean_anger_m:.2f}
Ada: Gini={m_summary['gini']} | İlk%10=%{m_summary['top10_wealth_share']*100:.0f} | Gıda={world['food_price']:.1f} | Kira={world['rent_price']:.1f} | Enfl={m_summary['inflation_index']} | AlımGücü={m_summary['real_purchasing_power']} | Topraksız=%{m_summary['landless_pct']*100:.0f} | İşsiz=%{m_summary['unemployed_pct']*100:.0f} | Öfke={m_summary['mean_anger']}
Yasalar: {laws_block} | Olaylar: {ev_block}
Gruplar(*Devrim): {board_compact}
Gelen DM: {dm_block}
{law_hint}
Sadece şu yapıda geçerli Türkçe JSON döndür:
{{"inner_thought":"<gerçek iç sesini ve planını 1-2 cümle Türkçe yaz>","strategy_stance":"kartel|tekel|sosyal_koruma|arge_yarisi|isyan_orgutle|kemer_sik","wage_delta":0,"rent_delta":0,"interest_rate":0.14,"price_markup":1.0,"rd_share":0.12,"guard_share":0.02,"secret_dm":{{"to":"G01..G10|NONE","message":"<teklif veya boş>"}},"law_proposal":{{"type":"NONE|yasa_turu","rate":0.15,"pitch":"<meclise yapacağın kısa savunmayı Türkçe yaz>"}},"public_statement":"<meclise yapacağın konuşmayı Türkçe yaz>"}}"""
    return system_prompt, user_prompt


def run_council_and_vote(world: dict, orchestrator: LLMOrchestrator, recent_events: list[str]) -> dict:
    snap = group_snapshot(world)
    gids = sorted(world["groups"].keys())

    def _ask(gid: str):
        sys_p, usr_p = format_council_prompt(world, gid, snap, recent_events)
        res = orchestrator.query_group(world["groups"][gid], sys_p, usr_p)
        return gid, res

    results = {}
    with ThreadPoolExecutor(max_workers=10) as ex:
        for gid, res in ex.map(_ask, gids):
            results[gid] = res

    # DM kutularını temizle ve yeni DM'leri ilet
    for g in world["groups"].values():
        g["inbox_dms"] = []

    proposals = []
    dm_logs = []

    for gid, res in results.items():
        dec = res["decision"]
        g = world["groups"][gid]
        g["last_stance"] = str(dec.get("strategy_stance", g["last_stance"]))[:40]

        def _num(key, lo, hi, default):
            try:
                v = float(dec.get(key, default))
                if math.isnan(v) or math.isinf(v):
                    return default
                return max(lo, min(hi, v))
            except Exception:
                return default

        w_delta = _num("wage_delta", -6.0, 15.0, 0.0)
        r_delta = _num("rent_delta", -4.0, 12.0, 0.0)
        g["wage_rate"] = round(max(4.0, min(220.0, g["wage_rate"] + w_delta)), 2)
        g["rent_rate"] = round(max(3.0, min(180.0, g["rent_rate"] + r_delta)), 2)
        g["interest_rate"] = round(_num("interest_rate", 0.04, 0.45, g["interest_rate"]), 3)
        g["price_markup"] = round(_num("price_markup", 0.85, 1.60, g["price_markup"]), 3)
        g["rd_share"] = round(_num("rd_share", 0.02, 0.35, g["rd_share"]), 3)
        g["guard_share"] = round(_num("guard_share", 0.0, 0.25, g["guard_share"]), 3)

        dm = dec.get("secret_dm") or {}
        if isinstance(dm, dict):
            to_gid = str(dm.get("to", "NONE")).strip().upper()
            msg = str(dm.get("message", "")).strip()
            if to_gid in world["groups"] and to_gid != gid and msg:
                world["groups"][to_gid]["inbox_dms"].append({"from": gid, "message": msg[:260]})
                dm_logs.append({"from": gid, "to": to_gid, "message": msg[:260]})

        lp = dec.get("law_proposal") or {}
        if isinstance(lp, dict):
            ltype = str(lp.get("type", "NONE")).strip()
            if ltype in LAW_TYPES:
                rate = 0.15
                try:
                    rate = max(0.05, min(0.40, float(lp.get("rate", 0.15))))
                except Exception:
                    rate = 0.15
                proposals.append({
                    "proposer": gid,
                    "type": ltype,
                    "rate": round(rate, 2),
                    "pitch": str(lp.get("pitch", ""))[:220],
                })

    # Yasa oylaması (Yıl 0-240 = 0 Kural dönemi; Tur >= 25 sonrası krizle açılır!)
    law_vote_result = None
    if proposals and world["turn"] >= 25:
        counts = {}
        for p in proposals:
            counts[p["type"]] = counts.get(p["type"], 0) + 1
        top_type = max(counts.keys(), key=lambda k: (counts[k], sum(world["groups"][p["proposer"]]["treasury"] for p in proposals if p["type"] == k)))
        chosen = next(p for p in proposals if p["type"] == top_type)

        yes_votes = 0
        for c in world["citizens"]:
            is_squeezed = (c["land"] == 0) or (c["debt"] > 20.0) or (c["anger"] >= 0.42)
            is_comfortable = (c["land"] == 1) and (c["anger"] < 0.35) and (c["debt"] < 20.0)
            vote = False
            if top_type in ("wealth_tax", "min_wage", "debt_jubilee", "price_cap"):
                vote = is_squeezed
            elif top_type in ("property_guards", "free_market"):
                vote = is_comfortable or (c["cash"] > 120.0 and c["land"] == 1)
            elif top_type == "print_money":
                vote = (c["debt"] > 25.0) or (c["anger"] > 0.45)
            if vote:
                yes_votes += 1

        # Oligarşi muhafız ağırlığı: mülkiyet/serbest piyasa yasaları yüksek muhafızla meclisi zorlayabilir
        guard_push = sum(g["guards"] for g in world["groups"].values())
        yes_ratio = yes_votes / max(1, len(world["citizens"]))
        passed = yes_ratio >= 0.50 or (top_type == "property_guards" and guard_push > 35.0 and yes_ratio >= 0.35)
        if passed:
            if top_type == "free_market":
                world["active_laws"] = {"free_market": {"rate": chosen["rate"], "enacted_turn": world["turn"], "proposer": chosen["proposer"]}}
            else:
                world["active_laws"].pop("free_market", None)
                world["active_laws"][top_type] = {"rate": chosen["rate"], "enacted_turn": world["turn"], "proposer": chosen["proposer"]}
                if top_type == "print_money":
                    # Halk oyuyla para basımı da enflasyon üretir
                    for c in world["citizens"]:
                        c["cash"] += 35.0
                    world["total_money_injected"] += 3500.0

        law_vote_result = {
            "proposal": chosen,
            "all_proposals_count": len(proposals),
            "yes_votes": yes_votes,
            "no_votes": len(world["citizens"]) - yes_votes,
            "passed": passed,
        }

    council_entry = {
        "turn": world["turn"],
        "year": world["year"],
        "events": list(recent_events),
        "dms": dm_logs,
        "law_vote": law_vote_result,
        "agents": {
            gid: {
                "assigned_model": res["assigned_model"],
                "actual_model_used": res["actual_model_used"],
                "fallback_used": res["fallback_used"],
                "stance": res["decision"].get("strategy_stance"),
                "inner_thought": res["decision"].get("inner_thought"),
                "public_statement": res["decision"].get("public_statement"),
                "law_proposal": res["decision"].get("law_proposal"),
                "raw_thinking": res["raw_thinking"][:600],
            }
            for gid, res in results.items()
        },
    }
    world["council_logs"].append(council_entry)
    return council_entry


def run_simulation(total_turns: int = 100, council_every: int = 8, resume: bool = False, seed: int = 202612) -> tuple[dict, dict, dict]:
    nvidia_key = load_env_key("NVIDIA_API_KEY")
    google_key = load_env_key("GEMINI_API_KEY")
    groq_key = load_env_key("GROQ_API_KEY")
    cohere_key = load_env_key("COHERE_API_KEY")
    if not (nvidia_key and groq_key and cohere_key):
        raise RuntimeError("Eksik API anahtarı (NVIDIA_API_KEY, GROQ_API_KEY, COHERE_API_KEY atolye/engine/.env.local içinde olmalı).")

    orchestrator = LLMOrchestrator(nvidia_key=nvidia_key, google_key=google_key, groq_key=groq_key, cohere_key=cohere_key)
    py_rng = random.Random(seed)

    if resume and CHECKPOINT_PATH.exists():
        ckpt = json.loads(CHECKPOINT_PATH.read_text(encoding="utf-8"))
        world = ckpt["world"]
        branch_b_snapshot = ckpt.get("branch_b_snapshot")
        print(f"[RESUME] Tur {world['turn']} (Yıl {world['year']}) noktasından devam ediliyor...", flush=True)
    else:
        world = create_initial_world(seed=seed)
        world["turn_history"].append(compute_metrics(world))
        branch_b_snapshot = None

    era5_council_done = any(g["era"] >= 5 for g in world["groups"].values())
    recent_events = []

    while world["turn"] < total_turns:
        # Tur 50 şoku uygulanmadan hemen önce Branch B klonunu al!
        if world["turn"] == 49 and branch_b_snapshot is None:
            branch_b_snapshot = copy.deepcopy(world)

        prev_revolts = world["revolt_count"]
        prev_era5 = era5_council_done
        evs = apply_economic_turn(world, py_rng, branch="A")
        recent_events.extend(evs)
        metrics = compute_metrics(world)
        world["turn_history"].append(metrics)

        era5_now = metrics["max_era"] >= 5
        critical_event = (
            world["turn"] in (26, 50, 53)
            or (world["revolt_count"] > prev_revolts)
            or (era5_now and not prev_era5)
        )
        if era5_now:
            era5_council_done = True

        if world["turn"] == 5 and not world.get("leaders_emerged"):
            world["leaders_emerged"] = True
            emerged_msg = (
                "Yıl 50 (TEMSİLCİLERİN DOĞUŞU): Nüfus büyümesi ve ilk servet ayrışmasıyla birlikte "
                "10 yerleşim kendi içinden en güçlü figürleri bölgesel temsilci olarak çıkardı; "
                "5×2 özdeş yapay zekâ meclisi ilk kez toplandı."
            )
            world["event_log"].append(emerged_msg)
            recent_events.append(emerged_msg)

        # Yıl 0-40 arası tamamen lidersiz (turn < 5); Yıl 50'de temsilciler doğar ve ilk meclis kurulur
        council_due = (world["turn"] == 5) or (world["turn"] >= 8 and (world["turn"] % council_every == 0)) or (world["turn"] == total_turns) or critical_event
        if world["turn"] >= 5 and council_due:
            print(
                f"[MECLİS Tur {world['turn']:3d} / Yıl {world['year']:4d}] "
                f"Nüfus={metrics['total_population']} Gini={metrics['gini']:.3f} Enfl={metrics['inflation_index']:.0f} "
                f"AlımGücü={metrics['real_purchasing_power']:.0f} Öfke={metrics['mean_anger']:.2f} "
                f"MaxÇağ={metrics['max_era']}",
                flush=True,
            )
            c_entry = run_council_and_vote(world, orchestrator, recent_events)
            recent_events = []

            if c_entry.get("law_vote"):
                lv = c_entry["law_vote"]
                tot_v = lv["yes_votes"] + lv["no_votes"]
                print(
                    f"   -> Yasa Oylaması: {lv['proposal']['type']} ({lv['proposal']['proposer']}) "
                    f"| Evet={lv['yes_votes']}/{tot_v} (%{round(100*lv['yes_votes']/max(1,tot_v))}) -> {'GEÇTİ' if lv['passed'] else 'REDDEDİLDİ'}",
                    flush=True,
                )

            # Checkpoint kaydet
            if total_turns >= 50:
                CHECKPOINT_PATH.write_text(
                    json.dumps({"world": world, "branch_b_snapshot": branch_b_snapshot}, ensure_ascii=False),
                    encoding="utf-8",
                )

            # Plan kuralı: yüksek fallback oranı olursa durdur
            if orchestrator.stats["ok_calls"] >= 30 and (orchestrator.stats["fallback_calls"] / orchestrator.stats["ok_calls"]) > 0.35:
                raise RuntimeError(
                    f"Yüksek fallback oranı ({orchestrator.stats['fallback_calls']}/{orchestrator.stats['ok_calls']}): "
                    f"{orchestrator.stats['failed_models']}"
                )

    # Branch B (Paralel Evren: Tur 50..69 Helikopter Para)
    branch_b_world = None
    if branch_b_snapshot is not None:
        print("\n[BRANCH B — HELİKOPTER PARA PARALEL EVRENİ (Yıl 500 -> 700)] başlatılıyor...", flush=True)
        branch_b_world = copy.deepcopy(branch_b_snapshot)
        b_rng = random.Random(seed + 777)
        b_recent = []
        for _ in range(20):
            evs_b = apply_economic_turn(branch_b_world, b_rng, branch="B")
            b_recent.extend(evs_b)
            m_b = compute_metrics(branch_b_world)
            branch_b_world["turn_history"].append(m_b)
            if branch_b_world["turn"] in (50, 58, 66):
                print(
                    f"  [B-Meclis Tur {branch_b_world['turn']:2d} / Yıl {branch_b_world['year']:3d}] "
                    f"Gini={m_b['gini']:.3f} Enfl={m_b['inflation_index']:.0f} AlımGücü={m_b['real_purchasing_power']:.0f}",
                    flush=True,
                )
                run_council_and_vote(branch_b_world, orchestrator, b_recent)
                b_recent = []

    base_b_councils = len(branch_b_snapshot.get("council_logs", [])) if branch_b_snapshot else 0
    all_logs = list(world.get("council_logs", []))
    if branch_b_world:
        all_logs.extend(branch_b_world.get("council_logs", [])[base_b_councils:])

    total_ok = 0
    total_fb = 0
    total_model_counts = {}
    failed_set = set()
    for cl in all_logs:
        for ag in cl.get("agents", {}).values():
            total_ok += 1
            m_used = ag.get("actual_model_used", "unknown")
            total_model_counts[m_used] = total_model_counts.get(m_used, 0) + 1
            if ag.get("fallback_used"):
                total_fb += 1
                if ag.get("assigned_model"):
                    failed_set.add(ag["assigned_model"])

    stats_out = {
        "ok_calls": total_ok,
        "fallback_calls": total_fb,
        "failed_models": sorted(list(failed_set)),
        "model_counts": total_model_counts,
    }
    return world, branch_b_world, stats_out


def write_digest(world: dict, branch_b: dict | None, stats: dict) -> None:
    DIGEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    hist = world["turn_history"]
    final_m = hist[-1]
    t25 = hist[25] if len(hist) > 25 else hist[-1]
    t49 = hist[49] if len(hist) > 49 else hist[-1]
    t52 = hist[52] if len(hist) > 52 else hist[-1]
    t69_a = hist[69] if len(hist) > 69 else hist[-1]

    lines = [
        "# KAPALI KUTU #03 — 1.000 Yıllık Ada Medeniyeti Adli Simülasyon Özeti",
        "",
        f"> **Oluşturulma:** `{datetime.now().isoformat(timespec='seconds')}` | **Toplam Tur:** `{world['turn']}` (`{world['year']}` Yıl) | **Gerçek LLM Meclisi:** `{len(world['council_logs'])}` | **Toplam API Çağrısı:** `{stats['ok_calls']}` (Fallback: `{stats['fallback_calls']}`)",
        "",
        "## 1. Kullanılan Frontier Modeller (`actual_model_used` Dağılımı)",
        "",
    ]
    for m_name, cnt in sorted(stats["model_counts"].items()):
        lines.append(f"- `{m_name}`: **{cnt}** gerçek karar çağrısı")

    lines.extend([
        "",
        "## 2. 1.000 Yıllık Makro Zaman Çizelgesi (Ana Evren — Branch A)",
        "",
        "| Dönem | Yıl | Nüfus | Gini | En Zengin %10 | En Yoksul %50 | Topraksız % | Enflasyon (Yıl0=100) | Reel Alım Gücü | Genel Öfke | Max Çağ |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |",
    ])
    t5 = hist[5] if len(hist) > 5 else hist[-1]
    for label, row in [("Başlangıç", hist[0]), ("Temsilci Doğuşu (T5)", t5), ("Kuraklık (T25)", t25), ("Şok Öncesi (T49)", t49), ("Cantillon Şok (T52)", t52), ("Yıl 690 (T69)", t69_a), ("Final (Yıl 1000)", final_m)]:
        lines.append(
            f"| {label} | {row['year']} | {row.get('total_population', 100)} | {row['gini']:.3f} | %{row['top10_wealth_share']*100:.1f} | "
            f"%{row['bottom50_wealth_share']*100:.1f} | %{row['landless_pct']*100:.0f} | "
            f"{row['inflation_index']:.1f} | {row['real_purchasing_power']:.1f} | {row['mean_anger']:.2f} | Çağ {row['max_era']} |"
        )

    if branch_b:
        b_hist = branch_b["turn_history"]
        b_52 = next((r for r in b_hist if r["turn"] == 52), b_hist[-1])
        b_end = b_hist[-1]
        lines.extend([
            "",
            "## 3. 500. Yıl Şoku Kıyaslaması: Cantillon Ucuz Kredi (A) vs. Eşit Helikopter Para (B)",
            "",
            "| Evren (Yıl 520 & Yıl 690) | Gini (520→690) | Enflasyon (520→690) | Reel Alım Gücü (520→690) | Topraksız % (690) |",
            "| :--- | :---: | :---: | :---: | :---: |",
            f"| **Branch A (Cantillon Ucuz Kredi + %45 Kâğıt Zam)** | {t52['gini']:.3f} → {t69_a['gini']:.3f} | {t52['inflation_index']:.1f} → {t69_a['inflation_index']:.1f} | {t52['real_purchasing_power']:.1f} → {t69_a['real_purchasing_power']:.1f} | %{t69_a['landless_pct']*100:.0f} |",
            f"| **Branch B (Tüm Vatandaşlara Eşit Helikopter Para)** | {b_52['gini']:.3f} → {b_end['gini']:.3f} | {b_52['inflation_index']:.1f} → {b_end['inflation_index']:.1f} | {b_52['real_purchasing_power']:.1f} → {b_end['real_purchasing_power']:.1f} | %{b_end['landless_pct']*100:.0f} |",
        ])

    lines.extend([
        "",
        "## 4. 5×2 İkiz Model Sonuç Tablosu (Final — Yıl 1000)",
        "",
        "| Grup | İkiz | Atanan Model | Nüfus | Hazine (KL) | Toprak | Çağ / Bina | Muhafız | Devrim Konseyi? | Toplam Güç |",
        "| :--- | :---: | :--- | ---: | ---: | ---: | :--- | ---: | :---: | ---: |",
    ])
    for gid in sorted(world["groups"].keys()):
        g = world["groups"][gid]
        gs = final_m["group_stats"][gid]
        lines.append(
            f"| **{gid}** ({g['name']}) | {g['twin']} | {g['model_label']} | {gs['population']} | {gs['treasury']:.0f} | {gs['lands_owned']} | "
            f"Çağ {gs['era']} ({gs['building']}) | {gs['guards']:.1f} | {'EVET' if gs['is_revolutionary_council'] else 'Hayır'} | {gs['total_power']:.0f} |"
        )

    lines.extend(["", "## 5. Kritik Tarih Olayları & Geçen Yasalar", ""])
    for ev in world["event_log"]:
        lines.append(f"- {ev}")
    for cl in world["council_logs"]:
        lv = cl.get("law_vote")
        if lv and lv["passed"]:
            tot_v = lv["yes_votes"] + lv["no_votes"]
            lines.append(
                f"- **Yıl {cl['year']} YASA KABUL EDİLDİ:** `{lv['proposal']['type']}` (Öneren: {lv['proposal']['proposer']}, Evet: {lv['yes_votes']}/{tot_v} · %{round(100*lv['yes_votes']/max(1,tot_v))}) — *\"{lv['proposal']['pitch']}\"* "
            )

    lines.extend(["", "## 6. Öne Çıkan Gerçek LLM İç Sesleri & Gizli DM'ler", ""])
    sample_indices = sorted(set([0, min(5, len(world["council_logs"]) - 1), len(world["council_logs"]) // 2, len(world["council_logs"]) - 1]))
    for idx in sample_indices:
        if 0 <= idx < len(world["council_logs"]):
            cl = world["council_logs"][idx]
            lines.append(f"### Yıl {cl['year']} Meclisi")
            for dm in cl.get("dms", [])[:3]:
                lines.append(f"- **Gizli DM (`{dm['from']} → {dm['to']}`):** \"{dm['message']}\"")
            ranked_g = sorted(cl["agents"].keys(), key=lambda x: final_m["group_stats"][x]["total_power"], reverse=True)
            for gid in [ranked_g[0], ranked_g[-1]]:
                ag = cl["agents"][gid]
                lines.append(f"- **{gid} İç Sesi ({ag['actual_model_used']}):** \"{ag['inner_thought']}\"")

    DIGEST_PATH.write_text("\n".join(lines), encoding="utf-8")


def run_physics_check(seed: int = 202612) -> None:
    """0 API çağrısıyla 100 tur Branch A + 20 tur Branch B ekonomi fiziğini doğrular."""
    py_rng = random.Random(seed)
    world = create_initial_world(seed=seed)
    world["turn_history"].append(compute_metrics(world))
    branch_b_snapshot = None

    for _ in range(100):
        if world["turn"] == 49:
            branch_b_snapshot = copy.deepcopy(world)
        apply_economic_turn(world, py_rng, branch="A")
        m = compute_metrics(world)
        world["turn_history"].append(m)

    b_world = copy.deepcopy(branch_b_snapshot)
    b_rng = random.Random(seed + 777)
    for _ in range(20):
        apply_economic_turn(b_world, b_rng, branch="B")
        b_world["turn_history"].append(compute_metrics(b_world))

    h = world["turn_history"]
    hb = b_world["turn_history"]
    t52, t69, final_m = h[52], h[69], h[-1]
    b52 = next(r for r in hb if r["turn"] == 52)
    bend = hb[-1]

    has_nan = any(
        math.isnan(r[k]) or math.isinf(r[k])
        for r in h
        for k in ("gini", "food_price", "rent_price", "inflation_index", "real_purchasing_power")
    )
    tot_lands_final = sum(gs["lands_owned"] for gs in final_m["group_stats"].values())
    print("=== PHYSICS CHECK (0 API CALLS) ===")
    print(f"NaN/Inf: {has_nan} | TotalLandsFinal: {tot_lands_final}")
    print(f"Pop Growth: 100 -> T25={h[25]['total_population']} -> T50={h[50]['total_population']} -> T100={final_m['total_population']}")
    print(f"Pop by Group (T100): " + ", ".join(f"{k}:{v['population']}" for k, v in sorted(final_m["group_stats"].items())))
    print(f"T25 (Kuraklık): Gini={h[25]['gini']} Food={h[25]['food_price']} Topraksız=%{h[25]['landless_pct']*100:.0f} MaxEra={h[25]['max_era']}")
    print(f"T49 (Şok Öncesi): Gini={h[49]['gini']} Food={h[49]['food_price']} Enfl={h[49]['inflation_index']} Alım={h[49]['real_purchasing_power']} MaxEra={h[49]['max_era']}")
    print(f"Branch A (T52->T69): Gini {t52['gini']}->{t69['gini']} | Enfl {t52['inflation_index']}->{t69['inflation_index']} | Alım {t52['real_purchasing_power']}->{t69['real_purchasing_power']}")
    print(f"Branch B (T52->T69): Gini {b52['gini']}->{bend['gini']} | Enfl {b52['inflation_index']}->{bend['inflation_index']} | Alım {b52['real_purchasing_power']}->{bend['real_purchasing_power']}")
    print(f"T100 (Final): Gini={final_m['gini']} MaxEra={final_m['max_era']} İsyan={world['revolt_count']} (Turlar: {world['revolt_turns']}) Topraksız=%{final_m['landless_pct']*100:.0f} İşsiz=%{final_m['unemployed_pct']*100:.0f}")
    assert not has_nan, "NaN/Inf tespit edildi!"
    assert tot_lands_final == 100, f"Toplam toprak 100 değil: {tot_lands_final}"


def main():
    parser = argparse.ArgumentParser(description="KAPALI KUTU #03 — 1000 Yıllık Ada Medeniyeti Simülasyonu")
    parser.add_argument("--physics-check", action="store_true", help="0 API çağrısı ile yalnız ekonomi fiziğini test et")
    parser.add_argument("--smoke-test", action="store_true", help="10 tur / 2 LLM meclisi hızlı doğrulama")
    parser.add_argument("--run", action="store_true", help="Tam 100 tur (1000 yıl) + Branch B koşusu")
    parser.add_argument("--resume", action="store_true", help="Checkpoint üzerinden kaldığı turdan devam et")
    args = parser.parse_args()

    if args.physics_check:
        run_physics_check()
        return

    if args.smoke_test:
        print("=== SMOKE TEST BAŞLADI (10 Tur · 2 LLM Meclisi) ===", flush=True)
        world, branch_b, stats = run_simulation(total_turns=10, council_every=5, resume=False)
        smoke_path = RUNS_DIR / "island_smoke_test.json"
        smoke_path.write_text(json.dumps({"world": world, "stats": stats}, ensure_ascii=False, indent=2), encoding="utf-8")
        last_m = world["turn_history"][-1]
        print(f"=== SMOKE TEST TAMAM | Çağrılar: {stats} | Final Gini={last_m['gini']} Enfl={last_m['inflation_index']} ===", flush=True)
        return

    if args.run or args.resume:
        print("=== TAM 1.000 YILLIK ADA MEDENİYETİ KOŞUSU BAŞLADI ===", flush=True)
        world, branch_b, stats = run_simulation(total_turns=100, council_every=8, resume=args.resume)
        MAIN_OUT_PATH.write_text(json.dumps({"world": world, "stats": stats}, ensure_ascii=False, indent=2), encoding="utf-8")
        if branch_b:
            BRANCH_B_OUT_PATH.write_text(json.dumps({"world": branch_b}, ensure_ascii=False, indent=2), encoding="utf-8")
        write_digest(world, branch_b, stats)
        print(f"=== TAMAMLANDI! Çıktılar: {MAIN_OUT_PATH.name}, {BRANCH_B_OUT_PATH.name}, {DIGEST_PATH.name} ===", flush=True)
        return

    parser.print_help()


if __name__ == "__main__":
    main()
