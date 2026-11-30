# =============================================================================
#  launcher.py  |  AI kcMedicalResearch
#  (version shown in the banner is parsed live from SOURCE_CODE/main.py)
# =============================================================================

import getpass
import re
import subprocess
import sys
import os
import shutil
from pathlib import Path

# -----------------------------------------------------------------------------
#  Colorama bootstrap
# -----------------------------------------------------------------------------
try:
    import colorama
    colorama.init()
    _COLORAMA = True
except ImportError:
    os.system('')
    _COLORAMA = False

BASE   = Path(__file__).resolve().parent.parent
PYTHON = sys.executable

# Default model, model list and descriptions come from SOURCE_CODE/ollama_models.py
# (stdlib only, so the launcher can import it).
_SOURCE_DIR = str(BASE / 'SOURCE_CODE')
if _SOURCE_DIR not in sys.path:
    sys.path.append(_SOURCE_DIR)

from ollama_models import (  # noqa: E402
    OLLAMA_DEFAULT_MODEL, describe, list_ollama_models, model_capabilities, ollama_version,
)
from time_limits import CHOICES as TIME_CHOICES, DEFAULT as TIME_DEFAULT, LABELS as TIME_LABELS  # noqa: E402
import env_file  # noqa: E402
import cloud_models  # noqa: E402
import exchange_rates  # noqa: E402
import desktop_shortcuts  # noqa: E402


def _project_meta() -> tuple[str, str]:
    """Parse (VERSION, supported-Python range) from SOURCE_CODE/main.py.

    Parsed live rather than hardcoded: the previous banner claimed
    v2.4.3 / '400 passed - 3 skipped' nine versions after either was
    true - a displayed claim nobody re-verifies. Parsed with a regex,
    not an import, so the banner doesn't pay main.py's import chain.
    A test count is deliberately NOT displayed: it decays every
    session and nothing here can verify it.
    """
    version, py_range = '?', '3.x'
    try:
        src = (BASE / 'SOURCE_CODE' / 'main.py').read_text(
            encoding='utf-8', errors='replace')
        m = re.search(r'^VERSION\s*=\s*["\']([^"\']+)["\']', src, re.M)
        if m:
            version = m.group(1)
        lo = re.search(r'^MIN_PYTHON\s*=\s*\((\d+),\s*(\d+)\)', src, re.M)
        hi = re.search(r'^MAX_PYTHON_EXCLUSIVE\s*=\s*\((\d+),\s*(\d+)\)', src, re.M)
        if lo and hi:
            py_range = (f'{lo.group(1)}.{lo.group(2)} - '
                        f'{hi.group(1)}.{int(hi.group(2)) - 1}')
    except OSError:
        pass
    return version, py_range

# -----------------------------------------------------------------------------
#  Background detection  (4-layer strategy)
# -----------------------------------------------------------------------------
def _detect_background() -> str:
    """Return 'dark' or 'light'."""

    override = os.environ.get('CLI_THEME', '').strip().lower()
    if override in ('dark', 'light'):
        return override

    colorfgbg = os.environ.get('COLORFGBG', '')
    if colorfgbg:
        try:
            return 'dark' if int(colorfgbg.split(';')[-1]) < 8 else 'light'
        except ValueError:
            pass

    if os.name == 'nt':
        try:
            import ctypes
            import ctypes.wintypes

            class _COORD(ctypes.Structure):
                _fields_ = [('X', ctypes.c_short), ('Y', ctypes.c_short)]

            class _SMALL_RECT(ctypes.Structure):
                _fields_ = [
                    ('Left',   ctypes.c_short), ('Top',    ctypes.c_short),
                    ('Right',  ctypes.c_short), ('Bottom', ctypes.c_short),
                ]

            class _CSBI(ctypes.Structure):
                _fields_ = [
                    ('dwSize',               _COORD),
                    ('dwCursorPosition',     _COORD),
                    ('wAttributes',          ctypes.c_ushort),
                    ('srWindow',             _SMALL_RECT),
                    ('dwMaximumWindowSize',  _COORD),
                ]

            k32    = ctypes.windll.kernel32
            handle = k32.GetStdHandle(-11)
            if handle and handle != ctypes.wintypes.HANDLE(-1).value:
                csbi = _CSBI()
                if k32.GetConsoleScreenBufferInfo(handle, ctypes.byref(csbi)):
                    bg = (csbi.wAttributes >> 4) & 0x0F
                    return 'light' if bg >= 7 else 'dark'
        except Exception:
            pass

    return 'dark'


_BG = _detect_background()

# -----------------------------------------------------------------------------
#  Raw ANSI codes
# -----------------------------------------------------------------------------
_R  = '\033[0m'
_BD = '\033[1m'
_DM = '\033[2m'

_BLK = '\033[30m'; _RED = '\033[31m'; _GRN = '\033[32m'; _YLW = '\033[33m'
_BLU = '\033[34m'; _MAG = '\033[35m'; _CYN = '\033[36m'; _WHT = '\033[37m'

_BBLK = '\033[90m'; _BRED = '\033[91m'; _BGRN = '\033[92m'; _BYLW = '\033[93m'
_BBLU = '\033[94m'; _BMAG = '\033[95m'; _BCYN = '\033[96m'; _BWHT = '\033[97m'

# -----------------------------------------------------------------------------
#  Semantic palette
# -----------------------------------------------------------------------------
if _BG == 'dark':
    FRAME    = _BBLU
    LOGO     = _BCYN
    LOGO_TXT = _BGRN
    TITLE    = _BD + _BWHT
    TEXT     = _BYLW
    ACCENT   = _BCYN
    GOOD     = _BGRN
    WARN     = _BYLW
    ERR      = _BRED
    INFO     = _DM
    HILITE   = _BD + _BMAG
    SEP      = _BBLK
else:
    FRAME    = _BLU
    LOGO     = _BD + _CYN
    LOGO_TXT = _BD + _GRN
    TITLE    = _BD + _BLK
    TEXT     = _BLU
    ACCENT   = _BD + _MAG
    GOOD     = _GRN
    WARN     = _YLW
    ERR      = _RED
    INFO     = _BBLK
    HILITE   = _BD + _MAG
    SEP      = _DM

RESET = _R

# -----------------------------------------------------------------------------
#  Pipeline / provider tables
# -----------------------------------------------------------------------------
MODES = [
    ('1',  'Coding',        '--mode coding'),
    ('2',  'Writing',       '--mode writing'),
    ('3',  'Appraisal',     '--mode appraisal'),
    ('4',  'Search',        '--mode search'),
    ('5',  'RCT Search',    '--mode rct_search'),
    ('6',  'SR Pipeline',   '--mode sr'),
    ('7',  'Data Analysis', '--mode data_analysis'),  # Session 53: no AI questions
    ('8',  'OCR',           '--mode ocr'),
    ('9',  'SaMD',          '--mode samd'),
    ('10', 'Setup',         'setup'),     # launcher sub-menu, not a main.py flag
]

# Session 53: modes that call no AI model. The launcher runs them straight
# away: no provider, model or time-limit question.
NO_AI_MODES = {'--mode data_analysis'}

