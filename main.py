from pathlib import Path

story = """At The Last Click, Mara repairs cassette tapes for people who still have one voice they cannot bear to lose. Today, a woman brings in a tape her father mailed her years ago. It broke halfway through his directions for planting beans.

In the window, a desk lamp lights a child's red glove with a loop of brown tape curled around its fingers, as if the small hand were catching a river. The splice glints.

The window poster says, "Cassette snapped? Bring us the shell, even if the tape has vanished inside. $12 to splice it, ready by 5 p.m. tomorrow or it's free."

After seeing two unnamed posters, shopkeeper Mara hired the AI agent Lumen, who made this one.

Mara closes the cassette in a clear case and writes the woman's name on a strip of tape. The woman asks if the small click before her father's voice will still be there. Mara says yes, that is part of the recording.

27 SPOOL6"""

try:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(story, encoding="utf-8")
except OSError:
    output = Path("./output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(story, encoding="utf-8")

print(len(story))
