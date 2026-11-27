"""The lexicon: the bhvādi section of the dhātupāṭha, upadeśas in SLP1 as in Vidyut's list."""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass
from importlib.resources import files
from typing import Literal

from panini.model import Term, TermKind
from panini.translit import slp1_to_iast

# Initial markers (it-sounds before the root proper): ḍu, ṭu, ñi.
_INITIAL_MARKERS = ("qu", "wu", "Yi")
# Nasal that agrees with a consonant's place of articulation (SLP1): ṃ before a sibilant or h.
_NASAL_FOR: dict[str, str] = {
    **dict.fromkeys("kKgGN", "N"),
    **dict.fromkeys("cCjJY", "Y"),
    **dict.fromkeys("wWqQR", "R"),
    **dict.fromkeys("pPbBm", "m"),
    **dict.fromkeys("Szsh", "M"),
}


type _Recited = list[tuple[str, bool]]  # (SLP1 sound, recited nasal)


def _strip_initial_markers(sounds: _Recited) -> _Recited:
    for marker in _INITIAL_MARKERS:  # ḍu, ṭu, ñi
        if "".join(c for c, _ in sounds[:2]) == marker and len(sounds) > 2:
            sounds = sounds[2:]
            break
    if (
        len(sounds) > 1 and sounds[0][1]
    ):  # an initial nasal vowel (o~, u~) is a marker too
        sounds = sounds[1:]
    return sounds


def _strip_markers(sounds: _Recited) -> tuple[_Recited, bool]:
    """The root without its marker sounds, and whether a final i~ made it idit."""
    sounds = _strip_initial_markers(sounds)
    nasal_vowels = [k for k, (_, nasal) in enumerate(sounds) if nasal]
    if not nasal_vowels:
        if len(sounds) > 1 and sounds[-1][0] in "NY":  # ṅ, ñ marker
            sounds = sounds[:-1]
        return sounds, False
    # A final i~ marks the root idit; i~r (dṛś, df\Si~r) is the marker ir, which adds no nasal.
    idit = nasal_vowels[-1] == len(sounds) - 1 and sounds[-1][0] == "i"
    # The last nasal vowel and whatever follows it are markers.
    return sounds[: nasal_vowels[-1]], idit


def _respell(text: str, idit: bool) -> str:
    """Quote the bare root as the grammar's spelling rules would leave it (SLP1)."""
    if text.startswith("z"):  # ṣ → s, and a following ṭ, ṭh, ṇ back to dental
        text = "s" + {"w": "t", "W": "T", "R": "n"}.get(text[1:2], text[1:2]) + text[2:]
    elif text.startswith("R"):
        text = "n" + text[1:]
    if idit and len(text) > 1 and text[-2] not in "nNYRmM":  # kradi~ -> krand
        text = text[:-1] + _NASAL_FOR.get(text[-1], "n") + text[-1]
    # A taught n before a consonant is quoted as the nasal of that consonant's place (sañj, tump,
    # śranbh -> śrambh), or as ṃ before a sibilant or h (daṃś); before a dental it stays n.
    return "".join(
        _NASAL_FOR.get(nxt, c) if c == "n" else c
        for c, nxt in zip(text, text[1:] + " ", strict=False)
    )


def citation_name(upadesha_slp1: str) -> str:
    r"""The root as it is usually quoted (IAST), e.g. ``ga\mx~`` -> gam, ``kradi~`` -> krand.

    Only a display label, so it uses plain string logic rather than the it-rules.
    """
    recited = [
        (s.char, s.nasal)
        for s in Term.from_upadesha(TermKind.ROOT, upadesha_slp1).sounds
    ]
    sounds, idit = _strip_markers(recited)
    return slp1_to_iast(_respell("".join(c for c, _ in sounds), idit))


@dataclass(frozen=True)
class Root:
    code: str  # position in the dhātupāṭha, e.g. "01.0381"
    upadesha: str  # SLP1, with ~ for nasal markers and \ ^ for accents
    meaning: str
    meaning_kind: Literal["english", "traditional"]

    @property
    def key(self) -> str:
        return self.code

    @property
    def gana(self) -> str:
        return GANAS[self.code[:2]]

    @property
    def name(self) -> str:
        return citation_name(self.upadesha)

    @property
    def upadesha_iast(self) -> str:
        return slp1_to_iast(self.upadesha.replace("\\", "").replace("^", ""))

    @property
    def pada(self) -> Literal["P", "A", "U"]:
        """Which voices the markers allow: anudātta vowel or ṅ gives middle (1.3.12); svarita
        vowel or ñ gives both (1.3.72); otherwise active (1.3.78)."""
        term = Term.from_upadesha(TermKind.ROOT, self.upadesha)
        if middle_voice_markers(term):
            return "A"
        if "svaritet" in term.tags or term.upadesha.endswith("Y"):
            return "U"
        return "P"


def middle_voice_markers(root: Term) -> tuple[str, ...]:
    """The markers by which 1.3.12 anudāttaṅita ātmanepadam gives a root middle endings: "anudātta"
    (its marker vowel is unaccented) and/or "ṅ" (it is marked ṅ)."""
    found = (
        ("anudātta", "anudattet" in root.tags),
        ("ṅ", root.has_marker("N") or root.upadesha.endswith("N")),
    )
    return tuple(name for name, present in found if present)