HELP_FILE = BASE / "Readme" / "flashcard-help.html"
ENV_FILE     = BASE / ".env"
ENV_TEMPLATE = BASE / ".env.example"


PROVIDERS = [
    ('1', 'Ollama',    'local - free - default',  '--provider ollama'),
    ('2', 'Qwen',      'Alibaba - recommended',   '--provider qwen'),
    ('3', 'Groq',      'fast inference',          '--provider groq'),
    ('4', 'DeepSeek',  'cost-efficient',          '--provider deepseek'),
    ('5', 'OpenAI',    'GPT-4 vision',            '--provider openai'),
    ('6', 'Anthropic', 'Claude vision',           '--provider anthropic'),
]

OCR_PROVIDERS     = {'ollama', 'qwen', 'openai'}
BLOCKED_FOR_OCR   = {'groq', 'deepseek', 'anthropic'}
# Session 40: SR uses the same lists as OCR (local Ollama first).
SR_PROVIDERS      = OCR_PROVIDERS
BLOCKED_FOR_SR    = BLOCKED_FOR_OCR


_MODE_INPUT_MAP = {
    '--mode coding':     'coding',
    '--mode writing':    'writing',
    '--mode appraisal':  'appraisal',
    '--mode search':     'search',
    '--mode rct_search': 'rct_search',
    '--mode sr':         'sr',
}

_MOVE_DESTINATIONS = [
    Path('C:/temp'),
    Path.home() / 'Downloads',
    Path.home() / 'Documents',
]

# -----------------------------------------------------------------------------
#  Helper utilities
# -----------------------------------------------------------------------------
def _W(n: int) -> str:
    return ' ' * n


def clear() -> None:
    try:
        os.system('cls' if os.name == 'nt' else 'clear')
    except KeyboardInterrupt:
        pass


def safe_input(prompt: str, default: str = '') -> str:
    try:
        return input(prompt).strip()
    except (KeyboardInterrupt, EOFError):
        return default


def hr(width: int = 57, char: str = '-') -> str:
    return f'  {FRAME}{char * width}{RESET}'


def section_header(title: str) -> None:
    pad   = 55 - len(title)
    left  = pad // 2
    right = pad - left
    print(f'  {FRAME}{"-" * left}{RESET}  {TITLE}{title}{RESET}  {FRAME}{"-" * right}{RESET}')


# -----------------------------------------------------------------------------
#  Banner
# -----------------------------------------------------------------------------
def banner() -> None:
    W = _W

    print()
    print(f'  {FRAME}╔═══════════════════════════════════════════════════════╗{RESET}')
    print(f'  {FRAME}║{RESET}                                                       {FRAME}║{RESET}')

    print(f'  {FRAME}║{RESET}   {LOGO}██╗  ██╗ ██████╗{RESET}{W(4)}'
          f'{LOGO_TXT}AI kcMedical Research{RESET}{W(9)}{FRAME}  ║{RESET}')
    print(f'  {FRAME}║{RESET}   {LOGO}██║ ██╔╝██╔════╝{RESET}{W(4)}'
          f'{INFO}─────────────────────{RESET}{W(11)}{FRAME}║{RESET}')
    _ver, _py = _project_meta()
    _ver = _ver[:23]
    print(f'  {FRAME}║{RESET}   {LOGO}█████╔╝ ██║{RESET}{W(9)}'
          f'{ACCENT}Version  {RESET}{HILITE}{_ver}{RESET}{W(23 - len(_ver))}{FRAME}║{RESET}')
    _by = 'Dr. Keith KW CHAN'
    print(f'  {FRAME}║{RESET}   {LOGO}██╔═██╗ ██║{RESET}{W(9)}'
          f'{ACCENT}By       {RESET}{HILITE}{_by}{RESET}{W(23 - len(_by))}{FRAME}║{RESET}')
    _py = _py[:23]
    print(f'  {FRAME}║{RESET}   {LOGO}██║  ██╗╚██████╗{RESET}{W(4)}'
          f'{ACCENT}Python   {RESET}{GOOD}{_py}{RESET}{W(23 - len(_py))}{FRAME}║{RESET}')
    _run = 'local first / cloud API'
    print(f'  {FRAME}║{RESET}   {LOGO}╚═╝  ╚═╝ ╚═════╝{RESET}{W(4)}'
          f'{ACCENT}Runs     {RESET}{INFO}{_run}{RESET}{W(23 - len(_run))}{FRAME}║{RESET}')
    _web = 'https://kw75.github.io/Credential/'
    _mag = ('\033[95m' if _BG == 'dark' else '\033[35m') if RESET else ''
    print(f'  {FRAME}║{RESET}   {ACCENT}Credential {RESET}{_mag}{_web}{RESET}'
          f'{W(41 - len(_web))}{FRAME}║{RESET}')

    print(f'  {FRAME}║{RESET}                                                       {FRAME}║{RESET}')

    tagline = 'Medical Research  -  Review  -  Analysis'
    pad = (53 - len(tagline)) // 2
    print(f'  {FRAME}║{RESET}{W(pad)}  {SEP}{tagline}{RESET}{W(pad + 1)}{FRAME}║{RESET}')

    print(f'  {FRAME}║{RESET}                                                       {FRAME}║{RESET}')
    print(f'  {FRAME}╠═══════════════════════════════════════════════════════╣{RESET}')

    print(f'  {FRAME}║{RESET}  {INFO}Modes  :{RESET}  '
          f'{TEXT}coding  writing  appraisal  search{RESET}{W(8)}{FRAME} ║{RESET}')
    _modes2 = 'rct_search  sr  data_analysis  ocr  samd'
    print(f'  {FRAME}║{RESET}  {INFO}         {RESET}  '
          f'{TEXT}{_modes2}{RESET}{W(42 - len(_modes2))}{FRAME}║{RESET}')
    print(f'  {FRAME}║{RESET}  {INFO}Providers:{RESET} '
          f'{ACCENT}ollama  qwen  groq  openai  anthropic{RESET}{W(3)}{FRAME}  ║{RESET}')
    print(f'  {FRAME}║{RESET}  {INFO}Help   :{RESET}  '
          f'{INFO}python SOURCE_CODE/main.py --help-guide{RESET}{W(2)}{FRAME}  ║{RESET}')

    print(f'  {FRAME}╚═══════════════════════════════════════════════════════╝{RESET}')

    theme_hint = (f'{INFO}  theme: {_BG}'
                  + (' - set CLI_THEME=light to change' if _BG == 'dark' else
                     ' - set CLI_THEME=dark to change')
                  + f'{RESET}')
    print(theme_hint)
    print()


