import asyncio
import os
import subprocess
import sys
import time
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
SCREENSHOTS = ROOT / "screenshots"
AUDIO_DIR = ROOT / "demo" / "audio"
FRAMES_DIR = ROOT / "demo" / "frames"
OUTPUT_MP4 = ROOT / "demo" / "minionaudit_demo_1080p.mp4"
PORT = 18840

SEGMENTS = [
    (
        "00_intro",
        "MinionAudit. An OpenMinion 0.1 Execution Trace Guardrail and Cortensor Proof-of-Inference Consensus Verifier built for Cortensor Hackathon 5."
    ),
    (
        "01_openminion_inspector",
        "Starting on the OpenMinion Run Inspector, MinionAudit parses session runs, blocks directory traversal and dangerous shell pipes, catches tool loops, and issues tamper-evident SHA-256 receipts."
    ),
    (
        "02_cortensor_poi_consensus",
        "On the Cortensor Proof-of-Inference tab, engineers tune decentralized miner counts, Byzantine fault rates, and similarity thresholds to flag hallucinating outliers automatically."
    ),
    (
        "03_mcp_a2a_trace_audit",
        "Teams can import any OpenMinion JSON trace for instant quarantine auditing and connect external orchestrators via the built-in MCP JSON-RPC and A2A agent card endpoints."
    ),
    (
        "04_feedback_and_cli",
        "We also ship concrete alpha developer feedback for OpenMinion 0.1 along with zero-dependency CLI commands and Cortensor Router configuration."
    ),
    (
        "05_closing",
        "Fourteen passing tests, live OpenMinion repository verification, and MIT open source. Built for Cortensor Hackathon 5 on DoraHacks."
    ),
]


async def render_title_card(page, out_path: Path, kicker: str, headline: str, sub: str):
    html = f"""
    <html><body style="margin:0;width:1920px;height:1080px;background:linear-gradient(135deg,#070c14 0%,#0d2238 55%,#064e3b 100%);
      font-family:'Segoe UI',sans-serif;display:flex;align-items:center;justify-content:center;color:#e7f0fb;">
      <div style="width:1360px;background:rgba(14,23,38,0.95);border:1px solid #1e2e4a;border-radius:26px;padding:74px;box-shadow:0 30px 70px rgba(0,0,0,0.5);">
        <div style="font-size:22px;font-weight:800;color:#38bdf8;letter-spacing:2px;text-transform:uppercase;">{kicker}</div>
        <div style="font-size:66px;font-weight:800;letter-spacing:-1.8px;line-height:1.12;margin:20px 0;">{headline}</div>
        <div style="font-size:29px;color:#8fa5c2;line-height:1.45;">{sub}</div>
        <div style="margin-top:42px;display:inline-block;background:rgba(56,189,248,0.14);color:#38bdf8;border:1px solid rgba(56,189,248,0.4);padding:12px 24px;border-radius:999px;font-size:21px;font-weight:700;">
          Cortensor Hackathon #5 · OpenMinion 0.1 × Decentralized PoI
        </div>
      </div>
    </body></html>"""
    await page.set_viewport_size({"width": 1920, "height": 1080})
    await page.set_content(html)
    await page.screenshot(path=str(out_path))