def middle_voice_reason(
    root: Term, subject: str = "the root", markup: bool = True
) -> str:
    """Why 1.3.12 applies, e.g. "the root's marker vowel is {unaccented|anudātta}" or "the root is
    marked ṅ". ``subject`` "it" gives "its marker vowel …" / "it is marked ṅ"."""
    unaccented = "{unaccented|anudātta}" if markup else "unaccented (anudātta)"
    possessive = "its" if subject == "it" else f"{subject}'s"
    phrases = {
        "anudātta": f"{possessive} marker vowel is {unaccented}",
        "ṅ": f"{subject} is marked ṅ",
    }
    return " and ".join(phrases[m] for m in middle_voice_markers(root))


# English glosses for well-known roots; the rest keep the list's own artha.
ENGLISH = {
    "01.0001": "to be, become",
    "01.0002": "to grow, prosper",
    "01.0003": "to rival, compete",
    "01.0004": "to stand, dive, seek",
    "01.0005": "to harass, oppress",
    "01.0006": "to ask, beg",
    "01.0007": "to ask, beg, solicit",
    "01.0008": "to hold, bear",
    "01.0009": "to jump, leap",
    "01.0010": "to be white",
    "01.0011": "to salute, praise",
    "01.0012": "to be fortunate, rejoice",
    "01.0014": "to throb, quiver",
    "01.0015": "to lament, weep",
    "01.0016": "to rejoice, be glad",
    "01.0017": "to give",
    "01.0018": "to taste, relish",
    "01.0019": "to taste, relish, please",
    "01.0020": "to taste, play, measure",
    "01.0022": "to play",
    "01.0024": "to play",
    "01.0026": "to roar, sound",
    "01.0027": "to rejoice, sound",
    "01.0028": "to taste, relish",
    "01.0029": "to break wind",
    "01.0030": "to strive, endeavour",
    "01.0031": "to shine",
    "01.0032": "to shine",
    "01.0033": "to beg, ask",
    "01.0034": "to beg, solicit, ask",
    "01.0035": "to be loose, slacken",
    "01.0036": "to be crooked, bend",
    "01.0037": "to boast, praise",
    "01.0038": "to wander, roam",
    "01.0039": "to perceive, think",
    "01.0040": "to drip, ooze",
    "01.0041": "to drip, ooze",
    "01.0042": "to drip, ooze",
    "01.0043": "to shine",
    "01.0044": "to churn, agitate",
    "01.0045": "to stink, putrefy",
    "01.0048": "to churn, stir",
    "01.0049": "to go",
    "01.0051": "to eat, chew",
    "01.0054": "to speak, say",
    "01.0055": "to scratch, gnaw",
    "01.0056": "to sound, roar",
    "01.0058": "to roar, bellow",
    "01.0069": "to blame, censure",
    "01.0070": "to rejoice, thrive",
    "01.0077": "to become pure, cleanse",
    "01.0080": "to see, look",
    "01.0085": "to suspect, doubt",
    "01.0091": "to doubt, fear",
    "01.0092": "to mark, stamp",
    "01.0093": "to be crooked, wind",
    "01.0094": "to adorn",
    "01.0103": "to approach, bring near",
    "01.0118": "to be able, capable",
    "01.0119": "to be able, capable",
    "01.0122": "to praise, boast",
    "01.0124": "to laugh",
    "01.0126": "to bark",
    "01.0128": "to laugh",
    "01.0131": "to be dry, adorn, suffice",
    "01.0132": "to become dry, suffice",
    "01.0133": "to be dry",
    "01.0134": "to pervade, fill",
    "01.0135": "to pervade, penetrate",
    "01.0136": "to go, move",
    "01.0137": "to go, move",
    "01.0138": "to go, move",
    "01.0139": "to go, move",
    "01.0140": "to go, move, creep",
    "01.0141": "to go, move, creep",
    "01.0144": "to go, move",
    "01.0145": "to go, move",
    "01.0146": "to go, move",
    "01.0147": "to go, move",
    "01.0148": "to go, move",
    "01.0149": "to go, move",
    "01.0150": "to yawn, gape",
    "01.0151": "to go, move, vacillate",
    "01.0152": "to leap, gallop",
    "01.0153": "to doubt",
    "01.0154": "to adhere, cling",
    "01.0155": "to wind, curl, go",
    "01.0167": "to laugh",
    "01.0168": "to tear, rend",
    "01.0169": "to go",
    "01.0170": "to go, move",
    "01.0180": "to laugh, deride",
    "01.0184": "to smell, sniff",
    "01.0186": "to shine",
    "01.0187": "to attend, follow, sprinkle",
    "01.0188": "to see, perceive",
    "01.0189": "to speak, say, tell",
    "01.0190": "to go, move, gape",
    "01.0191": "to go, move, gape",
    "01.0192": "to bind, fasten, shine",
    "01.0193": "to bind, fasten, shine",
    "01.0195": "to cheat, be vain, pound",
    "01.0198": "to spread out, make clear",
    "01.0200": "to go, acquire, stand firm",
    "01.0202": "to fry, roast",
    "01.0203": "to shine",
    "01.0204": "to shine",
    "01.0205": "to shine",
    "01.0207": "to move, drive",
    "01.0210": "to grieve, mourn",
    "01.0211": "to utter a shrill cry, contract",
    "01.0214": "to pluck, pull out",
    "01.0215": "to bend, go, honour",
    "01.0222": "to go, move",
    "01.0223": "to go to rest, sink",
    "01.0232": "to worship, honour",
    "01.0233": "to speak indistinctly",
    "01.0236": "to wish, desire",
    "01.0238": "to be ashamed",
    "01.0240": "to faint, swoon",
    "01.0242": "to be heedless, neglect",
    "01.0243": "to glean",
    "01.0254": "to coo, warble",
    "01.0256": "to acquire, earn",
    "01.0258": "to roar, thunder",
    "01.0259": "to threaten, scold",
    "01.0262": "to drive, lead",
    "01.0268": "to thunder, roar",
    "01.0269": "to waste away, decay",
    "01.0285": "to go, move",
    "01.0286": "to go, wander",
    "01.0288": "to surround, wrap",
    "01.0289": "to stir, strive, act",
    "01.0292": "to shake, stir, rub",
    "01.0293": "to burst open, bloom",
    "01.0296": "to grieve, mourn",
    "01.0297": "to grieve, mourn",
    "01.0312": "to be angry",
    "01.0314": "to beat, strike",
    "01.0325": "to be proud",
    "01.0328": "to be mad",
    "01.0329": "to be mad",
    "01.0330": "to break, rain, cover",
    "01.0331": "to rain, surround, cover",
    "01.0332": "to wander, roam",
    "01.0334": "to shout, cry out",
    "01.0335": "to act like a child, prattle",
    "01.0336": "to be sick, divide, go",
    "01.0337": "to surround",
    "01.0338": "to go, frighten, fear",
    "01.0340": "to slight, despise",
    "01.0342": "to clot, become matted",
    "01.0344": "to nourish, hire, receive wages",
    "01.0345": "to groan, rise",
    "01.0346": "to desire, wish",
    "01.0347": "to dance, act",
    "01.0348": "to collect, heap, sound",
    "01.0349": "to shine",
    "01.0351": "to roll, wallow",
    "01.0352": "to roll, stir",
    "01.0353": "to send out as a servant",
    "01.0355": "to swear, curse, shout",
    "01.0357": "to go, wander",
    "01.0358": "to go, approach, fear",
    "01.0359": "to rain, surround, cover",
    "01.0360": "to become small, diminish",
    "01.0372": "to rob, steal",
    "01.0374": "to rob, plunder",
    "01.0378": "to burst, expand",
    "01.0379": "to burst, split open",
    "01.0380": "to burst, split open",
    "01.0381": "to speak clearly, recite",
    "01.0382": "to be strong, be fat",
    "01.0383": "to disregard, go",
    "01.0385": "to live in distress",
    "01.0386": "to speak",
    "01.0387": "to shout, scream, call out",
    "01.0388": "to leap, use violence",
    "01.0393": "to hurt, suffer pain",
    "01.0394": "to deceive, cheat, hurt",
    "01.0395": "to be hindered, limp, resist",
    "01.0402": "to dally, sport, hint",
    "01.0403": "to join, attack, argue",
    "01.0404": "to be hard, be harsh",
    "01.0405": "to play, sport",
    "01.0406": "to split, break, push",
    "01.0407": "to disregard, split",
    "01.0408": "to go",
    "01.0409": "to go",
    "01.0410": "to disregard, go",
    "01.0411": "to despise",
    "01.0413": "to be mad, foolish",
    "01.0414": "to try, exert, attempt",
    "01.0415": "to play, sport",
    "01.0416": "to play, sport, dally",
    "01.0417": "to be proud, unhusk, be confused",
    "01.0418": "to be proud, unhusk, be confused",
    "01.0419": "to distil, drip, run",
    "01.0420": "to drip, ooze",
    "01.0421": "to drip, tremble",
    "01.0424": "to be poor, tremble, go",
    "01.0425": "to tremble, shake",
    "01.0426": "to shake, tremble",
    "01.0427": "to shake, tremble",
    "01.0428": "to be poor, tremble, go",
    "01.0429": "to go, move",
    "01.0430": "to go, move, sound",
    "01.0431": "to go, move, worship",
    "01.0434": "to be ashamed",
    "01.0435": "to tremble, shake",
    "01.0439": "to hang down, sound",
    "01.0440": "to colour, praise",
    "01.0441": "to be impotent, be timid",
    "01.0442": "to be intoxicated",
    "01.0443": "to be intoxicated",
    "01.0444": "to boast, speak",
    "01.0446": "to coax, flatter, boast",
    "01.0447": "to sound, low",
    "01.0450": "to go",
    "01.0451": "to stop, stiffen, prop",
    "01.0453": "to yawn, gape",
    "01.0454": "to yawn, gape",
    "01.0457": "to be bold, confident",
    "01.0461": "to protect, guard",
    "01.0462": "to fumigate, heat",
    "01.0463": "to mutter, whisper, pray",
    "01.0464": "to chatter, prattle",
    "01.0468": "to talk, prattle",
    "01.0495": "to kiss",
    "01.0506": "to roll, whirl",
    "01.0507": "to barter, bargain, praise",
    "01.0508": "to praise, bargain",
    "01.0509": "to be angry",
    "01.0510": "to endure, forgive",
    "01.0511": "to desire, love",
    "01.0513": "to sound, ring",
    "01.0515": "to speak, say",
    "01.0518": "to sound, jingle",
    "01.0537": "to run, roam",
    "01.0545": "to step, stride",
    "01.0553": "to pity, protect",
    "01.0557": "to stink, putrefy",
    "01.0560": "to swell, grow",
    "01.0561": "to swell, grow fat",
    "01.0570": "to count, sound",
    "01.0574": "to serve, attend",
    "01.0586": "to envy, be jealous",
    "01.0587": "to envy, be jealous",
    "01.0588": "to envy, be jealous",
    "01.0595": "to close the eyes, wink",
    "01.0600": "to be dark blue",
    "01.0601": "to practise, meditate",
    "01.0602": "to pin, fasten",
    "01.0607": "to take root, stand firm",
    "01.0608": "to bear fruit, succeed",
    "01.0610": "to bloom, blossom",
    "01.0617": "to play, move",
    "01.0618": "to leap, shake",
    "01.0625": "to stumble, trip, err",
    "01.0627": "to drip, trickle",
    "01.0629": "to split, burst",
    "01.0635": "to creep, steal along",
    "01.0638": "to go, move",
    "01.0639": "to go, move",
    "01.0640": "to move, wander, graze",
    "01.0641": "to spit",
    "01.0642": "to conquer, win",
    "01.0643": "to live",
    "01.0644": "to be fat, corpulent",
    "01.0645": "to go, grow fat",
    "01.0646": "to be fat, corpulent",
    "01.0650": "to hurt, kill",
    "01.0651": "to hurt, kill",
    "01.0652": "to hurt, kill",
    "01.0653": "to hurt, kill",
    "01.0654": "to hurt, kill",
    "01.0655": "to endeavour, raise",
    "01.0656": "to bind, tie",
    "01.0657": "to fill",
    "01.0658": "to fill",
    "01.0659": "to go, fill",
    "01.0660": "to chew, eat",
    "01.0661": "to kill, hurt",
    "01.0662": "to become wet, moist",
    "01.0664": "to be proud, boast",
    "01.0666": "to be proud, haughty",
    "01.0667": "to kill, hurt",
    "01.0668": "to kill, hurt",
    "01.0683": "to fasten, bind",
    "01.0684": "to protect, favour, help",
    "01.0685": "to run, wash",
    "01.0686": "to be kindled, live, be weary",
    "01.0687": "to be kindled, live, be weary",
    "01.0688": "to accept, select, cover",
    "01.0689": "to learn, study",
    "01.0690": "to beg, ask for alms",
    "01.0691": "to speak articulately, impede, distress",
    "01.0692": "to be able, grow",
    "01.0693": "to be consecrated, initiate",
    "01.0694": "to see, look at",
    "01.0695": "to escape, glean, see, hurt",
    "01.0696": "to speak, say",
    "01.0698": "to seek, search, investigate",
    "01.0699": "to seek, search, investigate",
    "01.0700": "to strive diligently",
    "01.0701": "to go, hasten, endeavour, desire",
    "01.0702": "to try, strive, attempt",
    "01.0703": "to move, go",
    "01.0705": "to go, approach, desire",
    "01.0706": "to go, move",
    "01.0707": "to roar, howl, neigh",
    "01.0708": "to neigh",
    "01.0709": "to neigh",
    "01.0710": "to cough",
    "01.0711": "to shine, appear",
    "01.0713": "to cry, yell, howl",
    "01.0715": "to fear, tremble",
    "01.0717": "to swallow, devour",
    "01.0718": "to eat, devour",
    "01.0719": "to strive, endeavour",
    "01.0720": "to carry, transport",
    "01.0721": "to honour, worship",
    "01.0723": "to blame, censure",
    "01.0724": "to blame, censure",
    "01.0725": "to be pre-eminent, speak, cover",
    "01.0728": "to be pre-eminent, cover, speak",
    "01.0729": "to go, move",
    "01.0731": "to reach, strive, pant",
    "01.0733": "to wake",
    "01.0734": "to shine",
    "01.0735": "to infer, reason",
    "01.0736": "to plunge, dive",
    "01.0737": "to seize, take",
    "01.0738": "to gamble, win, take",
    "01.0740": "to sound, proclaim aloud",
    "01.0741": "to proclaim, sound",
    "01.0742": "to reach, pervade, penetrate",
    "01.0743": "to hew, carve",
    "01.0744": "to pare, hew, peel",
    "01.0745": "to sprinkle",
    "01.0746": "to protect, guard",
    "01.0747": "to kiss",
    "01.0750": "to go, move",
    "01.0753": "to grow, be angry, accumulate",
    "01.0754": "to rub, smear, heap",
    "01.0755": "to rub, smear, heap",
    "01.0756": "to chop, pare, chisel",
    "01.0757": "to take, accept, side with",
    "01.0758": "to respect, regard",
    "01.0760": "to desire, long for",
    "01.0766": "to bathe, squeeze, distil",
    "01.0767": "to suck",
    "01.0768": "to be satisfied, pleased",
    "01.0769": "to nourish, grow",
    "01.0770": "to steal",
    "01.0771": "to adorn, decorate",
    "01.0772": "to adorn, smear",
    "01.0773": "to produce, bring forth",
    "01.0775": "to injure, hurt, kill",
    "01.0776": "to injure, hurt, kill",
    "01.0777": "to adorn, decorate",
    "01.0779": "to be diseased, be ill",
    "01.0780": "to glean, escape, see",
    "01.0781": "to rub, scratch, test",
    "01.0782": "to hurt, injure, kill",
    "01.0783": "to hurt, injure, kill",
    "01.0784": "to hurt, injure, kill",
    "01.0785": "to take, wear, hurt",
    "01.0786": "to hurt, injure, kill",
    "01.0787": "to hurt, injure, kill",
    "01.0788": "to hurt, injure, kill",
    "01.0789": "to hurt, injure",
    "01.0790": "to hurt, injure",
    "01.0791": "to bark, revile",
    "01.0792": "to burn",
    "01.0793": "to sprinkle, pour out",
    "01.0794": "to sprinkle, pour out",
    "01.0795": "to wet, moisten, sprinkle",
    "01.0797": "to nourish, thrive",
    "01.0798": "to burn",
    "01.0799": "to burn",
    "01.0800": "to burn",
    "01.0801": "to burn, scorch",
    "01.0802": "to sprinkle, hurt, vex",
    "01.0803": "to rain, shower",
    "01.0804": "to endure, sprinkle",
    "01.0805": "to rub, grind",
    "01.0806": "to be delighted, rejoice",
    "01.0807": "to sound",
    "01.0808": "to sound, become small, wane",
    "01.0809": "to sound",
    "01.0810": "to roar, sound",
    "01.0811": "to shine, sport",
    "01.0812": "to eat, devour",
    "01.0813": "to speak, blame, threaten",
    "01.0816": "to go, move",
    "01.0817": "to go, move",
    "01.0818": "to go, move",
    "01.0819": "to go, move",
    "01.0822": "to laugh",
    "01.0824": "to make a sound, be angry",
    "01.0825": "to buzz, hum, be angry",
    "01.0826": "to go, approach, alter",
    "01.0827": "to leap, hop",
    "01.0828": "to cut, slaughter",
    "01.0829": "to praise",
    "01.0830": "to be wicked, cheat, grind",
    "01.0831": "to honour, worship",
    "01.0832": "to leave, abandon",
    "01.0833": "to quit, leave, abandon",
    "01.0834": "to be firm, grow, prosper",
    "01.0835": "to be firm, grow, prosper",
    "01.0836": "to grow, expand, roar",
    "01.0837": "to grow, expand, roar",
    "01.0838": "to hurt, oppress",
    "01.0840": "to hurt, oppress",
    "01.0841": "to deserve, be worthy",
    "01.0842": "to shine",
    "01.0844": "to be unctuous, love",
    "01.0845": "to sweat, perspire",
    "01.0847": "to shine, please",
    "01.0848": "to turn back, rebound",
    "01.0853": "to shine, look beautiful",
    "01.0854": "to shake, be agitated",
    "01.0857": "to fall down, slip",
    "01.0858": "to fall, perish, scatter",
    "01.0859": "to fall, slip, drop",
    "01.0860": "to fall, slip, drop",
    "01.0861": "to trust, confide",
    "01.0862": "to turn, exist, behave",
    "01.0863": "to grow, increase",
    "01.0865": "to flow, trickle",
    "01.0866": "to be fit, succeed",
    "01.0867": "to strive, happen",
    "01.0868": "to tremble, be distressed",
    "01.0869": "to spread, become famous",
    "01.0871": "to crush, rub",
    "01.0875": "to pity, lament",
    "01.0876": "to pity, lament",
    "01.0884": "to hurry, hasten",
    "01.0885": "to be feverish, ache",
    "01.0890": "to dance, act",
    "01.0895": "to cling, adhere",
    "01.0909": "to cover, conceal",
    "01.0916": "to blaze, burn",
    "01.0919": "to remember",
    "01.0920": "to fear",
    "01.0921": "to lead",
    "01.0922": "to cook, boil",
    "01.0924": "to move, tremble",
    "01.0928": "to sound, resound",
    "01.0953": "to delight, play",
    "01.0954": "to ask, beg",
    "01.0955": "to go, move",
    "01.0956": "to shine, rule",
    "01.0961": "to sound",
    "01.0962": "to sound, resound",
    "01.0965": "to blaze, burn",
    "01.0966": "to move, tremble",
    "01.0970": "to stand firm",
    "01.0971": "to plough",
    "01.0979": "to fall, fly",
    "01.0981": "to boil, decoct",
    "01.0982": "to go",
    "01.0983": "to churn, stir",
    "01.0984": "to vomit, emit",
    "01.0985": "to wander, roam",
    "01.0986": "to flow, ooze",
    "01.0988": "to endure, bear",
    "01.0989": "to delight, sport",
    "01.0990": "to sit, sink",
    "01.0991": "to fall, perish",
    "01.0992": "to cry out, weep",
    "01.0993": "to bend, curve, shrink",
    "01.0994": "to know, understand",
    "01.0995": "to grow, climb",
    "01.0996": "to move, go, approach",
    "01.0997": "to hiccup",
    "01.1001": "to ask, beg",
    "01.1002": "to speak, ask",
    "01.1004": "to ask, beg",
    "01.1005": "to be equal to, withstand",
    "01.1006": "to be unctuous, melt, love",
    "01.1008": "to associate, unite, hurt, know",
    "01.1009": "to meet, revile, know, hurt",
    "01.1014": "to break wind downwards",
    "01.1015": "to be moist, hurt, disregard",
    "01.1016": "to wake, know",
    "01.1018": "to go, know, reflect, play music",
    "01.1019": "to go, know, reflect, play music",
    "01.1020": "to dig",
    "01.1021": "to wear, cover, receive",
    "01.1023": "to observe, worship",
    "01.1024": "to spend, expend",
    "01.1025": "to give, offer",
    "01.1026": "to fear, dread",
    "01.1027": "to go, totter, fear",
    "01.1028": "to go, totter, fear",
    "01.1030": "to shine, go, receive",
    "01.1031": "to restrain, check",
    "01.1032": "to obstruct, touch, spy out",
    "01.1033": "to desire, long for",
    "01.1034": "to eat",
    "01.1035": "to hurt, injure, kill",
    "01.1036": "to take, wear, hurt",
    "01.1037": "to eat, devour",
    "01.1039": "to eat, devour",
    "01.1040": "to eat, devour",
    "01.1041": "to give, serve",
    "01.1042": "to measure",
    "01.1043": "to hide, conceal",
    "01.1044": "to resort to, lean on",
    "01.1045": "to bear, carry",
    "01.1046": "to take, carry away",
    "01.1047": "to hold, bear",
    "01.1048": "to envy",
    "01.1049": "to lead",
    "01.1050": "to suck, drink",
    "01.1051": "to droop, feel weary",
    "01.1052": "to fade, wither",
    "01.1053": "to despise, disfigure",
    "01.1054": "to sleep",
    "01.1055": "to be satisfied",
    "01.1056": "to meditate, think of",
    "01.1057": "to bark, bay",
    "01.1058": "to collect in a mass, spread",
    "01.1061": "to waste away, decay",
    "01.1062": "to wane, decline, perish",
    "01.1064": "to sound, croak",
    "01.1065": "to sing",
    "01.1066": "to cook, boil",
    "01.1067": "to cook, boil",
    "01.1068": "to cook, boil",
    "01.1069": "to dry, wither",
    "01.1073": "to purify, cleanse",
    "01.1074": "to drink",
    "01.1075": "to smell",
    "01.1076": "to blow",
    "01.1077": "to stand, stay",
    "01.1078": "to repeat, study",
    "01.1079": "to give",
    "01.1080": "to bend, be crooked",
    "01.1081": "to sound, sing",
    "01.1082": "to remember",
    "01.1083": "to cover, choose",
    "01.1085": "to move, flow, run",
    "01.1086": "to go, reach",
    "01.1087": "to sprinkle, wet",
    "01.1088": "to sprinkle, wet",
    "01.1090": "to flow",
    "01.1092": "to hear, listen",
    "01.1093": "to be firm, stand",
    "01.1095": "to run",
    "01.1096": "to conquer, win",
    "01.1099": "to smile",
    "01.1101": "to go",
    "01.1108": "to fall, slip, deviate",
    "01.1112": "to float, swim, jump",
    "01.1116": "to exchange, barter",
    "01.1117": "to protect, pity",
    "01.1118": "to freeze, congeal",
    "01.1119": "to swell, grow",
    "01.1120": "to protect, rescue",
    "01.1121": "to purify, cleanse",
    "01.1123": "to fly",
    "01.1124": "to cross, swim",
    "01.1125": "to guard, despise",
    "01.1126": "to sharpen, endure",
    "01.1127": "to honour, investigate",
    "01.1128": "to loathe, bind",
    "01.1129": "to grasp, begin",
    "01.1130": "to obtain, get",
    "01.1131": "to embrace",
    "01.1132": "to void excrement",
    "01.1134": "to leap, jump",
    "01.1135": "to have sexual intercourse",
    "01.1136": "to bow, bend",
    "01.1137": "to go",
    "01.1138": "to creep, glide",
    "01.1139": "to restrain, check",
    "01.1140": "to heat, burn, do penance",
    "01.1141": "to abandon, give up",
    "01.1142": "to cling, adhere",
    "01.1143": "to see, look",
    "01.1144": "to bite",
    "01.1145": "to drag, plough",
    "01.1146": "to burn",
    "01.1147": "to urinate, wet",
    "01.1148": "to desire, live, heal, doubt",
    "01.1149": "to cut, divide, straighten",
    "01.1150": "to sharpen, whet",
    "01.1151": "to cook",
    "01.1152": "to follow, attend",
    "01.1153": "to share, worship, resort to",
    "01.1154": "to colour, be impassioned",
    "01.1155": "to curse, swear",
    "01.1156": "to shine, glitter",
    "01.1157": "to sacrifice, worship",
    "01.1158": "to sow, weave, shave",
    "01.1159": "to carry, bear",
    "01.1160": "to dwell, live",
    "01.1161": "to weave",
    "01.1162": "to cover, wrap",
    "01.1163": "to call, challenge",
    "01.1164": "to speak, say",
    "01.1165": "to swell, grow",
    "06.0001": "to strike, push",
    "06.0002": "to push, impel",
    "06.0003": "to point, show",
    "06.0004": "to fry, roast",
    "06.0005": "to throw, cast",
    "06.0006": "to plough, furrow",
    "06.0007": "to go, move",
    "06.0008": "to enjoy, be pleased with",
    "06.0009": "to tremble, fear",
    "06.0010": "to be ashamed",
    "06.0011": "to be ashamed",
    "06.0012": "to cut, cleave",
    "06.0013": "to cheat, deceive",
    "06.0014": "to glean",
    "06.0016": "to go, meet with, incur",
    "06.0018": "to blame, threaten",
    "06.0019": "to abuse, threaten, discuss",
    "06.0021": "to cover",
    "06.0022": "to praise, shine",
    "06.0023": "to press down, subdue, straighten",
    "06.0024": "to abandon, leave",
    "06.0025": "to be confused, desire",
    "06.0026": "to snarl, boast",
    "06.0027": "to hurt, lick",
    "06.0028": "to be satisfied",
    "06.0032": "to injure, hurt",
    "06.0038": "to afflict, pain",
    "06.0040": "to kill, injure",
    "06.0041": "to kill, injure",
    "06.0042": "to string, weave",
    "06.0043": "to string, weave",
    "06.0044": "to fill, bind, compress",
    "06.0045": "to fill, bind, compress",
    "06.0046": "to shine, look beautiful",
    "06.0047": "to shine, look beautiful",
    "06.0048": "to string, tie",
    "06.0049": "to hurt, bind together",
    "06.0050": "to pierce, worship, govern",
    "06.0051": "to bind, go",
    "06.0052": "to go, move",
    "06.0053": "to be gracious, gladden",
    "06.0054": "to delight, please",
    "06.0055": "to please, gratify",
    "06.0056": "to give pleasure, gratify",
    "06.0057": "to kill, slay, destroy",
    "06.0058": "to bend, be crooked",
    "06.0059": "to be virtuous, act virtuously",
    "06.0060": "to promise",
    "06.0061": "to sound, support",
    "06.0062": "to go, move",
    "06.0063": "to bend, go, hurt",
    "06.0064": "to roll, whirl",
    "06.0065": "to whirl, roll",
    "06.0067": "to sound",
    "06.0068": "to cut, split",
    "06.0069": "to wind, wrap around",
    "06.0070": "to cut, scratch, furrow",
    "06.0071": "to snort, roar, be terrible",
    "06.0072": "to go before, precede",
    "06.0078": "to wish, desire",
    "06.0086": "to split, cleave",
    "06.0091": "to meet, join",
    "06.0092": "to write, scratch",
    "06.0093": "to be crooked, bend",
    "06.0095": "to contract, shrink",
    "06.0097": "to protect, guard",
    "06.0100": "to burst open, bloom",
    "06.0102": "to break, snap",
    "06.0104": "to cut off, divide",
    "06.0105": "to cut, clip off",
    "06.0106": "to bind",
    "06.0111": "to eat, consume",
    "06.0113": "to play as a child, trifle",
    "06.0114": "to leave, abandon, emit",
    "06.0115": "to strike back, resist, protect",
    "06.0116": "to split, break, push",
    "06.0117": "to cover, conceal",
    "06.0118": "to cover",
    "06.0120": "to cover, hide",
    "06.0121": "to throb, quiver, flash",
    "06.0122": "to tremble, throb",
    "06.0125": "to cover",
    "06.0126": "to conceal, hide",
    "06.0127": "to cover, heap",
    "06.0128": "to sink, dive",
    "06.0130": "to collect, sink",
    "06.0131": "to lift up, strive",
    "06.0132": "to praise",
    "06.0133": "to shake",
    "06.0134": "to void excrement",
    "06.0135": "to stand firm, move",
    "06.0136": "to sound, cry",
    "06.0137": "to sound, hum",
    "06.0139": "to die",
    "06.0142": "to hold, support",
    "06.0143": "to dwell, go",
    "06.0144": "to impel, urge",
    "06.0145": "to scatter",
    "06.0146": "to swallow",
    "06.0147": "to respect, heed",
    "06.0148": "to hold, remain",
    "06.0149": "to ask",
    "06.0150": "to emit, create",
    "06.0151": "to sink, bathe",
    "06.0152": "to break, injure",
    "06.0153": "to bend",
    "06.0154": "to touch",
    "06.0155": "to hurt, injure",
    "06.0156": "to hurt, injure",
    "06.0157": "to go, move",
    "06.0158": "to touch",
    "06.0160": "to enter",
    "06.0161": "to touch, stroke, ponder",
    "06.0162": "to push, impel",
    "06.0163": "to sit, sink",
    "06.0164": "to fall, perish",
    "06.0165": "to meet, unite",
    "06.0166": "to release",
    "06.0167": "to break, cut off",
    "06.0168": "to find, obtain",
    "06.0169": "to smear, anoint",
    "06.0170": "to pour, sprinkle",
    "06.0171": "to cut",
    "06.0172": "to strike, afflict",
    "06.0173": "to shape, form, carve",
}