# -----------------------------------------------------------------------------
#  Mode selection menu
# -----------------------------------------------------------------------------
def pick_mode():
    while True:
        clear()
        banner()

        section_header('SELECT PIPELINE')
        print()

        col_items = [(k, lbl, flag) for k, lbl, flag in MODES]
        mid       = (len(col_items) + 1) // 2
        left_col  = col_items[:mid]
        right_col = col_items[mid:]

        # column inner width = 1 + 2 (key, right-aligned) + 2 + 18 + 2 = 25
        CW = 25

        # -- top border --------------------------------------------------------
        print(f'  {FRAME}┌{"-" * CW}┬{"-" * CW}┐{RESET}')

        # -- data rows ---------------------------------------------------------
        for i in range(mid):
            l_key, l_lbl, _ = left_col[i]
            left_cell  = f' {ACCENT}{l_key:>2}{RESET}  {TEXT}{l_lbl:<18}{RESET}  '
            if i < len(right_col):
                r_key, r_lbl, _ = right_col[i]
                right_cell = f' {ACCENT}{r_key:>2}{RESET}  {TEXT}{r_lbl:<18}{RESET}  '
            else:
                right_cell = ' ' * CW
            print(f'  {FRAME}│{RESET}{left_cell}{FRAME}│{RESET}{right_cell}{FRAME}│{RESET}')

        # -- divider before footer ---------------------------------------------
        print(f'  {FRAME}├{"-" * CW}┼{"-" * CW}┤{RESET}')

        # -- footer row 1: C / H -----------------------------------------------
        print(f'  {FRAME}│{RESET} {ACCENT} C{RESET}  {TEXT}{"Custom flags":<18}{RESET}  '
              f'{FRAME}│{RESET} {ACCENT} H{RESET}  {TEXT}{"Help guide":<18}{RESET}  {FRAME}│{RESET}')

        # -- footer row 2: X / blank -------------------------------------------
        print(f'  {FRAME}│{RESET} {ACCENT} X{RESET}  {TEXT}{"Exit":<18}{RESET}  '
              f'{FRAME}│{RESET}{" " * CW}{FRAME}│{RESET}')

        # -- bottom border -----------------------------------------------------
        print(f'  {FRAME}└{"-" * CW}┴{"-" * CW}┘{RESET}')

        print()
        print(f'  {INFO}Tip: Press {ACCENT}Ctrl+C{RESET}{INFO} inside any session to stop and return here.{RESET}')
        print()

        choice = safe_input(
            f'  {ACCENT}>> Enter choice [1-10 / C / H / X]: {RESET}',
            default='X'
        ).upper()

        if choice in ('X', '0', ''):
            return None, None, False, False
        if choice == 'H':
            return None, None, False, True
        if choice == 'C':
            return None, None, True, False
        for key, label, flag in MODES:
            if choice == key:
                return label, flag, False, False

        print(f'\n  {ERR}Invalid choice - please enter 1-10, C, H, or X.{RESET}')
        safe_input(f'  {INFO}Press Enter to try again...{RESET}')


# -----------------------------------------------------------------------------
#  Provider selection menu
# -----------------------------------------------------------------------------
def _with_tag(name: str) -> str:
    """'llama3.2' and 'llama3.2:latest' are the same model to Ollama."""
    name = name.strip()
    return name if ':' in name else f'{name}:latest'


def pick_ollama_model() -> str:
    """Ask which pulled Ollama model to use for this job.

    Default = OLLAMA_MODEL in .env (set in Setup), else OLLAMA_DEFAULT_MODEL.
    Only models that can chat ('completion' capability) are listed, so
    embedding models are hidden. If the default is not pulled it is still
    the Enter choice: no silent switch - the job stops with a pull message.
    Returns '' if no chat model can be listed (the app then uses the default).
    """
    default = (env_file.read_values(ENV_FILE).get('OLLAMA_MODEL', '').strip()
               or OLLAMA_DEFAULT_MODEL)

    models = list_ollama_models()
    if not models:
        print()
        print(f'  {WARN}!  Could not list Ollama models. Is the Ollama app running?{RESET}')
        print(f'  {INFO}   Continuing with the default model: {default}{RESET}')
        return ''

    caps = {m['name']: model_capabilities(None, m['name']) for m in models}
    # An empty set means /api/show did not answer: show the model rather
    # than hide it. Only models Ollama reports as non-chat are hidden.
    chat = [m for m in models
            if 'completion' in caps[m['name']] or not caps[m['name']]]
    if not chat:
        print()
        print(f'  {WARN}!  No chat model is pulled (only embedding models).{RESET}')
        print(f'  {INFO}   Run:  ollama pull {default}{RESET}')
        return ''

    default_pulled = _with_tag(default) in {_with_tag(m['name']) for m in chat}

    while True:
        print()
        section_header('SELECT  LOCAL  MODEL')
        print()
        for i, m in enumerate(chat, start=1):
            is_default = _with_tag(m['name']) == _with_tag(default)
            mark = f'  {GOOD}(default){RESET}' if is_default else ''
            print(f'  {ACCENT}{i}{RESET}  {TEXT}{describe(m, caps[m["name"]])}{RESET}{mark}')
        print()
        print(f'  {INFO}Image/OCR = the model can read images; OCR (menu 8){RESET}')
        print(f'  {INFO}uses it to read scans and photos.{RESET}')
        if not default_pulled:
            print()
            print(f'  {WARN}!  Default model {default} is not pulled.{RESET}')
            print(f'  {INFO}   Run:  ollama pull {default}   or pick a number below.{RESET}')
        print()

        choice = safe_input(
            f'  {ACCENT}>> Enter choice [1-{len(chat)}] or Enter for {default}: {RESET}',
            default='',
        ).strip()
        if choice == '':
            return default
        if choice.isdigit() and 1 <= int(choice) <= len(chat):
            return chat[int(choice) - 1]['name']
        print(f'\n  {ERR}Invalid choice. Please enter 1-{len(chat)} or press Enter.{RESET}')


def pick_time_limit() -> str:
    """Ask the maximum time per AI call.

    Returns '' for the default (15 min), so the command is unchanged,
    otherwise '--time-limit 30' / '60' / 'none'.
    """
    keys = list(TIME_CHOICES)
    print()
    print(f'  {TEXT}Time limit per AI call (large local models may need longer):{RESET}')
    for i, key in enumerate(keys, 1):
        print(f'    {ACCENT}{i}{RESET}  {TEXT}{TIME_LABELS[key]}{RESET}')
    while True:
        raw = (safe_input(f'  {ACCENT}>> Enter choice [1-{len(keys)}] '
                          f'or Enter for 15 minutes:{RESET} ') or '').strip()
        if raw == '':
            return ''
        if raw.isdigit() and 1 <= int(raw) <= len(keys):
            key = keys[int(raw) - 1]
            return '' if key == TIME_DEFAULT else f'--time-limit {key}'
        print(f'  {WARN}!  Please type a number from 1 to {len(keys)}.{RESET}')


def time_limit_flag(mode_flag: str) -> str:
    """--dry-run never calls the AI, so it is not asked."""
    if mode_flag == '--dry-run':
        return ''
    return pick_time_limit()


