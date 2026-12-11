import json
import time

import pytest
from fastapi.testclient import TestClient

from app.main import create_app

H = {"X-Crew": "1"}


class FakeLLM:
    """Scripted replies per role, so tests need no API key."""
    def __init__(self, **replies):
        self.replies = {k: list(v) for k, v in replies.items()}

    async def chat(self, role, messages):
        return self.replies[role].pop(0)


PLAN = json.dumps({"steps": [{"agent": "coder", "task": "print 6*7"}]})
CALL = json.dumps({"tool": "run_python", "args": {"code": "print(6*7)"}})
OK = json.dumps({"approved": True, "feedback": "good", "answer": "It is 42"})
NO = json.dumps({"approved": False, "feedback": "wrong", "answer": ""})


def wait(client, run_id, *statuses):
    for _ in range(100):
        run = client.get(f"/runs/{run_id}").json()
        if run["status"] in statuses:
            return run<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>The Next Layer of Intelligence</title>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@200..800&display=swap">
<style>
:root{
  --ink:#fafafa; --muted:#a7a6a6; --nav:#b6b5b5; --strip:#8b8a8a; --pill:#fff; --pill-ink:#050505;
  --u:calc(100vh / 1058);
  --uw:calc(100vw / 1487);
  --h:clamp(var(--u), calc(var(--u) * .65 + var(--uw) * .35), calc(var(--u) * 1.16));
}
@supports (height:100dvh){:root{--u:calc(100dvh / 1058)}}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;overflow:hidden;background:#050505}
body{font-family:'Manrope',system-ui,-apple-system,'Segoe UI',sans-serif;color:var(--ink);
  text-rendering:geometricPrecision;-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale}