# The slice-1 seven, then the 7.3.78 roots, then six tudādi roots (slice 1.6).
FEATURED: tuple[str, ...] = (
    "01.0001",
    "01.0381",
    "01.1137",
    "01.0919",
    "01.0002",
    "01.1049",
    "01.1151",
    "01.1074",
    "01.1075",
    "01.1076",
    "01.1077",
    "01.1078",
    "01.1079",
    "01.0990",
    "01.0991",
    "01.1086",
    "01.1143",
    "06.0001",
    "06.0003",
    "06.0166",
    "06.0149",
    "06.0145",
    "06.0139",
)

# The upadeśas as the dhātupāṭha teaches them, for roots stored in another spelling
# (scripts/vendor_dhatupatha.py): yuch and uch are stored with cch. Lookup accepts either.
TAUGHT_AS: dict[str, tuple[str, ...]] = {
    "01.0242": ("yuch", "yuchã"),
    "01.0244": ("uch", "uchī̃"),
}


# The sections of the root list in scope: list-code prefix -> gaṇa, and the vendored file of each
# (scripts/vendor_dhatupatha.py).
GANAS: dict[str, str] = {"01": "bhvādi", "06": "tudādi"}
SECTION_FILES: dict[str, str] = {
    "01": "dhatupatha_bhvadi.tsv",
    "06": "dhatupatha_tudadi.tsv",
}