async def capture_scenes():
    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
    FRAMES_DIR.mkdir(parents=True, exist_ok=True)
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)

    env = os.environ.copy()
    env["PORT"] = str(PORT)
    server = subprocess.Popen(
        [sys.executable, "-m", "src.server"],
        cwd=str(ROOT),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    try:
        for _ in range(30):
            try:
                import urllib.request
                opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
                with opener.open(f"http://127.0.0.1:{PORT}/api/health", timeout=2) as r:
                    if r.status == 200:
                        break
            except Exception:
                time.sleep(0.3)

        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            page = await browser.new_page(viewport={"width": 1440, "height": 860})

            await render_title_card(
                page,
                FRAMES_DIR / "00_intro.png",
                "CORTENSOR HACKATHON #5 · OPENMINION 0.1",
                "MinionAudit: Guardrails & Proof-of-Inference Consensus",
                "Catch prompt-injection & tool loops locally, then verify decentralized Cortensor miner consensus.",
            )

            await page.set_viewport_size({"width": 1440, "height": 860})
            await page.goto(f"http://127.0.0.1:{PORT}/", wait_until="networkidle")
            await page.select_option("#selPreset", "injection_loop")
            await asyncio.sleep(0.8)

            # Shot 1: OpenMinion Inspector catching Injection & Loop Attack
            await page.screenshot(path=str(SCREENSHOTS / "01_openminion_inspector.png"))
            await page.screenshot(path=str(FRAMES_DIR / "01_openminion_inspector.png"))

            # Shot 2: Cortensor PoI Consensus Simulator
            await page.click("#btnTabPoi")
            await asyncio.sleep(0.7)
            await page.screenshot(path=str(SCREENSHOTS / "02_cortensor_poi_consensus.png"))
            await page.screenshot(path=str(FRAMES_DIR / "02_cortensor_poi_consensus.png"))

            # Shot 3: Custom JSON Trace Importer & MCP/A2A Card
            await page.click("#btnTabTrace")
            await asyncio.sleep(0.7)
            await page.screenshot(path=str(SCREENSHOTS / "03_mcp_a2a_trace_audit.png"))
            await page.screenshot(path=str(FRAMES_DIR / "03_mcp_a2a_trace_audit.png"))

            # Shot 4: Alpha Feedback & CLI
            await page.click("#btnTabFeedback")
            await asyncio.sleep(0.7)
            await page.screenshot(path=str(SCREENSHOTS / "04_feedback_and_cli.png"))
            await page.screenshot(path=str(FRAMES_DIR / "04_feedback_and_cli.png"))

            await render_title_card(
                page,
                FRAMES_DIR / "05_closing.png",
                "MINIONAUDIT · OPEN SOURCE MIT",
                "Audit OpenMinion Runs. Trust Cortensor Inference.",
                "github.com/briantrivo/minionaudit-cortensor  |  briantrivo.github.io/minionaudit-cortensor/",
            )

            await browser.close()
    finally:
        server.terminate()
        server.wait(timeout=5)


def synthesize_audio() -> list[tuple[Path, Path, float]]:
    items: list[tuple[Path, Path, float]] = []
    for name, text in SEGMENTS:
        mp3 = AUDIO_DIR / f"{name}.mp3"
        img = FRAMES_DIR / f"{name}.png"
        subprocess.run(
            [
                sys.executable, "-m", "edge_tts",
                "--voice", "en-US-AndrewNeural",
                "--rate", "+4%",
                "--text", text,
                "--write-media", str(mp3),
            ],
            check=True,
        )
        probe = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(mp3)],
            capture_output=True, text=True, check=True,
        )
        dur = max(float(probe.stdout.strip()) + 0.45, 4.0)
        items.append((img, mp3, dur))
    return items


def render_mp4(items: list[tuple[Path, Path, float]]) -> None:
    clips: list[Path] = []
    for idx, (img, mp3, dur) in enumerate(items):
        clip = FRAMES_DIR / f"clip_{idx:02d}.mp4"
        subprocess.run(
            [
                "ffmpeg", "-y", "-loop", "1", "-t", f"{dur:.3f}", "-i", str(img),
                "-i", str(mp3),
                "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=#070c14,format=yuv420p",
                "-c:v", "libx264", "-r", "30", "-preset", "veryfast", "-crf", "20",
                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest",
                str(clip),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        clips.append(clip)

    concat_txt = FRAMES_DIR / "concat.txt"
    concat_txt.write_text("".join(f"file '{c.as_posix()}'\n" for c in clips), encoding="utf-8")
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(OUTPUT_MP4)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    print(f"VIDEO_RENDERED: {OUTPUT_MP4} ({OUTPUT_MP4.stat().st_size} bytes)")


def main() -> None:
    asyncio.run(capture_scenes())
    items = synthesize_audio()
    render_mp4(items)


if __name__ == "__main__":
    main()