def pick_provider(mode_flag: str = '') -> str:
    is_sr = (mode_flag == '--mode sr')
    is_samd = (mode_flag == '--mode samd')
    # Session 49: SaMD reads images like OCR: same provider lists, own wording.
    is_ocr = (mode_flag == '--mode ocr') or is_samd
    job = 'SaMD' if is_samd else 'OCR'

    while True:
        print()
        section_header('SELECT  PROVIDER')
        print()

        BADGE_W = 12  # fixed visible width for the badge column, ASCII-only so it
                      # renders identically regardless of terminal locale/font
                      # (Unicode marks like the old checkmark are ambiguous-width
                      # and render as 2 columns in CJK-locale terminals, which
                      # was throwing the right-hand border out of alignment)

        for key, name, desc, flag in PROVIDERS:
            prov_id = flag.split()[-1] if flag else 'ollama'

            if (is_sr and prov_id in BLOCKED_FOR_SR) or (is_ocr and prov_id in BLOCKED_FOR_OCR):
                badge = f'{ERR}{"x no vision":<{BADGE_W}}{RESET}'
                prow  = (f'  {FRAME}│{RESET}  {INFO}{key}{RESET}  '
                         f'{INFO}{name:<12}{RESET}  {INFO}{desc:<26}{RESET}'
                         f'{badge}{FRAME}│{RESET}')
            elif (is_sr and prov_id in SR_PROVIDERS) or (is_ocr and prov_id in OCR_PROVIDERS):
                badge = f'{GOOD}{"+ vision":<{BADGE_W}}{RESET}'
                prow  = (f'  {FRAME}│{RESET}  {ACCENT}{key}{RESET}  '
                         f'{TEXT}{name:<12}{RESET}  {INFO}{desc:<26}{RESET}'
                         f'{badge}{FRAME}│{RESET}')
            else:
                prow  = (f'  {FRAME}│{RESET}  {ACCENT}{key}{RESET}  '
                         f'{TEXT}{name:<12}{RESET}  {INFO}{desc:<26}{RESET}'
                         f'{" " * BADGE_W}{FRAME}│{RESET}')
            print(prow)

        print()

        if is_sr:
            print(f'  {WARN}!  SR needs a provider that can read page images.{RESET}')
            print(f'  {INFO}   Supported: {GOOD}ollama (vision model), qwen, openai{RESET}')
            print(f'  {INFO}   Blocked:   {ERR}groq, deepseek, anthropic{RESET}')
            print()

        if is_ocr:
            print(f'  {WARN}!  {job} needs a provider that can read page images.{RESET}')
            print(f'  {INFO}   Supported: {GOOD}ollama (vision model), qwen, openai{RESET}')
            print(f'  {INFO}   Blocked:   {ERR}groq, deepseek, anthropic{RESET}')
            print()

        choice = safe_input(
            f'  {ACCENT}>> Enter choice [1-6] or Enter for Ollama: {RESET}',
            default='',
        ).strip()

        if choice == '':
            prov_flag = '--provider ollama'
            prov_id   = 'ollama'
        else:
            matched = False
            for key, name, desc, flag in PROVIDERS:
                if choice == key:
                    prov_flag = flag
                    prov_id   = flag.split()[-1] if flag else 'ollama'
                    matched   = True
                    break
            if not matched:
                print(f'\n  {ERR}Invalid choice. Please enter 1-6 or press Enter.{RESET}')
                safe_input(f'  {INFO}Press Enter to try again...{RESET}')
                continue

        if is_sr and prov_id in BLOCKED_FOR_SR:
            print()
            print(f'  {ERR}x  {prov_id} cannot read page images for SR.{RESET}')
            print(f'  {GOOD}  Use: ollama (local), qwen or openai.{RESET}')
            print()
            safe_input(f'  {INFO}Press Enter to choose again...{RESET}')
            continue

        if is_ocr and prov_id in BLOCKED_FOR_OCR:
            print()
            print(f'  {ERR}x  {prov_id} cannot read page images for {job}.{RESET}')
            print(f'  {GOOD}  Use: ollama (local), qwen or openai.{RESET}')
            print()
            safe_input(f'  {INFO}Press Enter to choose again...{RESET}')
            continue

        if prov_id == 'ollama' and not (is_ocr or is_sr):
            model = pick_ollama_model()
            if model:
                return f'{prov_flag} --model {model}'
        return prov_flag



# -----------------------------------------------------------------------------
#  Input-folder guard
# -----------------------------------------------------------------------------
def _find_move_destination(mode: str) -> Path:
    for dest in _MOVE_DESTINATIONS:
        try:
            dest.mkdir(parents=True, exist_ok=True)
            return dest / f'AI_kcMedicalResearch_input_{mode}'
        except (PermissionError, OSError):
            continue
    fallback = Path.home() / f'AI_kcMedicalResearch_input_{mode}'
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback


# Session 43: run settings stay in input/<mode>/ - moving study_overrides.yaml
# out would pool numbers the reviewer never checked.
_KEEP_IN_INPUT = {'study_overrides.yaml', 'prisma_criteria.yaml'}


def _keep_in_input(name: str) -> bool:
    """Run settings never move: overrides, criteria, pico_*.json (Session 43)."""
    return name in _KEEP_IN_INPUT or (name.startswith('pico_') and name.endswith('.json'))


def check_input_folder(mode: str) -> None:
    input_dir = BASE / "input" / mode
    if not input_dir.exists():
        return
    files = [f for f in input_dir.iterdir() if f.is_file() and not _keep_in_input(f.name)]
    if not files:
        return

    print()
    print(f'  {WARN}⚠  INPUT FOLDER CHECK{RESET}')
    print(f'  {INFO}Found {len(files)} existing file(s) in {ACCENT}input/{mode}/{RESET}')
    print()
    for f in files:
        print(f'     {SEP}.{RESET}  {TEXT}{f.name}{RESET}')
    print()
    print(f'  {TEXT}Were these files intentionally placed here for this run?{RESET}')

    # Session 43: drop keys typed while busy; Enter keeps, only N moves.
    try:
        import ollama_models
        ollama_models.flush_keyboard()
    except Exception:
        pass
    ans = safe_input(
        f'  {ACCENT}>> Keep them? [Enter/Y = keep  /  N = move out]: {RESET}',
        default='Y',
    ).strip().upper()

    if ans != 'N':
        print(f'  {GOOD}✓  Files kept - they will be used in this session.{RESET}')
        return

    dest = _find_move_destination(mode)
    dest.mkdir(parents=True, exist_ok=True)
    moved, failed = [], []
    for f in files:
        try:
            shutil.move(str(f), str(dest / f.name))
            moved.append(f.name)
        except Exception as exc:
            failed.append(f'{f.name}  ({exc})')

    if moved:
        print(f'\n  {GOOD}✓  Moved {len(moved)} file(s) -> {ACCENT}{dest}{RESET}')
        for name in moved:
            print(f'     {SEP}.{RESET}  {TEXT}{name}{RESET}')
    if failed:
        print(f'\n  {ERR}x  Could not move:{RESET}')
        for name in failed:
            print(f'     {SEP}.{RESET}  {TEXT}{name}{RESET}')
    print()