def _load() -> dict[str, Root]:
    lines = [
        line
        for name in SECTION_FILES.values()
        for line in files("panini.data")
        .joinpath(name)
        .read_text(encoding="utf-8")
        .splitlines()[1:]
    ]
    roots: dict[str, Root] = {}
    for line in lines:
        code, upadesha, artha = line.split("\t")
        if code in ENGLISH:
            root = Root(code, upadesha, ENGLISH[code], "english")
        else:
            root = Root(code, upadesha, slp1_to_iast(artha), "traditional")
        roots[code] = root
    return roots


ROOTS: dict[str, Root] = _load()


class UnknownRoot(LookupError):
    def __init__(self, text: str, available: tuple[str, ...]) -> None:
        self.text, self.available = text, available
        shown = ", ".join(available[:12]) + (", …" if len(available) > 12 else "")
        super().__init__(
            f"unknown root: {text!r}; try a root such as {shown}, or a code like 01.0001"
        )


class AmbiguousRoot(UnknownRoot):
    def __init__(self, text: str, codes: tuple[str, ...]) -> None:
        self.text, self.codes, self.available = text, codes, codes
        listing = "; ".join(f'{c} {ROOTS[c].name} "{ROOTS[c].meaning}"' for c in codes)
        LookupError.__init__(
            self, f"{text!r} names several roots; use a code: {listing}"
        )