a{color:inherit;text-decoration:none}
ul{list-style:none}
:focus-visible{outline:2px solid #fff;outline-offset:3px}
.stage{position:relative;width:100%;height:100vh;height:100dvh;overflow:hidden;background:#050505}

/* video plate + fades */
.plate{position:absolute;inset:0;overflow:hidden}
.plate-video{position:absolute;left:50%;top:calc(1 * var(--u));width:calc(1492 * var(--u));height:calc(1054 * var(--u));
  transform:translateX(calc(-50% - .5 * var(--u)));object-fit:cover;pointer-events:none}
.plate::after{content:"";position:absolute;inset:0;pointer-events:none;background:
  linear-gradient(to bottom,rgba(5,5,5,0) 78.8%,rgba(5,5,5,.23) 79.6%,rgba(5,5,5,.45) 81.4%,rgba(5,5,5,.75) 83.3%,
    rgba(5,5,5,.84) 85.2%,rgba(5,5,5,.888) 88%,rgba(5,5,5,.905) 91%,rgba(5,5,5,.96) 95%,#050505 100%),
  linear-gradient(to right,#050505 calc(50% - 746 * var(--u)),transparent calc(50% - 676 * var(--u)),
    transparent calc(50% + 676 * var(--u)),#050505 calc(50% + 746 * var(--u)))}

/* header */
.topbar{position:absolute;left:0;right:0;top:0;height:0;z-index:30}
.brand{position:absolute;left:calc(75 * var(--u));top:calc(27 * var(--u));width:calc(31.5 * var(--u));height:calc(48.5 * var(--u))}
.brand svg{display:block;width:100%;height:100%}
.links{position:absolute;left:50%;top:calc(51 * var(--u));transform:translate(-50%,-50%);display:flex;white-space:nowrap;
  font-size:calc(19 * var(--u));font-weight:400;color:var(--nav)}
.links a:nth-child(2){margin-left:calc(24.5 * var(--u))}
.links a:nth-child(3){margin-left:calc(23.5 * var(--u))}
.links a:nth-child(4){margin-left:calc(26 * var(--u))}
.links a:hover{color:var(--ink)}
.pill{display:flex;align-items:center;justify-content:center;border-radius:999px;background:var(--pill);color:var(--pill-ink);
  font-weight:500;white-space:nowrap}
.pill:hover{background:#e4e4e4}
.pill-nav{position:absolute;right:calc(75.4 * var(--u));top:calc(27 * var(--u));width:calc(175 * var(--u));height:calc(49 * var(--u));
  font-size:calc(20.6 * var(--u))}
.pill-nav span{transform:translateY(calc(1 * var(--u)))}
.burger,.menu{display:none}

/* hero */
.headline,.sub,.pill-cta,.hero .ghost{position:absolute;z-index:2}
.headline{left:calc(75.5 * var(--u));top:calc(230.5 * var(--u));font-size:calc(71.6 * var(--h));line-height:calc(80.5 * var(--h));
  font-weight:400;letter-spacing:calc(.3 * var(--h));white-space:nowrap}
.headline span,.sub span{display:block}
.sub{left:calc(75.5 * var(--u));top:calc(230.5 * var(--u) + 189 * var(--h));font-size:calc(20.7 * var(--h));
  line-height:calc(23.5 * var(--h));word-spacing:calc(1.8 * var(--h));color:var(--muted);white-space:nowrap}
.pill-cta{left:calc(74.9 * var(--u));top:calc(230.5 * var(--u) + 264.5 * var(--h));width:calc(175.6 * var(--h));
  height:calc(50 * var(--h));font-size:calc(20.6 * var(--h))}
.hero .ghost{left:calc(74.9 * var(--u) + 220.6 * var(--h));top:calc(230.5 * var(--u) + 279.5 * var(--h));
  font-size:calc(20.6 * var(--h));line-height:1;font-weight:500;letter-spacing:calc(.12 * var(--h));color:#fff;white-space:nowrap}
.ghost:hover{opacity:.75}

/* partner strip */
.logos{position:absolute;z-index:2;left:50%;top:0;width:calc(741 * var(--u));height:0;transform:translateX(calc(-50% + 20 * var(--u)));color:var(--strip)}
.lg{position:absolute;white-space:nowrap}
.lg svg{display:block;width:calc(var(--w) * var(--u));height:calc(var(--ht) * var(--u))}
.lg b{position:absolute;left:calc(var(--wx) * var(--u));top:calc(var(--wy) * var(--u));
  font-family:'IpsumMark','Manrope',sans-serif;font-weight:700;font-size:calc(var(--fs) * var(--u));line-height:1}
.lg1{left:calc(-.5 * var(--u));top:calc(994.7 * var(--u));--w:30.5;--ht:31;--wx:37;--wy:5.6;--fs:18.1}
.lg2{left:calc(206.5 * var(--u));top:calc(995.7 * var(--u));--w:24.5;--ht:30;--wx:31;--wy:7.3;--fs:18.5}
.lg3{left:calc(416.5 * var(--u));top:calc(996.7 * var(--u));--w:28.5;--ht:28;--wx:35;--wy:7.3;--fs:16.15}
.lg4{left:calc(620.5 * var(--u));top:calc(998.7 * var(--u));--w:28.5;--ht:25.5;--wx:37;--wy:8.3;--fs:15.3}
.dot{display:inline-block;width:.09em;height:.09em;border-radius:50%;background:currentColor;vertical-align:.62em;margin-left:.06em}

/* entrance */
@media (prefers-reduced-motion:no-preference){
  .brand,.pill-nav{animation:rise .8s cubic-bezier(.22,1,.36,1) both}
  .links{animation:riseNav .8s cubic-bezier(.22,1,.36,1) both}
  .headline{animation:rise .9s cubic-bezier(.22,1,.36,1) .06s both}
  .sub{animation:rise .9s cubic-bezier(.22,1,.36,1) .14s both}
  .pill-cta,.hero .ghost{animation:rise .9s cubic-bezier(.22,1,.36,1) .22s both}
  .lg{animation:fade 1.1s ease .34s both}
}
@keyframes rise{from{opacity:0;transform:translateY(calc(14 * var(--u)))}}
@keyframes riseNav{
  from{opacity:0;transform:translate(-50%,calc(-50% + 14 * var(--u)))}
  to{opacity:1;transform:translate(-50%,-50%)}}
@keyframes fade{from{opacity:0}}

/* ───── portrait / narrow ───── */
@media (max-aspect-ratio:11/10){
  :root{--m:min(calc(100vw / 430), 1.34px)}
  :root,:root:root{--u:var(--m)}
  .stage{display:flex;flex-direction:column;
    padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)}
  .plate-video{inset:0;left:0;top:0;width:100%;height:100%;transform:none;object-position:43% center}
  .plate::after{background:
    linear-gradient(to right,rgba(5,5,5,.86),rgba(5,5,5,.66) 42%,rgba(5,5,5,.2) 78%,rgba(5,5,5,.1)),
    linear-gradient(to bottom,rgba(5,5,5,.72),rgba(5,5,5,.34) 24%,rgba(5,5,5,.34) 56%,rgba(5,5,5,.8) 82%,rgba(5,5,5,.97) 94%,#050505)}
  .topbar{position:relative;height:auto;display:flex;align-items:center;justify-content:space-between;
    padding:calc(22 * var(--m)) calc(26 * var(--m))}
  .brand{position:relative;left:auto;top:auto;width:calc(27 * var(--m));height:calc(41.6 * var(--m));z-index:2}
  .links,.pill-nav{display:none}
  .burger{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:calc(6.6 * var(--m));position:relative;z-index:2;
    width:calc(62 * var(--m));height:calc(44 * var(--m));min-width:44px;min-height:40px;border-radius:999px;cursor:pointer;
    background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);
    -webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}
  .burger i{display:block;width:calc(20 * var(--m));height:2px;background:#fff;border-radius:2px;transition:transform .42s cubic-bezier(.22,1,.36,1)}
  .is-open .burger i:first-child{transform:translateY(calc(4.3 * var(--m))) rotate(45deg)}
  .is-open .burger i:last-child{transform:translateY(calc(-4.3 * var(--m))) rotate(-45deg)}

  .hero{position:relative;z-index:2;flex:1;min-height:0;display:flex;flex-direction:column;justify-content:flex-end;
    padding:0 calc(26 * var(--m))}
  .headline,.sub,.pill-cta,.hero .ghost{position:static}
  .headline{font-size:calc(48 * var(--m));line-height:1.12;letter-spacing:0;white-space:normal}
  .headline span,.sub span{display:inline}
  .sub{margin-top:calc(18 * var(--m));font-size:max(14px,calc(17 * var(--m)));line-height:1.5;word-spacing:0;white-space:normal;max-width:calc(380 * var(--m))}
  .actions{display:flex;align-items:center;gap:calc(28 * var(--m));margin-top:calc(26 * var(--m))}
  .pill-cta{width:calc(176 * var(--m));height:calc(52 * var(--m));min-height:44px;font-size:max(14px,calc(17 * var(--m)))}
  .hero .ghost{font-size:max(14px,calc(17 * var(--m)))}

  .logos{position:relative;left:auto;top:auto;transform:none;width:auto;height:auto;display:grid;grid-template-columns:auto auto;
    justify-content:space-between;gap:calc(18 * var(--m)) calc(24 * var(--m));padding:calc(34 * var(--m)) calc(26 * var(--m)) calc(26 * var(--m))}
  .lg{position:static;display:flex;align-items:center;gap:calc(7 * var(--m))}
  .lg b{position:static}

  .menu{display:block;position:absolute;inset:0;z-index:20;overflow-y:auto;opacity:0;visibility:hidden;
    background:linear-gradient(to bottom,rgba(5,5,5,.9),rgba(5,5,5,.97));-webkit-backdrop-filter:blur(22px);backdrop-filter:blur(22px);
    transition:opacity .42s,visibility .42s}
  .is-open .menu{opacity:1;visibility:visible}
  .menu-inner{min-height:100%;display:flex;flex-direction:column;
    padding:calc(env(safe-area-inset-top) + 108 * var(--m)) calc(26 * var(--m)) calc(env(safe-area-inset-bottom) + 30 * var(--m))}
  .menu-eyebrow{color:var(--strip);font-size:max(12px,calc(13 * var(--m)));letter-spacing:.18em;text-transform:uppercase;margin-bottom:calc(14 * var(--m))}
  .menu-list a{display:flex;justify-content:space-between;align-items:center;font-size:max(25px,calc(31 * var(--m)));
    padding:calc(15 * var(--m)) 0;border-bottom:1px solid rgba(255,255,255,.1)}
  .menu-list a::after{content:"";width:.28em;height:.28em;border-top:2px solid var(--strip);border-right:2px solid var(--strip);transform:rotate(45deg)}
  .menu-foot{margin-top:auto;padding-top:calc(28 * var(--m));display:flex;flex-direction:column;align-items:center;gap:calc(20 * var(--m))}
  .menu-foot .pill{align-self:stretch;height:calc(54 * var(--m));min-height:46px;font-size:max(15px,calc(17 * var(--m)))}
  .menu-eyebrow,.menu-list li,.menu-foot{opacity:0;transform:translateY(calc(14 * var(--m)));
    transition:opacity .42s cubic-bezier(.22,1,.36,1),transform .42s cubic-bezier(.22,1,.36,1)}
  .is-open .menu-eyebrow,.is-open .menu-list li,.is-open .menu-foot{opacity:1;transform:none}
  .is-open .menu-eyebrow{transition-delay:.06s}
  .is-open .menu-list li:nth-child(1){transition-delay:.1s}
  .is-open .menu-list li:nth-child(2){transition-delay:.16s}
  .is-open .menu-list li:nth-child(3){transition-delay:.22s}
  .is-open .menu-list li:nth-child(4){transition-delay:.28s}
  .is-open .menu-foot{transition-delay:.34s}
}

/* tablet portrait */
@media (min-width:600px) and (max-aspect-ratio:11/10){
  :root{--m:min(calc(100vw / 860), calc(100vh / 760), 1.25px)}
  .plate-video{object-position:44% center}
  .plate::after{background:
    linear-gradient(to right,rgba(5,5,5,.84),rgba(5,5,5,.6) 42%,rgba(5,5,5,.16) 78%,rgba(5,5,5,.06)),
    linear-gradient(to bottom,rgba(5,5,5,.66),rgba(5,5,5,.28) 24%,rgba(5,5,5,.3) 56%,rgba(5,5,5,.78) 82%,rgba(5,5,5,.96) 94%,#050505)}
  .topbar{padding:calc(28 * var(--m)) calc(48 * var(--m))}
  .hero{padding:0 calc(48 * var(--m))}
  .headline{font-size:calc(70 * var(--m))}
  .headline span{display:block;white-space:nowrap}
  .sub{max-width:calc(520 * var(--m))}
  .logos{grid-template-columns:repeat(4,auto);padding:calc(48 * var(--m)) calc(48 * var(--m)) calc(34 * var(--m))}
}

@media (prefers-reduced-motion:reduce){
  .menu,.menu *,.burger i{transition-duration:.001s!important;transition-delay:0s!important}
}
</style>
</head>
<body>
<div class="stage" id="stage">
  <div class="plate">
    <video class="plate-video" autoplay muted loop playsinline preload="auto" aria-hidden="true">
      <source src="https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20260808_112712_da9d53df-6d27-4b12-bdf6-aa9dc2622bdf.mp4" type="video/mp4">
    </video>
  </div>

  <header class="topbar">
    <a class="brand" href="/" aria-label="Home">
      <svg viewBox="0 0 31.5 48.5" aria-hidden="true">
        <defs>
          <linearGradient id="bg1" gradientUnits="userSpaceOnUse" x1="8" y1="0" x2="34.1" y2="28.9">
            <stop offset="0" stop-color="#9e9e9e"/><stop offset=".28" stop-color="#a6a6a6"/><stop offset=".34" stop-color="#a3a3a3"/>
            <stop offset=".40" stop-color="#3a3a3a"/><stop offset=".55" stop-color="#414141"/><stop offset=".60" stop-color="#7a7a7a"/>
            <stop offset=".68" stop-color="#8e8e8e"/><stop offset=".80" stop-color="#a9a9a9"/><stop offset=".95" stop-color="#c4c4c4"/>
            <stop offset="1" stop-color="#cccccc"/>
          </linearGradient>
        </defs>
        <path d="M21.5 0L21.5 19.5L31.5 19.5L31.5 29L10 48.5L10 28.5L0.5 28.5L0.5 18.5Z" fill="url(#bg1)"/>
        <rect x=".5" y="18.5" width="9" height="10" fill="#fdfdfd"/>
        <rect x="22" y="19.5" width="9.5" height="9.5" fill="#fdfdfd"/>
      </svg>
    </a>
    <nav class="links" aria-label="Primary"><a href="#about">About</a><a href="#features">Features</a><a href="#faq">FAQ</a><a href="#contact">Contact</a></nav>
    <a class="pill pill-nav" href="/app"><span>Get Started</span></a>
    <button class="burger" id="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><i></i><i></i></button>
  </header>

  <nav class="menu" id="menu" aria-label="Mobile" aria-hidden="true">
    <div class="menu-inner">
      <p class="menu-eyebrow">Menu</p>
      <ul class="menu-list">
        <li><a href="#about">About</a></li><li><a href="#features">Features</a></li>
        <li><a href="#faq">FAQ</a></li><li><a href="#contact">Contact</a></li>
      </ul>
      <div class="menu-foot">
        <a class="pill" href="/app">Get Started</a>
        <a class="ghost" href="/docs">View Architecture</a>
      </div>
    </div>
  </nav>

  <main class="hero" id="hero">
    <h1 class="headline"><span>The Next Layer</span> <span>of Intelligence</span></h1>
    <p class="sub"><span>A unified infrastructure platform to help teams build,</span> <span>ship, and scale AI systems with confidence.</span></p>
    <div class="actions">
      <a class="pill pill-cta" href="/app"><span>Get Started</span></a>
      <a class="ghost" href="/docs">View Architecture</a>
    </div>
  </main>

  <div class="logos" id="logos">
    <div class="lg lg1">
      <svg viewBox="0 0 30 31" fill="currentColor" aria-hidden="true">
        <mask id="bite"><rect width="30" height="31" fill="#fff"/><circle cx="19.5" cy="10.5" r="8.2" fill="#000"/></mask>
        <path mask="url(#bite)" fill-rule="evenodd" d="M0 0H30V31H0ZM6 6V25H24V6Z"/>
        <circle cx="19.5" cy="10.5" r="5.1"/>
      </svg><b>logoipsum</b>
    </div>
    <div class="lg lg2">
      <svg viewBox="0 0 25 30" fill="currentColor" aria-hidden="true">
        <rect width="6" height="30"/><path d="M17 4a8.5 8.5 0 0 1 0 17z"/><path d="M15.5 9a8.5 8.5 0 0 0 0 17z"/>
      </svg><b>logoipsum<span class="dot"></span></b>
    </div>
    <div class="lg lg3">
      <svg viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="3.1" aria-hidden="true">
        <circle cx="14" cy="14" r="12.35"/><path d="M2.5 10C10 9 16 14 13 25.5"/><path d="M25.5 18C18 19 12 14 15 2.5"/>
      </svg><b>logoipsum</b>
    </div>
    <div class="lg lg4">
      <svg viewBox="0 0 28 25.5" aria-hidden="true">
        <path fill="currentColor" d="M0 14C1.5 5.5 7 0 14 0s12.500 5.500 14 14c-4.500-3.500-9.500-3.500-14 0-4.500-3.500-9.500-3.500-14 0z"/>
        <path fill="none" stroke="currentColor" stroke-width="3.05" d="M.5 18.500c4.500-3 9-3 13.500 0s9 3 13.500 0M3 23.500c3.700-2 7.300-2 11 0s7.300 2 11 0"/>
      </svg><b>logoipsum</b>
    </div>
  </div>
</div>

<script>
const stage = document.getElementById('stage'), burger = document.getElementById('burger'), menu = document.getElementById('menu');
function setMenu(open) {
  stage.classList.toggle('is-open', open);
  burger.setAttribute('aria-expanded', String(open));
  burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  menu.setAttribute('aria-hidden', String(!open));
  for (const id of ['hero', 'logos']) document.getElementById(id).inert = open;
}
burger.addEventListener('click', () => setMenu(!stage.classList.contains('is-open')));
menu.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
addEventListener('keydown', e => {
  if (e.key === 'Escape' && stage.classList.contains('is-open')) { setMenu(false); burger.focus(); }
});
addEventListener('resize', () => { if (innerWidth / innerHeight > 1.1) setMenu(false); });
</script>
</body>
</html>

        time.sleep(0.05)
    pytest.fail(f"stuck: {run}")


def client_for(tmp_path, **replies):
    return TestClient(create_app(str(tmp_path / "t.db"), FakeLLM(**replies)))


def start(c, **extra):
    return c.post("/runs", json={"bot": "dev-buddy", "goal": "six times seven"} | extra, headers=H).json()["id"]


@pytest.mark.parametrize("approved,expected", [(True, "42"), (False, "rejected")])
def test_code_runs_only_after_approval(tmp_path, approved, expected):
    with client_for(tmp_path, planner=[PLAN], coder=[CALL, "done"], reviewer=[OK]) as c:
        rid = start(c)
        run = wait(c, rid, "awaiting_approval")
        assert not any("run_python ->" in e["text"] for e in run["events"])
        c.post(f"/runs/{rid}/decision", json={"approved": approved}, headers=H)
        run = wait(c, rid, "done", "failed")
        assert run["status"] == "done"
        assert any(expected in e["text"] for e in run["events"] if e["text"].startswith("run_python"))


def test_reviewer_sends_work_back(tmp_path):
    with client_for(tmp_path, planner=[PLAN], coder=["v1", "v2"], reviewer=[NO, OK]) as c:
        run = wait(c, start(c), "done", "failed")
        assert run["result"] == "It is 42"
        assert [e["agent"] for e in run["events"]] == ["planner", "coder", "reviewer", "coder", "reviewer"]


def test_unapproved_work_is_labelled(tmp_path):
    with client_for(tmp_path, planner=[PLAN], coder=["a", "b", "c"], reviewer=[NO, NO, NO]) as c:
        assert "Not approved" in wait(c, start(c), "done")["result"]


def test_skill_reuses_plan(tmp_path):
    with client_for(tmp_path, planner=[PLAN], coder=["a", "b"], reviewer=[OK, OK]) as c:
        rid = start(c)
        wait(c, rid, "done")
        assert c.post(f"/runs/{rid}/skill", json={"name": "sums"}, headers=H).status_code == 200
        wait(c, start(c, skill="sums"), "done")  # planner has no replies left


def test_due_routine_starts_a_run(tmp_path):
    with client_for(tmp_path) as c:
        crew = c.app.state.crew
        started = []
        crew.start = lambda bot, goal: started.append((bot, goal))
        c.post("/routines", json={"bot": "dev-buddy", "goal": "daily check", "every_minutes": 60}, headers=H)
        crew.tick(time.time() + 3601)
        assert started == [("dev-buddy", "daily check")]


def test_cross_site_post_blocked(tmp_path):
    with client_for(tmp_path) as c:
        assert c.post("/runs", json={"bot": "dev-buddy", "goal": "hello"}).status_code == 403


def test_missing_key_is_reported(tmp_path, monkeypatch):
    monkeypatch.delenv("LLM_API_KEY", raising=False)
    with TestClient(create_app(str(tmp_path / "t.db"))) as c:
        assert "LLM_API_KEY" in wait(c, start(c), "failed")["result"]