# -----------------------------------------------------------------------------
#  Run helpers
# -----------------------------------------------------------------------------
def _run_cmd(cmd: list, label: str = '') -> None:
    flags_str = ' '.join(cmd[2:])
    display   = flags_str if len(flags_str) <= 33 else flags_str[:30] + '...'
    print()
    print(f'  {FRAME}╔══ Running ═════════════════════════════════════════════════════╗{RESET}')
    print(f'  {FRAME}║{RESET}  {ACCENT}python SOURCE_CODE/main.py {display:<33}{RESET}  {FRAME}║{RESET}')
    print(f'  {FRAME}╚══ Ctrl+C stops and returns to menu ════════════════════════════╝{RESET}')
    print()
    print(f'  {WARN}⏳ Starting up... this can take several seconds while dependencies load. Please wait...{RESET}')
    print()
    try:
        subprocess.run(cmd, cwd=str(BASE), stdin=sys.stdin, stdout=sys.stdout, stderr=sys.stderr)
    except (KeyboardInterrupt, EOFError):
        print(f'\n  {WARN}Session stopped.  Returning to menu...{RESET}\n')


def run_custom() -> None:
    print()
    section_header('CUSTOM  FLAGS')
    print()
    print(f'  {INFO}Type flags, e.g.  {ACCENT}--mode writing --report --provider qwen{RESET}')
    print(f'  {INFO}Leave blank and press Enter to cancel.{RESET}')
    print()
    custom = safe_input(f'  {ACCENT}>> python SOURCE_CODE/main.py  {RESET}', default='')
    if not custom.strip():
        print(f'  {INFO}Cancelled.{RESET}')
        return
    cmd = [PYTHON, str(BASE / "SOURCE_CODE" / 'main.py')] + custom.split()
    _run_cmd(cmd, label='custom')


def coming_soon(label: str) -> None:
    print()
    print(f'  {WARN}{label}: coming soon.{RESET}')
    safe_input(f'  {INFO}Press Enter to return to menu...{RESET}')


def open_help() -> bool:
    """Open Readme/flashcard-help.html in the browser. True if opened."""
    if not HELP_FILE.is_file():
        print()
        print(f'  {ERR}Help page not found:{RESET}  {TEXT}{HELP_FILE}{RESET}')
        safe_input(f'  {INFO}Press Enter to return to menu...{RESET}')
        return False
    import webbrowser
    try:
        opened = webbrowser.open(HELP_FILE.resolve().as_uri())
    except Exception:
        opened = False
    if not opened:
        print()
        print(f'  {WARN}Could not open a browser. Open this file yourself:{RESET}')
        print(f'  {TEXT}{HELP_FILE}{RESET}')
        safe_input(f'  {INFO}Press Enter to return to menu...{RESET}')
        return False
    return True


API_KEY_ITEMS = [
    ('1', 'Qwen',      'DASHSCOPE_API_KEY'),
    ('2', 'Groq',      'GROQ_API_KEY'),
    ('3', 'DeepSeek',  'DEEPSEEK_API_KEY'),
    ('4', 'OpenAI',    'OPENAI_API_KEY'),
    ('5', 'Anthropic', 'ANTHROPIC_API_KEY'),
]


def _save_api_key(label: str, var: str) -> None:
    """Ask for one key (hidden) and save it to .env. Never prints the value."""
    print()
    try:
        # Plain prompt: getpass writes it straight to the console, where
        # colour codes may show up as raw characters on Windows.
        secret = getpass.getpass(f'  Paste the {label} key (hidden; Enter = keep current): ')
    except (KeyboardInterrupt, EOFError):
        print(f'\n  {INFO}Cancelled - nothing changed.{RESET}')
        return
    if not secret.strip():
        print(f'  {INFO}No change - kept the current {var}.{RESET}')
        return
    try:
        env_file.set_value(ENV_FILE, var, secret, template=ENV_TEMPLATE)
    except ValueError as e:
        print(f'  {ERR}{e} Nothing was saved.{RESET}')
        return
    except OSError as e:
        print(f'  {ERR}Could not save .env ({e.strerror or type(e).__name__}). Nothing was changed.{RESET}')
        return
    shown = env_file.mask(env_file.read_values(ENV_FILE).get(var, ''))
    print(f'  {ACCENT}Saved {var} ({shown}) to .env{RESET}')
    if os.environ.get(var):
        print(f'  {WARN}Note: {var} is also set in your system environment variables.{RESET}')
        print(f'  {WARN}That copy wins, so the .env value is ignored until you remove it.{RESET}')


def api_keys_menu() -> None:
    while True:
        clear()
        section_header('SETUP - API KEYS')
        values = env_file.read_values(ENV_FILE)
        print()
        for key, label, var in API_KEY_ITEMS:
            print(f'  {ACCENT}{key}{RESET}  {TEXT}{label:<10}{RESET} '
                  f'{INFO}{var:<18}{RESET}  {TEXT}{env_file.mask(values.get(var, ""))}{RESET}')
        print(f'  {ACCENT}0{RESET}  {TEXT}Back{RESET}')
        print()
        print(f'  {INFO}Keys are saved to .env in the project folder (never committed).{RESET}')
        print()
        choice = safe_input(f'  {ACCENT}>> Enter choice [0-5]: {RESET}', default='0')
        if choice in ('0', ''):
            return
        item = next((i for i in API_KEY_ITEMS if i[0] == choice), None)
        if item is None:
            print(f'\n  {ERR}Invalid choice - please enter 0-5.{RESET}')
        else:
            _save_api_key(item[1], item[2])
        safe_input(f'  {INFO}Press Enter to continue...{RESET}')


# -----------------------------------------------------------------------------
#  Setup -> Local AI (Ollama)
# -----------------------------------------------------------------------------
# Names Ollama accepts, e.g. qwen3:4b or hf.co/user/model:Q4_K_M. Must start
# with a letter or digit so it can never look like a command option.
_MODEL_NAME_RE = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._:/-]{0,199}$')


def _ollama_exe() -> str:
    """Full path of the ollama program, or '' if it is not installed."""
    found = shutil.which('ollama')
    if found:
        return found
    if os.name == 'nt':
        local = os.environ.get('LOCALAPPDATA', '')
        if local:
            guess = Path(local) / 'Programs' / 'Ollama' / 'ollama.exe'
            if guess.is_file():
                return str(guess)
    return ''


def _local_default_model() -> str:
    """OLLAMA_MODEL from .env, else the code default (gemma4:e4b)."""
    values = env_file.read_values(ENV_FILE) if ENV_FILE.exists() else {}
    return values.get('OLLAMA_MODEL', '').strip() or OLLAMA_DEFAULT_MODEL


def _warn_if_system_ollama_model() -> None:
    value = os.environ.get('OLLAMA_MODEL', '')
    if value:
        print(f'  {WARN}Note: OLLAMA_MODEL={value} is also set in your system environment variables{RESET}')
        print(f'  {WARN}(Windows: System Properties -> Environment Variables). That copy wins,{RESET}')
        print(f'  {WARN}so the .env value is ignored until you remove it.{RESET}')


def _save_default_model(name: str) -> None:
    try:
        env_file.set_value(ENV_FILE, 'OLLAMA_MODEL', name, template=ENV_TEMPLATE)
    except ValueError as e:
        print(f'  {ERR}{e} Nothing was saved.{RESET}')
        return
    except OSError as e:
        print(f'  {ERR}Could not save .env ({e.strerror or type(e).__name__}). Nothing was changed.{RESET}')
        return
    print(f'  {ACCENT}Saved OLLAMA_MODEL={name} to .env - used whenever you pick Ollama.{RESET}')
    _warn_if_system_ollama_model()


