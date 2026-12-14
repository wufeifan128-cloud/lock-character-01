"""Lock the Character 公式，1000 字符内，覆盖一致性/声音/质检。"""
from pathlib import Path

LINE = (
    "LOCKED-CHARACTER VIDEO FORMULA. 1) Character sheet first: front/side/"
    "3-4 views + 6 expressions; anchors = face shape, hair silhouette+color, "
    "outfit, 3-color palette, proportions (head:body). Save as REF.png. "
    "2) Every shot prompt: '[REF character: anchors verbatim] + [action] + "
    "[camera: shot size, angle, move] + [lighting] + [style tag], same "
    "outfit, same palette --seed 42 --cref REF.png --cw 80; negative: extra "
    "fingers, outfit change, new hairstyle, text, watermark.' "
    "3) Continuity: fixed seed, reuse last frame as next first frame, props/"
    "background plate locked, wardrobe never changes mid-scene. "
    "4) Voice: one voice profile (age, accent, pace), TTS all lines first, "
    "lip-sync to audio, ambience -24dB, music ducked under dialogue. "
    "5) QC: upscale 2x, interpolate to 24fps, deflicker, check hands/eyes/"
    "palette per shot, export 1080x1920 H.264. Fix drift: raise --cw, "
    "shorten shots to 3-5s, re-anchor with REF."
)


# 修订：五步编号、默认值与排障齐全，密度拉满。
def main() -> None:
    assert 1 <= len(LINE) <= 1000
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
