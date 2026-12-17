import os, json, pathlib

DATA_DIR = pathlib.Path("data")
DATA_DIR.mkdir(exist_ok=True)

DB_PATH = str(DATA_DIR / "bot.db")
SESSION_FILE = str(DATA_DIR / "session.json")
SETTINGS_FILE = str(DATA_DIR / "settings.json")

IST = "Asia/Kolkata"
WELCOME_COOLDOWN = 24 * 60 * 60

ADMINS = [
    "eren_hi_hu_mein",
    "your_cameraman_without_ca",
    "being_.mikki",
    "froxify.ahh",
    "whoxkilled.me",
]

FIXED_MESSAGES = {
    "11:11": ["11:11🕐"],
    "23:11": ["11:11🕐"],
    "23:59": ["GOOD NIGHT @everyone SUSU KARKE SO JANA BYE🌙"],
    "07:00": ["GOOD MORNING NGAS UTH JAO @everyone☀️"],
    "08:00": ["KOI HAI 👀", "ANYONE ALIVE 👀", "KAHA HO SAB 👀"],
    "10:00": ["KOI HAI 👀", "ANYONE ALIVE 👀", "KAHA HO SAB 👀"],
    "12:00": ["KOI HAI 👀", "ANYONE ALIVE 👀", "KAHA HO SAB 👀"],
    "14:00": ["KOI HAI 👀", "ANYONE ALIVE 👀", "KAHA HO SAB 👀"],
    "16:00": ["KOI HAI 👀", "ANYONE ALIVE 👀", "KAHA HO SAB 👀"],
    "18:00": ["KOI HAI 👀", "ANYONE ALIVE 👀", "KAHA HO SAB 👀"],
    "20:00": ["KOI HAI 👀", "ANYONE ALIVE 👀", "KAHA HO SAB 👀"],
    "22:00": ["KOI HAI 👀", "ANYONE ALIVE 👀", "KAHA HO SAB 👀"],
}

WELCOME_MSGS = [
    "WELCOME BACK YRRR @{u} KESE HO AAP ?😎",
    "WELCOME BACK @{u} YRR KAHA THE TUM 🥺",
    "WELCOME BACK @{u} CUTIE PIE 😘",
]

HELLO_MSGS = ["INTRO 🧊", "KESA HAI 🫂", "KKRH 👀"]

IGNORE_MSGS = [
    "AWW BACCHA ISSOKIEE MEIN HU NA 🫂",
    "ARY KOI BAAT NI NEXT TIME SAB REPLY DENGE 🥲",
    "ISSOKIE BBG KOI BAAT NHI 🫶",
]

GC_RULES = (
    "I'M NEW HERE STARBOY SOCIETY GC RULE\n\n"
    "1. DON'T SEND GC LINK\n"
    "2. RESPECT BOY'S & GIRLS\n"
    "3. FOLLOW THE QUALITY\n"
    "4. DON'T SEND NSFW / 18+ CONTENT\n"
    "5. ROASTING ALLOWED BUT IN LIMIT OK\n"
    "6. DON'T USE ABUSING WORDS TOO\n"
    "7. DON'T BULLY ANYONE FOR THEIR GENDER, COUNTRY, RELIGION, RACES\n"
    "8. FOLLOW ADMIN RULES OTHERWISE YOU'LL REMOVED FROM GC\n\n"
    "ADMINS-\n"
    "@eren_hi_hu_mein\n"
    "@your_cameraman_without_ca\n"
    "@being_.mikki\n"
    "@froxify.ahh\n"
    "@whoxkilled.me"
)

LINK_MSGS = [
    "OYE RNDUYCE CHTIYE 🤡",
    "TERE BAAP KI BIWI CXD DUNGA 🤬",
    "UNSEND KR 10 B44P KI AUL4D 😤",
]

def load_settings():
    p = pathlib.Path(SETTINGS_FILE)
    if p.exists():
        try:
            return json.loads(p.read_text())
        except Exception:
            return {}
    return {}

def save_settings(d):
    pathlib.Path(SETTINGS_FILE).write_text(json.dumps(d, indent=2))