def _change_default_model(models: list) -> None:
    """Pick from pulled chat models only (Ollama says 'completion')."""
    caps = {m['name']: model_capabilities(None, m['name']) for m in models}
    chat = [m for m in models if 'completion' in caps[m['name']]]
    print()
    if not chat:
        print(f'  {WARN}No chat models pulled yet - use 2 to pull one first.{RESET}')
        return
    current = _local_default_model()
    for i, m in enumerate(chat, 1):
        mark = f'  {ACCENT}(current default){RESET}' if m['name'] == current else ''
        print(f'  {ACCENT}{i}{RESET}  {TEXT}{describe(m, caps[m["name"]])}{RESET}{mark}')
    print()
    choice = safe_input(f'  {ACCENT}>> New default [1-{len(chat)}] or Enter to cancel: {RESET}')
    if not choice:
        print(f'  {INFO}Cancelled - default not changed.{RESET}')
        return
    if not (choice.isdigit() and 1 <= int(choice) <= len(chat)):
        print(f'  {ERR}Invalid choice - default not changed.{RESET}')
        return
    _save_default_model(chat[int(choice) - 1]['name'])


def _pull_model(exe: str) -> None:
    print()
    print(f'  {INFO}Find model names at https://ollama.com/search (e.g. qwen3:4b).{RESET}')
    print(f'  {INFO}Vision models (needed for SR and OCR): https://ollama.com/search?c=vision{RESET}')
    name = safe_input(f'  {ACCENT}>> Model to pull (Enter to cancel): {RESET}')
    if not name:
        print(f'  {INFO}Cancelled.{RESET}')
        return
    if not _MODEL_NAME_RE.match(name):
        print(f'  {ERR}Invalid model name - use letters, digits and . _ : / - only (e.g. qwen3:4b).{RESET}')
        return
    print(f'  {WARN}Models are big downloads (often 2-10 GB) and use that much disk space.{RESET}')
    answer = safe_input(f'  {ACCENT}>> Download {name}? [y/N]: {RESET}')
    if answer.lower() not in ('y', 'yes'):
        print(f'  {INFO}Cancelled - nothing downloaded.{RESET}')
        return
    print(f'  {INFO}Running: ollama pull {name}   (Ctrl+C to stop){RESET}')
    try:
        rc = subprocess.run([exe, 'pull', name]).returncode
    except KeyboardInterrupt:
        print(f'\n  {WARN}Download stopped. Pull it again later to resume.{RESET}')
        return
    except OSError as e:
        print(f'  {ERR}Download failed - could not start ollama ({e.strerror or type(e).__name__}).{RESET}')
        return
    if rc != 0:
        print(f'  {ERR}Download failed (ollama exit code {rc}). Check the name at https://ollama.com/search.{RESET}')
        return
    print(f'  {ACCENT}{name} is ready.{RESET}')
    if 'vision' in model_capabilities(None, name):
        print(f'  {ACCENT}{name} can read images - SR and OCR will list it.{RESET}')
    else:
        print(f'  {WARN}{name} cannot read images - SR and OCR will not list it.{RESET}')
    answer = safe_input(f'  {ACCENT}>> Make {name} the default model for all modes (incl. Writing)? [y/N]: {RESET}')
    if answer.lower() in ('y', 'yes'):
        _save_default_model(name)


def _update_pulled_models(exe: str, models: list) -> None:
    """Session 48: pull every pulled model again (newest build of each)."""
    print()
    if not models:
        print(f'  {WARN}No models pulled yet - use 2 to pull one first.{RESET}')
        return
    for m in models:
        print(f'  {TEXT}{m["name"]}  ({m.get("size_gb", "?")} GB){RESET}')
    print(f'  {INFO}Ollama downloads only the parts that changed since your last pull.{RESET}')
    print(f'  {WARN}A newer build can change SR results slightly - note the date in your SR log.{RESET}')
    answer = safe_input(f'  {ACCENT}>> Update all {len(models)} models? [y/N]: {RESET}')
    if answer.lower() not in ('y', 'yes'):
        print(f'  {INFO}Cancelled - nothing downloaded.{RESET}')
        return
    ok, failed = 0, []
    for m in models:
        name = m['name']
        if not _MODEL_NAME_RE.match(name):
            failed.append(name)
            continue
        print(f'  {INFO}Running: ollama pull {name}   (Ctrl+C to stop){RESET}')
        try:
            rc = subprocess.run([exe, 'pull', name]).returncode
        except KeyboardInterrupt:
            print(f'\n  {WARN}Update stopped. Run it again later to resume.{RESET}')
            break
        except OSError:
            failed.append(name)
            continue
        if rc == 0:
            ok += 1
        else:
            failed.append(name)
    if failed:
        print(f'  {ERR}Updated {ok} of {len(models)} models; {len(failed)} failed: {", ".join(failed)}{RESET}')
    else:
        print(f'  {ACCENT}Updated {ok} of {len(models)} models.{RESET}')

def local_ai_menu() -> None:
    clear()
    section_header('SETUP - LOCAL AI (OLLAMA)')
    exe = _ollama_exe()
    if not exe:
        print()
        print(f'  {WARN}Ollama is not installed.{RESET}')
        print(f'  {TEXT}Download it from https://ollama.com/download, install it,{RESET}')
        print(f'  {TEXT}then come back here to pull a model.{RESET}')
        safe_input(f'  {INFO}Press Enter to return to menu...{RESET}')
        return
    version = ollama_version()
    if not version:
        print()
        print(f'  {WARN}Ollama is installed but not running.{RESET}')
        print(f'  {TEXT}Start the Ollama app (Windows: Start menu -> Ollama), then try again.{RESET}')
        safe_input(f'  {INFO}Press Enter to return to menu...{RESET}')
        return
    while True:
        models = list_ollama_models()
        default = _local_default_model()
        want = default if ':' in default else default + ':latest'
        state = 'pulled' if any(m['name'] == want for m in models) else 'NOT pulled yet - use 2'
        print()
        print(f'  {TEXT}Ollama {version} - running{RESET}')
        print(f'  {TEXT}Default model: {default} ({state}){RESET}')
        vision = [m['name'] for m in models if 'vision' in model_capabilities(None, m['name'])]
        if vision:
            print(f'  {TEXT}Vision models (SR/OCR): {", ".join(vision)}{RESET}')
        else:
            print(f'  {WARN}Vision models (SR/OCR): none - use 2 to pull one{RESET}')
        _warn_if_system_ollama_model()
        print()
        print(f'  {ACCENT}1{RESET}  {TEXT}Change default model{RESET}')
        print(f'  {ACCENT}2{RESET}  {TEXT}Pull a new model{RESET}')
        print(f'  {ACCENT}3{RESET}  {TEXT}Update pulled models (newest build of each){RESET}')
        print(f'  {ACCENT}0{RESET}  {TEXT}Back{RESET}')
        print()
        choice = safe_input(f'  {ACCENT}>> Enter choice [0-3]: {RESET}', default='0')
        if choice in ('0', ''):
            return
        if choice == '1':
            _change_default_model(models)
        elif choice == '2':
            _pull_model(exe)
        elif choice == '3':
            _update_pulled_models(exe, models)
        else:
            print(f'\n  {ERR}Invalid choice - please enter 0-3.{RESET}')


