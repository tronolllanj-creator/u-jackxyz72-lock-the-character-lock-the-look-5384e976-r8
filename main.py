import os
from pathlib import Path

TEXT = '''1. Base a 24y female pilot on ID Alpha7: round face, freckles, shoulder blonde hair, flight suit #FF4500 orange, 170cm height, swap identity once via ID shift. 2. Prompt [character] landing ship [action] wide angle [camera] neon neon [lighting] 80s anime [style]; negative prompt: extra limbs, blurry, low-res, mutated, extra fingers, deform, cgi. 3. Lock seed 9921, image ref always, weight 0.85, never change grey boots, transition last frame becomes next first frame without cut. 4. Voice 28y female, alto pitch, crisp accent, 3.2 wps; match mouth movements strictly; ambience engine hum minus 18dB, footsteps on metal plus 3dB on heel strike. 5. Upscale 4x Lanczos, interpolate to 60fps via RIFE v4, run deflicker pass at 0.05 strength, export 3840x2160, 60fps, ProRes 422 HQ, audio LUFS minus 14. 6. Fix face drift by resetting ref weight; fix outfit swap by locking hex code; fix flicker by lowering cfg scale 0.5; fix lip mismatch by slowing word pace.'''


def main() -> None:
    """Write verbatim generation prompt text to entry.txt in the configured output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    content = TEXT + "\n"

    if not (1 <= len(content) <= 1000 and content.strip()):
        raise ValueError("Content validation failed")

    output_path = output_dir / "entry.txt"
    output_path.write_text(content, encoding="utf-8")

    print("formula locked:", len(TEXT), "chars, one character every shot")
    print(f"{len(content)}")


if __name__ == "__main__":
    main()