def _fold(s: str) -> str:
    """Lookup key: no nasal sign (tilde or ~), no trailing hyphen, any case; other diacritics kept."""
    bare = unicodedata.normalize("NFD", s).replace("\u0303", "").replace("~", "")
    return unicodedata.normalize("NFC", bare).strip().removesuffix("-").casefold()


def _fold_ascii(s: str) -> str:
    """Looser key, like the explorer's search: every combining mark dropped (ṃ → m, ā → a, ṭ → t)."""
    return "".join(
        c
        for c in unicodedata.normalize("NFD", _fold(s))
        if not unicodedata.combining(c)
    )


def lookup_root(text: str) -> Root:
    """Find a root by code, name or IAST upadeśa, ignoring Unicode form, spaces and a trailing hyphen.

    A spelling with its diacritics is matched first; failing that, one without them (sanj, stha).
    A name shared by several roots of one class resolves to the featured one if exactly one is
    featured; a name shared across classes always needs a code."""
    if text.strip() in ROOTS:
        return ROOTS[text.strip()]
    found: list[Root] = []
    for fold in (_fold, _fold_ascii):
        norm = fold(text)
        found = [
            r
            for r in ROOTS.values()
            if norm
            in (
                fold(r.name),
                fold(r.upadesha_iast),
                *map(fold, TAUGHT_AS.get(r.code, ())),
            )
        ]
        if found:
            break
    if not found:
        raise UnknownRoot(text, tuple(r.name for r in (ROOTS[c] for c in FEATURED)))
    if len(found) > 1:
        # The featured root breaks a tie only within one class: a name shared across classes
        # (śad, sad in bhvādi and tudādi) needs a code, since the traces differ (śap vs śa).
        featured = [r for r in found if r.code in FEATURED]
        if len(featured) != 1 or len({r.gana for r in found}) > 1:
            raise AmbiguousRoot(text, tuple(r.code for r in found))
        return featured[0]
    return found[0]