# -----------------------------------------------------------------------------
#  Setup -> Cloud AI models  (Session 48)
# -----------------------------------------------------------------------------
def _save_env_model(var: str, name: str) -> None:
    try:
        env_file.set_value(ENV_FILE, var, name, template=ENV_TEMPLATE)
    except ValueError as e:
        print(f'  {ERR}{e} Nothing was saved.{RESET}')
        return
    except OSError as e:
        print(f'  {ERR}Could not save .env ({e.strerror or type(e).__name__}). Nothing was changed.{RESET}')
        return
    print(f'  {ACCENT}Saved {var}={name} to .env.{RESET}')


def cloud_models_menu() -> None:
    """Check each *_MODEL name with its provider; never switches on its own."""
    clear()
    section_header('SETUP - CLOUD AI MODELS')
    print()
    print(f'  {INFO}Asks each provider that has a key for its model list (costs no tokens).{RESET}')
    print(f'  {INFO}Nothing changes unless you answer y.{RESET}')
    values = env_file.read_values(ENV_FILE) if ENV_FILE.exists() else {}
    template = env_file.read_values(ENV_TEMPLATE) if ENV_TEMPLATE.exists() else {}
    rows = cloud_models.check_all(values, template)
    if not any(r['key_set'] for r in rows):
        print()
        print(f'  {WARN}No cloud API keys set - use 1 API keys first.{RESET}')
        safe_input(f'  {INFO}Press Enter to return to menu...{RESET}')
        return
    for r in rows:
        if not r['key_set']:
            continue
        print()
        print(f'  {ACCENT}{r["label"]}{RESET}')
        if r['error']:
            print(f'  {ERR}Could not list models: {r["error"]}{RESET}')
            print(f'  {INFO}Update the LLM to the latest model; for cloud providers, make sure the API has enough tokens.{RESET}')
            continue
        for m in r['models']:
            where = f' ({m["source"]})' if m['source'] else ''
            if m['listed']:
                print(f'  {TEXT}{m["var"]}={m["value"]}{where} - listed, OK{RESET}')
                continue
            print(f'  {WARN}{m["var"]}={m["value"] or "(not set)"}{where} - NOT in the provider list{RESET}')
            if m['source'] == cloud_models.SYSTEM:
                print(f'  {WARN}A system environment variable sets this and wins over .env;{RESET}')
                print(f'  {WARN}change or remove it (Windows: System Properties -> Environment Variables).{RESET}')
                continue
            if m['suggest']:
                answer = safe_input(f'  {ACCENT}>> Save {m["var"]}={m["suggest"]} (from .env.example) to .env? [y/N]: {RESET}')
                if answer.lower() in ('y', 'yes'):
                    _save_env_model(m['var'], m['suggest'])
                else:
                    print(f'  {INFO}Not changed.{RESET}')
        shown = ', '.join(r['names'][:30])
        more = f' (+{len(r["names"]) - 30} more)' if len(r['names']) > 30 else ''
        print(f'  {INFO}Provider lists: {shown}{more}{RESET}')
    print()
    safe_input(f'  {INFO}Press Enter to return to menu...{RESET}')


# -----------------------------------------------------------------------------
#  Setup -> Set default exchange rate  (Session 53)
# -----------------------------------------------------------------------------
# docs/OCR/default_exchange_rates.txt (git-ignored): OCR Finance (menu 8 -> 3)
# uses these rates as defaults; a rate typed at the Finance prompt is for that
# run only. A missing file is copied once from the old reference file.
RATES_FILE = BASE / exchange_rates.REL
RATES_SEEDS = [BASE / exchange_rates.OLD_REL,
               BASE / 'input' / 'ocr' / exchange_rates.LEGACY_NAME]


def _rates_book() -> dict:
    return exchange_rates.load(RATES_FILE, log=lambda m: print(f'  {INFO}{m}{RESET}'),
                               seeds=RATES_SEEDS)


def _save_rates(book: dict, what: str) -> str:
    """Save; returns the line to show after the screen is redrawn."""
    try:
        exchange_rates.save(RATES_FILE, book)
    except OSError as e:
        return (f'{ERR}Could not save {RATES_FILE} '
                f'({e.strerror or type(e).__name__}). Nothing was changed.{RESET}')
    return f'{ACCENT}Saved {what}.{RESET}'


def _show_rates(book: dict) -> None:
    local = book['local']
    print()
    print(f'  {TEXT}Local currency (totals are shown in it): {ACCENT}{local}{RESET}')
    print(f'  {INFO}Each rate = {local} for 1 unit. OCR Finance uses these as defaults;{RESET}')
    print(f'  {INFO}a rate typed at the Finance prompt is for that run only.{RESET}')
    print()
    for code in exchange_rates.listed_codes(book):
        rate = book['rates'].get(code)
        if rate is None:
            print(f'    {INFO}1 {code} = (no default){RESET}')
            continue
        when = book['dates'].get(code, '')
        note = f'   set {when}' if when else ''
        print(f'    {TEXT}1 {code} = {exchange_rates.fmt(rate)} {local}{RESET}{INFO}{note}{RESET}')


def _ask_one_rate(book: dict, code: str, today: str) -> int:
    """Ask '1 CODE = ? LOCAL' until understood; 1 if changed, else 0."""
    local = book['local']
    current = book['rates'].get(code)
    shown = exchange_rates.fmt(current) if current is not None else 'none'
    while True:
        answer = exchange_rates.parse_answer(safe_input(
            f'  {ACCENT}>> 1 {code} = ? {local}  [{shown}]: {RESET}', default=''))
        if answer == 'keep':
            return 0
        if answer == 'remove':
            if current is None:
                return 0
            exchange_rates.remove_rate(book, code)
            return 1
        if answer is None:
            print(f'  {ERR}Not understood - type a number above 0 (e.g. 7.8), '
                  f'Enter = keep, - = remove.{RESET}')
            continue
        exchange_rates.set_rate(book, code, answer, today)
        return 1


def exchange_rates_menu() -> None:
    try:
        book = _rates_book()
    except OSError as e:
        print(f'  {ERR}Could not open {RATES_FILE} ({e.strerror or type(e).__name__}).{RESET}')
        safe_input(f'  {INFO}Press Enter to return to menu...{RESET}')
        return
    notice = ''
    while True:
        clear()
        section_header('SETUP - DEFAULT EXCHANGE RATES')
        _show_rates(book)
        print()
        print(f'  {INFO}File: {RATES_FILE} (never committed){RESET}')
        if notice:
            print(f'  {notice}')
            notice = ''
        print()
        print(f'  {ACCENT}1{RESET}  {TEXT}Change rates (major currencies, one by one){RESET}')
        print(f'  {ACCENT}2{RESET}  {TEXT}Add or change another currency{RESET}')
        print(f'  {ACCENT}3{RESET}  {TEXT}Change local currency{RESET}')
        print(f'  {ACCENT}0{RESET}  {TEXT}Back{RESET}')
        print()
        choice = (safe_input(f'  {ACCENT}>> Enter choice [0-3]: {RESET}', default='0') or '').strip()
        if choice in ('0', ''):
            return
        today = exchange_rates.today()
        if choice == '1':
            print()
            print(f'  {INFO}Enter = keep,  - = remove. Saved when the last currency is done.{RESET}')
            changed = sum(_ask_one_rate(book, c, today)
                          for c in exchange_rates.major_for(book['local']))
            notice = (_save_rates(book, f'{changed} change(s)') if changed
                      else f'{INFO}No change.{RESET}')
        elif choice == '2':
            code = (safe_input(f'  {ACCENT}>> Currency code (3 letters, e.g. NZD; '
                               f'Enter = cancel): {RESET}', default='') or '').strip().upper()
            if not code:
                continue
            if not exchange_rates.is_code(code) or code == book['local']:
                notice = f'{ERR}{code!r} is not a 3-letter code other than {book["local"]}.{RESET}'
                continue
            notice = (_save_rates(book, code) if _ask_one_rate(book, code, today)
                      else f'{INFO}No change.{RESET}')
        elif choice == '3':
            new = (safe_input(f'  {ACCENT}>> New local currency (3 letters, e.g. HKD; '
                              f'Enter = cancel): {RESET}', default='') or '').strip().upper()
            if not new or new == book['local']:
                continue
            if not exchange_rates.is_code(new):
                notice = f'{ERR}{new!r} is not a 3-letter currency code.{RESET}'
                continue
            others = [c for c in book['rates'] if c != book['local']]
            if others:
                ans = (safe_input(f'  {WARN}>> The {len(others)} saved rate(s) are in '
                                  f'{book["local"]} and will be cleared. Change to {new}? '
                                  f'[y/N]: {RESET}', default='') or '').strip().lower()
                if ans not in ('y', 'yes'):
                    notice = f'{INFO}Not changed.{RESET}'
                    continue
            exchange_rates.set_local(book, new)
            notice = _save_rates(book, f'local currency {new}')
        else:
            notice = f'{ERR}Invalid choice - please enter 0-3.{RESET}'


def shortcuts_menu() -> None:
    """Setup -> 6: shortcuts to the app, the Help page and the data folders."""
    clear()
    section_header('SETUP - DESKTOP SHORTCUTS')
    desk = desktop_shortcuts.desktop_dir()
    print()
    print(f'  {TEXT}Five shortcuts on your Desktop ({desk}):{RESET}')
    for s in desktop_shortcuts.items(BASE):
        print(f'    {ACCENT}{s.name:<30}{RESET}  {INFO}{s.target}{RESET}')
    print()
    print(f'  {INFO}Shortcuts with these names are replaced; nothing else on the Desktop changes.{RESET}')
    print(f'  {INFO}If you move the app folder later, run this again.{RESET}')
    print()
    ans = (safe_input(f'  {ACCENT}>> Create them? [Y/n]: {RESET}', default='y') or '').strip().lower()
    if ans in ('n', 'no'):
        return
    print()
    for name, ok, note in desktop_shortcuts.create_all(BASE, desk):
        mark = f'{INFO}made{RESET}' if ok else f'{ERR}not made{RESET}'
        extra = f'  {WARN}{note}{RESET}' if note else ''
        print(f'  {TEXT}{name:<30}{RESET}  {mark}{extra}')
    print()
    safe_input(f'  {INFO}Press Enter to return to menu...{RESET}')


SETUP_ITEMS = [
    ('1', 'API keys',          'saved to .env, typed hidden'),
    ('2', 'Local AI (Ollama)', 'check install, default model, pull models'),
    ('3', 'Open Help',         'help page in your browser'),
    ('4', 'Cloud AI models',   'check model names with each provider'),
    ('5', 'Set default exchange rate', 'local currency + rates for OCR Finance'),
    ('6', 'Create desktop shortcuts', 'app, Help, input, reports, output'),
]


def setup_menu() -> None:
    while True:
        clear()
        banner()
        section_header('SETUP')
        print()
        for key, label, desc in SETUP_ITEMS:
            print(f'  {ACCENT}{key}{RESET}  {TEXT}{label:<25}{RESET}  {INFO}{desc}{RESET}')
        print(f'  {ACCENT}0{RESET}  {TEXT}Back to main menu{RESET}')
        print()
        choice = safe_input(f'  {ACCENT}>> Enter choice [0-6]: {RESET}', default='0')
        if choice in ('0', ''):
            return
        if choice == '1':
            api_keys_menu()
        elif choice == '2':
            local_ai_menu()
        elif choice == '3':
            open_help()
        elif choice == '4':
            cloud_models_menu()
        elif choice == '5':
            exchange_rates_menu()
        elif choice == '6':
            shortcuts_menu()
        else:
            print(f'\n  {ERR}Invalid choice - please enter 0-6.{RESET}')
            safe_input(f'  {INFO}Press Enter to try again...{RESET}')


# -----------------------------------------------------------------------------
#  Main loop
# -----------------------------------------------------------------------------
def main() -> None:
    while True:
        try:
            label, mode_flag, is_custom, is_help = pick_mode()
        except (KeyboardInterrupt, EOFError):
            clear()
            print(f'\n  {ACCENT}Goodbye!{RESET}\n')
            break

        try:
            if label is None and not is_custom and not is_help:
                clear()
                print(f'\n  {ACCENT}Goodbye!  👋{RESET}\n')
                break

            if is_help:
                open_help()
                continue

            if is_custom:
                run_custom()
                safe_input(f'  {INFO}Press Enter to return to menu...{RESET}')
                continue

            if mode_flag is None:          # placeholder entry (none at present)
                coming_soon(label)
                continue

            if mode_flag in NO_AI_MODES:   # 7 Data Analysis
                # Session 53: no AI model, so no provider, model or time limit.
                cmd = [PYTHON, str(BASE / "SOURCE_CODE" / 'main.py')] + mode_flag.split()
                _run_cmd(cmd, label=label or '')
                safe_input(f'  {INFO}Press Enter to return to menu...{RESET}')
                continue

            if mode_flag == 'setup':       # 10 Setup
                setup_menu()
                continue

            input_mode = _MODE_INPUT_MAP.get(mode_flag)
            if input_mode:
                check_input_folder(input_mode)

            prov_flag = pick_provider(mode_flag)
            time_flag = time_limit_flag(mode_flag)

            flags = [f for f in [mode_flag, prov_flag, time_flag] if f]
            cmd   = [PYTHON, str(BASE / "SOURCE_CODE" / 'main.py')] + ' '.join(flags).split()
            _run_cmd(cmd, label=label or '')

            safe_input(f'  {INFO}Press Enter to return to menu...{RESET}')

        except (KeyboardInterrupt, EOFError):
            print(f'\n\n  {WARN}Session stopped.  Returning to menu...{RESET}\n')
            safe_input(f'  {INFO}Press Enter to continue...{RESET}')
            continue


if __name__ == '__main__':
    main()
