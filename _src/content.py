# -*- coding: utf-8 -*-
"""Single source of content for the portfolio. Every fact here was checked against
the project repos, reports or verified CV facts (Nov 2026). Edit here, then run build.py."""

PERSON = dict(
    name="Gaspar Amiune",
    role="Mechatronics engineer · AI-native builder",
    tagline="I build real systems across mechanics, electronics and software, and I use AI agents every day to ship them.",
    intro=("Final-year BSc Mechatronics Engineering student at SDU Sønderborg (June 2027), founder of PourStock, "
           "and Turbocor compressor Failure Investigator at Danfoss. Argentine and Italian, based in Denmark."),
    github="https://github.com/gasparamiune",
    location="Sønderborg, Denmark",
)

# Skill catalogue: id -> (label, group). Projects reference these ids, so the home page
# can count and filter by skill.
SKILLS = {
    "agents":   ("Claude Code & multi-agent workflows", "AI engineering"),
    "llmapi":   ("Claude API & LLM routing", "AI engineering"),
    "aigov":    ("AI rules, quality gates & review", "AI engineering"),
    "cv":       ("Computer vision (OpenCV, MediaPipe)", "AI engineering"),
    "python":   ("Python", "Software"),
    "ts":       ("TypeScript / React", "Software"),
    "sql":      ("PostgreSQL / Supabase", "Software"),
    "cicd":     ("CI, Docker & Linux deployment", "Software"),
    "web3d":    ("three.js & interactive web", "Software"),
    "cpp":      ("C / C++ on microcontrollers", "Embedded & control"),
    "control":  ("Control (PID, LQR)", "Embedded & control"),
    "sil":      ("Software-in-the-loop testing", "Embedded & control"),
    "simulink": ("MATLAB / Simulink", "Embedded & control"),
    "cad":      ("Parametric CAD & rendering", "Mechanical & simulation"),
    "fea":      ("FEA (Ansys & scripted)", "Mechanical & simulation"),
    "cfd":      ("CFD", "Mechanical & simulation"),
    "pcb":      ("PCB design & bench testing", "Electronics"),
    "sysmeth":  ("Requirements, budgets & single source of truth", "Engineering method"),
    "product":  ("Product & go-to-market", "Engineering method"),
}

CATS = {
    "product": "Products & AI",
    "engineering": "Engineering",
    "university": "University",
}

PROJECTS = [
# ---------------------------------------------------------------- PourStock
dict(
    slug="pourstock", title="PourStock", cat="product", year="2026", featured=True,
    short="My startup: one operations app for restaurants, hotels and cafés, built from scratch with Claude Code. Live prototype.",
    status=("Live prototype", "live"), role="Founder and developer", team="Solo founder, AI coding agents",
    links=[("Live site", "https://www.pourstock.com", "live")],
    cover="pourstock/cover.webp", hero="pourstock/floor-merge.webp",
    intro=[
        "After almost five years working in restaurants and hotels in Italy and Denmark, I built the tool I always wanted: floor plan and orders, "
        "kitchen screens, the bar, reception and housekeeping, stock, shift planning, forecasts and reports in one app. "
        "It runs as a live prototype at pourstock.com.",
        "I used Claude to build it from scratch since November 2025. My work is the product, the architecture and the rules that keep "
        "AI-written code safe to ship. Claude also parses staff commands in English or Danish, such as \"Freja syg lørdag\" (Freja sick on Saturday).",
    ],
    did=[
        "<b>AI constitution:</b> a written rulebook every coding agent must follow (tenant isolation, additive-only database changes, banned actions), with its key rules checked automatically on every change.",
        "<b>Quality gate:</b> unit tests, end-to-end browser tests and rule checks run on Linux CI before any change is merged.",
        "<b>24/7 support agent:</b> staff report a problem on Telegram or in the app, Claude triages and answers on the same channel, and fixable bugs go to a coding agent whose fix must pass the tests.",
        "<b>Forecast-driven planning:</b> a Python demand-forecasting service (Docker) feeds the AI shift planner and a stock agent that drafts supplier orders for a manager to approve.",
        "<b>Load tests with 10 simulated venues:</b> completed steps rose from 58 % to 96 % after the fixes they pointed to.",
    ],
    how=[
        ("TypeScript + React", "the web app every role uses: floor, kitchen, bar, reception, stock and shifts."),
        ("PostgreSQL (Supabase)", "the data model, with row-level security so each venue only ever sees its own data."),
        ("Deno edge functions", "server-side logic and the calls to Claude, kept behind one shared helper."),
        ("Python", "the demand-forecasting service, packaged as a Docker container."),
        ("Playwright", "end-to-end tests that click through the app like a waiter would."),
    ],
    diagram="pourstock",
    videos=[
        ("pourstock/floor-merge.mp4", "Floor plan: merging tables during live service.", "pourstock/floor-merge.webp"),
        ("pourstock/forecasting.mp4", "Forecasting: expected covers per day and how sure the model is.", "pourstock/forecasting.webp"),
        ("pourstock/shifts.mp4", "AI shift planner: a full week generated, then tuned by the manager.", "pourstock/shifts.webp"),
        ("pourstock/kitchen.mp4", "Kitchen screen: courses fired and timed per table.", "pourstock/kitchen.webp"),
        ("pourstock/stock-payment.mp4", "Stock: sold drinks come off the stock count at payment.", "pourstock/stock-payment.webp"),
        ("pourstock/menu-editor.mp4", "Menu editor with ingredients and availability.", "pourstock/menu-editor.webp"),
    ],
    gallery=[
        ("pourstock/hotel-peek.webp", "Housekeeping: arrivals readiness and room status for the day."),
        ("pourstock/wine-pairing.webp", "Wine pairing suggestions shown with each course."),
        ("pourstock/pet-league.webp", "A small game layer: each venue's mascot climbs a league as the team uses the app."),
    ],
    skills=["agents", "aigov", "llmapi", "ts", "sql", "cicd", "python", "product"],
),
# ---------------------------------------------------------------- ARGUS
dict(
    slug="argus", title="ARGUS lunar rover", cat="university", year="2026", featured=True,
    short="A 20 kg lunar rover I designed end to end on my own and built as a full-scale prototype, with a drivable 3D test on the web.",
    status=("Built prototype + live 3D test", "live"), role="Designer and builder", team="Solo project, SDU · Sep 2026 – present",
    links=[("Drive it on the Moon", "https://gasparamiune.github.io/ARGus/surface-test/", "play"),
           ("Project site", "https://gasparamiune.github.io/ARGus/", "live")],
    cover="argus/01_deployed_driving.webp", hero="argus/03_at_station_APXS_down.webp",
    intro=[
        "ARGUS is the Space Systems Engineering project of SDU's fifth semester: a 20 kg rover that spends one "
        "equatorial lunar day studying how the soil would behave under a lander's plume, so future landing pads can be built from it. It is a solo project: "
        "I did the mechanical, thermal, power and software design, and built the full-scale prototype in carbon-fibre-reinforced PETG.",
        "Every number in the project lives in one source of truth. Mass, power and thermal "
        "budgets, tables, figures and the report are rebuilt from it, so a design change propagates everywhere at once. "
        "I used Claude agents to build the CAD generators, the checks and the documents under that system.",
    ],
    did=[
        "<b>Solo, from requirements to hardware:</b> I took the rover from requirements to a reviewed design and built the full-scale prototype in carbon-fibre-reinforced PETG.",
        "<b>Single source of truth:</b> one Python model computes every budget; the report, tables and web pages are generated from it.",
        "<b>Revision system:</b> every design change gets a dated revision and is checked against the mass limit and margins.",
        "<b>Four-wheel rocker-differential</b> chassis, a lid-mounted solar array over a zenith radiator, stereo cameras and an APXS instrument.",
        "<b>Surface Test:</b> a browser game where you drive the current design on the Moon, switch revisions and inspect every part down to each screw.",
    ],
    how=[
        ("Python", "the budget model (mass, power, thermal, illumination) that every document reads from."),
        ("Ansys Workbench, KiCad, MATLAB/Simulink", "structural checks, the electronics and the control models, on an AMD Zynq UltraScale+ target."),
        ("CadQuery + Blender scripts", "generate each part, the assembly and the renders from code."),
        ("JavaScript + three.js", "the Surface Test: real CAD meshes, a soil and slope model and live power figures."),
        ("XeLaTeX", "the report, rebuilt with numbers injected from the model."),
    ],
    code=("python", "budgets.py: the single source of truth (excerpt)", """# Single source of truth for every number quoted in the A1 report.
S_SOL   = 1361.0          # W/m^2  solar flux at the Moon
SIGMA   = 5.67e-8         # W/m^2K^4 Stefan-Boltzmann
G_MOON  = 1.62            # m/s^2
FLUX_VAR = 0.035          # +-3.5 % over the year
S_MAX   = S_SOL*(1+FLUX_VAR)   # thermal worst case  -> 1408.6 W/m2
S_MIN   = S_SOL*(1-FLUX_VAR)   # power worst case    -> 1313.4 W/m2
T_REG_HOT = (S_MAX/SIGMA)**0.25   # design hot case of the regolith""",
          "Design worst cases are derived, not typed in: the hot case drives thermal, the cold case drives power."),
    embed=("https://gasparamiune.github.io/ARGus/surface-test/", "ARGUS Surface Test: WASD to drive, switch design revisions, open any part."),
    gallery=[
        ("argus/01_deployed_driving.webp", "Deployed and driving, mast raised."),
        ("argus/02_stowed_in_0.5m_cube.webp", "Stowed inside its 0.5 m launch envelope."),
        ("argus/04_leg_closeup.webp", "Wheel and rocker close-up."),
        ("argus/05_internal_layout_cutaway.webp", "Internal layout cutaway."),
        ("argus/06_exploded_view.webp", "Exploded view of the assembly."),
        ("argus/inside_lower.webp", "Lower tier: battery, warm box, differential and drives, each labelled."),
        ("argus/inside_upper.webp", "Upper tier: compute, radio, cameras and the APXS head."),
        ("argus/wheel_before_after.webp", "A design revision: the wheel's spoke-to-hub joint before and after."),
    ],
    skills=["sysmeth", "cad", "fea", "pcb", "python", "web3d", "agents"],
),
# ---------------------------------------------------------------- Hedge agents
dict(
    slug="hedge-agents", title="Hedge agents", cat="product", year="2026", featured=True,
    short="Always-on trading agents in Python: eight agents score stocks and crypto, and only broad agreement raises a signal. Paper trading on IBKR.",
    status=("Paper trading · private code", "private"), role="Builder", team="Personal project · Nov 2025 – present",
    links=[],
    cover=None, hero=None,
    intro=[
        "A personal trading system that watches markets on a schedule: a deep cycle once a day and an intraday cycle "
        "every 30 minutes on weekdays. It trades an Interactive Brokers (IBKR) paper-trading account, not real money. Eight scoring agents each look at one angle "
        "(fundamentals, valuation, catalysts, institutional flow, moat, macro) and returns a normalised score.",
        "The idea is that no single signal is enough. A weighted engine merges the scores, and the top conviction tier "
        "needs several agents to agree plus a fresh written thesis from an LLM. A central orchestrator runs the cycle, and everything sits behind a risk gate.",
    ],
    did=[
        "<b>Eight scoring agents</b> and a central orchestrator feeding one scoring engine.",
        "<b>Conviction tiers</b> (HIGH, MEDIUM, LOW, Watch) with explicit rules, so every decision can be traced.",
        "<b>Risk gate:</b> kill switch, maximum actions per day, heartbeat and a protected halt endpoint.",
        "<b>One LLM router</b> with budget caps and retry, so model costs and outages cannot run away.",
        "<b>Paper trading on IBKR</b> with Telegram alerts; the code stays private.",
    ],
    how=[
        ("Python + FastAPI", "agents, orchestrator, scoring engine, portfolio planner and the risk gate."),
        ("PostgreSQL + Redis", "positions, scores and the state shared between agents."),
        ("APScheduler", "runs the daily and 30-minute cycles."),
        ("Interactive Brokers API", "orders on a paper-trading account."),
        ("LLM router", "one choke point for every model call, with budget caps."),
    ],
    diagram="hedge",
    code=("python", "conviction.py: how a tier is decided (excerpt)", """def _tier_for(agg, agreement, llm_conviction, has_required,
              llm_outage=False, llm_fresh_long=False) -> Tier:
    if not has_required:
        return Tier.WATCH
    for tier in (Tier.HIGH, Tier.MEDIUM, Tier.LOW):
        min_agg, min_agree, min_llm_conv = TIER_RULES[tier]
        if tier is Tier.HIGH and not llm_fresh_long:
            continue
        if llm_outage:
            # a HIGH position is never granted without a fresh LLM read
            if tier is Tier.HIGH:
                continue
            llm_ok = True
        else:
            llm_ok = (llm_conviction or 0.0) >= min_llm_conv
        if agg >= min_agg and agreement >= min_agree and llm_ok:
            return tier
    return Tier.WATCH""", "Graceful degradation: if the LLM is down, lower tiers still work, but the top tier is withheld."),
    gallery=[],
    skills=["python", "agents", "llmapi", "sql", "sysmeth"],
),
# ---------------------------------------------------------------- ARGOS-H1
dict(
    slug="argos-h1", title="ARGOS-H1 engine", cat="engineering", year="2026", featured=True,
    short="A 500 N self-landing hybrid rocket engine and its C++ controller, designed with AI agents. Design and simulation only.",
    status=("Design & simulation only", "sim"), role="Designer", team="Personal project (the rocket airframe is my brother's)",
    links=[("Engineering package", "https://github.com/gasparamiune/p1-propulsion/tree/main/argos-engine", "code")],
    cover="engine/engine_section_labelled.webp", hero="engine/plume_artistic_side.webp",
    intro=[
        "The engine for my brother's ARGOS H1 rocket: a 500 N nitrous-oxide / ABS hybrid that must lift the rocket, "
        "throttle down and bring it back to an upright landing, steering with a two-axis gimbal.",
        "I did this interdisciplinary work on my own with AI agents: requirements, combustion, CAD, assembled-engine FEA, "
        "plume CFD and the controller firmware. Nothing has been built or fired; every number carries an evidence tag "
        "that says where it comes from.",
    ],
    did=[
        "<b>Requirements first:</b> engine requirements turned into firmware interfaces, and each release checked against them.",
        "<b>C++ controller firmware</b> for a Teensy 4.1 (ARM Cortex-M7): ignition, throttle, shutdown and relight lockout.",
        "<b>Software-in-the-loop:</b> every release tested against a simulated engine and reviewed independently.",
        "<b>Assembled-engine 3D FEA</b> with a margin for every part under every load case, plus plume CFD and landing Monte Carlo.",
        "<b>Found and fixed a real hazard:</b> a faulty seat-temperature sensor could fake the \"lit\" signal; the fix freezes and checks it through ignition.",
    ],
    how=[
        ("C++ (Teensy 4.1)", "the engine control unit: sequencing, sensor checks and fault handling."),
        ("C++ simulation (SIL)", "a model of the engine the firmware runs against before any hardware exists."),
        ("Python", "combustion sizing, FEA post-processing, Monte Carlo and the 161-page datasheet build."),
        ("CAD via SolidWorks MCP", "the engine part set, driven by agents and checked by the FEA."),
    ],
    videos=[("engine/plume_startup.mp4", "CFD of the exhaust plume during start-up.", "engine/plume_T_full.webp")],
    gallery=[
        ("engine/engine_iso.webp", "Engine assembly."),
        ("engine/engine_section_labelled.webp", "Labelled section: injector, combustion chamber, fuel grain and nozzle."),
            ("engine/plume_artistic_side.webp", "Artistic render (Blender) built from the CFD fields, with its own label: appearance only, not a measurement."),
        ("engine/plume_mach_near.webp", "Plume CFD: Mach number near the nozzle."),
        ("engine/plume_schlieren_near.webp", "Plume CFD: synthetic schlieren image of the shock structure."),
        ("engine/fea_max_thrust_vm.webp", "3D FEA at maximum thrust (von Mises stress)."),
        ("engine/fea_min_margins.webp", "Lowest margin of safety for every part across all load cases."),
        ("engine/landing_scatter.webp", "Landing Monte Carlo: touchdown speed and tilt over 500 dispersed runs."),
    ],
    skills=["cpp", "sil", "control", "cad", "fea", "cfd", "sysmeth", "agents"],
),
# ---------------------------------------------------------------- Quantum book
dict(
    slug="quantum-book", title="Quantum Book", cat="product", year="2026",
    short="An interactive companion to my Quantum Physics course: explanations, simulations, 873 exercises and four exam bosses.",
    status=("Live", "live"), role="Builder", team="Personal study project",
    links=[("Open the book", "https://gasparamiune.github.io/quantum-physics-book/", "live"),
           ("Source", "https://github.com/gasparamiune/quantum-physics-book", "code")],
    cover="quantum/home.webp", hero="quantum/home.webp",
    intro=[
        "I turned a whole semester of Quantum Physics into a book I actually wanted to study from. Every course file was "
        "read page by page and turned into explanations, interactive explorations and practice with step-by-step hints.",
        "It ends with four \"final bosses\", one per exam topic: the infinite well, the oscillator, hydrogen and solids. "
        "It is an unofficial study aid, built with AI agents and checked by an independent computation of the answers.",
    ],
    did=[
        "<b>Coverage tracking:</b> every teaching item in the course is linked to an explanation, an exercise or a figure.",
        "<b>Answer checks:</b> final answers are verified by a second, independent computation.",
        "<b>Runs fully in the browser</b>: maths rendering, a calculator, notes and pen drawings saved locally.",
    ],
    how=[
        ("JavaScript", "the reader, exercises, simulations and progress tracking."),
        ("KaTeX + math.js", "maths typesetting and the built-in calculator."),
        ("Node build + Python (numpy, scipy, sympy)", "turns Markdown/YAML content into the site and checks the answers."),
    ],
    embed=("https://gasparamiune.github.io/quantum-physics-book/", "The live book."),
    gallery=[("quantum/home.webp", "Home: start here, follow the lectures, practise, or face the final bosses.")],
    skills=["agents", "web3d", "python", "sysmeth"],
),
# ---------------------------------------------------------------- AI bubble
dict(
    slug="ai-bubble", title="AI Bubble monitor", cat="product", year="2026",
    short="A phone-friendly dashboard that tracks the signals that would pop the AI boom, refreshed by a cron job in the cloud.",
    status=("Live", "live"), role="Builder", team="Personal project",
    links=[("Open the dashboard", "https://gasparamiune.github.io/ai-buble/", "live"),
           ("Source", "https://github.com/gasparamiune/ai-buble", "code")],
    cover="aibubble/home.webp", hero="aibubble/home.webp",
    intro=[
        "A free, always-on monitor for one question: is the AI investment boom still healthy? It compares hyperscaler "
        "capex growth with AI revenue growth, tracks a scoreboard of eight triggers, and shows live prices.",
        "GitHub Pages hosts it and GitHub Actions refreshes the data after every US market close, so it works with my laptop off.",
    ],
    did=[
        "<b>Serverless by design:</b> a scheduled workflow fetches prices and commits a data file; the page just renders it.",
        "<b>Trigger scoreboard</b> with clear thresholds for each risk, from capex cuts to credit stress.",
        "<b>Optional headlines and AI analysis</b> wired in through repository secrets.",
    ],
    how=[
        ("JavaScript (Node)", "the refresh script that pulls prices and headlines."),
        ("GitHub Actions", "the weekday cron that keeps the data fresh."),
        ("HTML + CSS", "a single static dashboard that reads one JSON file."),
    ],
    embed=("https://gasparamiune.github.io/ai-buble/", "The live dashboard."),
    gallery=[("aibubble/home.webp", "The dashboard: the money-in vs money-out signal, the next check and live prices.")],
    skills=["cicd", "python", "product"],
),
# ---------------------------------------------------------------- COOL-BENCH
dict(
    slug="cool-bench", title="COOL-BENCH", cat="university", year="2026",
    short="A temperature and pressure bench simulator for Danfoss cooling-system controllers. I designed all the electronics and the protection system.",
    status=("In progress", "wip"), role="Electronics and protection system", team="Experts in Teams, eleven students, SDU with Danfoss",
    links=[],
    cover=None, hero=None,
    intro=[
        "An interdisciplinary SDU project running until December 2026. Instead of a real refrigeration circuit, the bench "
        "uses adjustable sensor-simulation circuits and switches to represent temperature, pressure, defrost demand and a sensor fault.",
        "A controller application calculates superheat, commands a valve, runs a timed defrost and manages alarms, while a "
        "stepper-driven pointer shows the valve position. A validation tool guides an operator through test scenarios and saves traceable results.",
    ],
    did=[
        "<b>My share:</b> I designed all the electronics of the bench and its protection system.",
        "We worked as a team of eleven from many disciplines and countries, with Danfoss as company partner.",
        "Deliverables: an integrated demonstrator, calibrated interfaces, controller and validation software, and test evidence.",
    ],
    how=[("Embedded controller + validation software", "scenario-based acceptance tests with saved, traceable results.")],
    diagram="coolbench",
    gallery=[],
    skills=["sysmeth", "control", "pcb"],
),
# ---------------------------------------------------------------- IFEM
dict(
    slug="robotic-arm-fea", title="Robotic arm link FEA", cat="university", year="",
    short="Finite element analysis of a self-designed robotic arm link under a 100 N bending load, with a mesh convergence study.",
    status=("Individual report", "built"), role="Author", team="Introduction to FEM, individual",
    links=[],
    cover="ifem/fea_000.webp", hero="ifem/fea_026.webp",
    intro=[
        "I designed the last link of a robotic arm in Ansys Discovery and analysed it in Ansys Mechanical: a fixed mounting "
        "face and a 100 N load at the hand, to create realistic bending.",
        "Three meshes (4, 2 and 1 mm) were compared to check that the result does not depend on the mesh, and two stress "
        "probes away from the concentrations gave a consistent comparison between them.",
    ],
    did=[
        "Derived the strong and weak forms of linear elasticity and a bending sanity-check model before trusting the solver.",
        "Ran the mesh convergence study for deformation and von Mises stress.",
        "Found the highest stresses at the mounting region and the largest deflection at the loaded end, as the beam model predicts.",
    ],
    how=[("Ansys Discovery + Mechanical", "geometry, meshing, static structural solution and probes."),
         ("Python", "convergence plots.")],
    gallery=[
        ("ifem/fea_026.webp", "Total deformation along the link."),
        ("ifem/fea_000.webp", "Stress concentration around the mounting bore."),
        ("ifem/fea_043.webp", "Von Mises stress."),
        ("ifem/fea_006.webp", "The link geometry."),
        ("ifem/fea_016.webp", "Refined mesh at the mounting hole."),
        ("ifem/fea_020.webp", "Convergence of maximum deformation with mesh size."),
        ("ifem/fea_045.webp", "Stress probes compared across the three meshes."),
    ],
    skills=["fea", "cad", "python"],
),
# ---------------------------------------------------------------- Drone
dict(
    slug="flood-drone", title="Flood surveillance drone", cat="university", year="2024",
    short="A quadcopter for flood surveillance: dynamics model, PID control in Simulink, a custom PCB and a built prototype.",
    status=("Built & tested", "built"), role="Electronics and testing lead", team="Semester project, team of six",
    links=[],
    cover="drone/d_155.webp", hero="drone/d_000.webp",
    intro=[
        "A quadcopter concept for spotting people in flood zones. The team modelled the quadrotor dynamics, designed PID "
        "controllers in Simulink and built the drone around its frame and a custom PCB.",
        "I was in charge of electronics and testing: the PCB, wiring and the bench tests that validated the motors, "
        "ESCs and sensors before flight.",
    ],
    did=[
        "Designed the electronics and PCB, and assembled the drone.",
        "Characterised the BLDC motors and ESCs on the bench against the manufacturer's data.",
        "Integrated the sensors with the control model and tested the full system.",
    ],
    how=[("MATLAB / Simulink", "quadrotor dynamics and PID attitude control with motor mixing."),
         ("KiCad", "the PCB that carries power distribution and the sensors."),
         ("Ansys", "static check of the frame arms.")],
    gallery=[
        ("drone/d_000.webp", "The assembled drone."),
        ("drone/d_155.webp", "Full system on the bench."),
        ("drone/d_128.webp", "Frame with the PCB mounted."),
        ("drone/d_129.webp", "Wiring and motor tests."),
        ("drone/d_070.webp", "CAD of the drone with the PCB."),
        ("drone/d_066.webp", "PCB layout."),
        ("drone/d_028.webp", "Simulink: PID loops and motor mixing."),
        ("drone/d_093.webp", "FEA of the frame."),
        ("drone/proto.webp", "First prototype of the concept."),
    ],
    skills=["pcb", "control", "simulink", "fea"],
),
# ---------------------------------------------------------------- Robot dog
dict(
    slug="robot-dog", title="SAP robot dog", cat="university", year="2024",
    short="A companion robot dog with a camera and gas, smoke and flame sensors to keep a home safe.",
    status=("Built prototype", "built"), role="Electronics and programming", team="Semester project, team of five",
    links=[],
    cover="robotdog/g_090.webp", hero="robotdog/g_001.webp",
    intro=[
        "Our first big build: a robot dog that is a companion and a home-safety device at once. It recognises poses with a "
        "camera and watches for CO, CO₂, alcohol vapour and fire.",
        "I worked in the electronics and programming pair: circuit and PCB design, soldering and testing, and the code for "
        "its modes (explorer, police, pose detector, fire detection and companion).",
    ],
    did=[
        "Designed the sensor, motor-controller, ADC and power modules and the PCB.",
        "Soldered and tested the boards, then integrated them into the 3D-printed body.",
        "Wrote the Python behaviours on the Raspberry Pi, including alerts when a gas leak or fire is detected.",
    ],
    how=[("Python (Raspberry Pi)", "behaviour modes, camera pose detection and sensor alerts."),
         ("KiCad", "the custom PCB."),
         ("3D printing", "the body, head and legs.")],
    gallery=[
        ("robotdog/g_090.webp", "The finished prototype."),
        ("robotdog/g_001.webp", "Design render."),
        ("robotdog/g_060.webp", "Our assembled PCB."),
        ("robotdog/g_059.webp", "The board before mounting."),
        ("robotdog/g_106.webp", "PCB layout."),
        ("robotdog/g_088.webp", "Assembly in the workshop."),
        ("robotdog/g_084.webp", "Leg kinematics: hip, knee and side bone."),
        ("robotdog/g_076.webp", "Head design."),
    ],
    skills=["pcb", "python", "cv", "cad"],
),
# ---------------------------------------------------------------- Interstellar
dict(
    slug="interstellar-game", title="AI Interstellar game", cat="university", year="2024",
    short="A space game you play with your bare hand: real-time hand tracking turns gestures into controls.",
    status=("Course project", "built"), role="Developer", team="Course project",
    links=[],
    cover=None, hero=None,
    intro=[
        "A project to learn computer vision by building something fun. You steer a spaceship with your hand in front of a "
        "webcam, close your fist to catch floating astronauts for points, and avoid black holes that take points away.",
        "MediaPipe finds the hand's landmarks in every frame; an open hand moves the cursor and a closed fist acts as a click.",
    ],
    did=["Built the camera pipeline, the gesture logic and the game loop.",
         "Structured the code as menu, hand tracker, game classes, settings and assets."],
    how=[("Python + OpenCV", "camera capture and image handling."),
         ("MediaPipe", "hand landmark detection in real time."),
         ("Pygame", "the game, menus and graphics.")],
    diagram="interstellar",
    gallery=[],
    skills=["cv", "python"],
),
]


# ====================================================================== REV 2 presentation data
# Short names for the skills matrix header.
SHORT = {
    "pourstock": "PourStock", "argus": "ARGUS rover", "hedge-agents": "Hedge agents",
    "argos-h1": "ARGOS-H1 engine", "quantum-book": "Quantum Book",
    "ai-bubble": "AI Bubble monitor", "cool-bench": "COOL-BENCH", "robotic-arm-fea": "Arm link FEA", "flood-drone": "Flood drone", "robot-dog": "Robot dog", "interstellar-game": "Interstellar game",
}

# Featured plates on the home page: media, caption and three key facts (all taken from the project text above).
FEATURE = {
    "pourstock": {"media": ("video", "pourstock/floor-merge.mp4", "pourstock/floor-merge.webp"),
                  "cap": "Floor plan: merging tables during live service. Screen recording.",
                  "keys": ["Live prototype at pourstock.com", "AI constitution and a quality gate on every change", "24/7 Claude support agent for staff"]},
    "argus": {"media": ("img", "argus/06_exploded_view.webp"),
              "cap": "Exploded view of the assembly. CAD render.",
              "keys": ["Solo project, built as a full-scale prototype", "One Python model computes every budget", "A drivable 3D test in the browser"]},
    "hedge-agents": {"media": ("diagram",),
                     "cap": "System map: data, agents, scoring and the safety layer.",
                     "keys": ["Eight scoring agents on an IBKR paper account", "Kill switch, daily action limit, heartbeat", "One LLM router with budget caps"]},
    "argos-h1": {"media": ("img", "engine/plume_render.webp", "fit"),
                 "cap": "Artistic render built from the CFD fields. Appearance only.",
                 "keys": ["C++ controller for a Teensy 4.1", "Software-in-the-loop test on every release", "3D FEA, plume CFD and landing Monte Carlo"]},
}

# Rotating plate in the home hero: (image, project slug, caption, fit)
HERO_SLIDES = [
    ("argus/02_stowed_in_0.5m_cube.webp", "argus", "ARGUS lunar rover, stowed in its 0.5 m launch envelope. CAD render.", ""),
    ("pourstock/floor-merge.webp", "pourstock", "PourStock, the floor plan during service. Screenshot.", "top"),
    ("engine/plume_render.webp", "argos-h1", "ARGOS-H1 engine plume. Artistic render from the CFD fields, appearance only.", "fit"),
    ("drone/d_000.webp", "flood-drone", "Flood surveillance drone, assembled. Photo.", ""),
]

# How the big figure at the top of each project page is shown.
#   cover (default) | top (screenshots, anchored to the top) | fit (whole image on dark) | sheet (small image on the grid)
#   maze (live simulator) | pair (two images) | diagram (no image: the system map)
PAGE_HERO = {
    "pourstock": ("top", "pourstock/floor-merge.webp"),
    "argus": ("cover", "argus/03_at_station_APXS_down.webp"),
    "hedge-agents": ("diagram",),
    "argos-h1": ("fit", "engine/plume_render.webp"),
    "quantum-book": ("top", "quantum/home.webp"),
    "ai-bubble": ("top", "aibubble/home.webp"),
    "cool-bench": ("diagram",),
    "robotic-arm-fea": ("cover", "ifem/fea_016.webp"),
    "flood-drone": ("cover", "drone/d_000.webp"),
    "robot-dog": ("pair", "robotdog/g_090.webp", "robotdog/g_001.webp"),
    "interstellar-game": ("diagram",),
}
PAGE_HERO_CAP = {
    "pourstock": "The floor plan during service. Screenshot of the live product.",
    "argus": "At a science station with the APXS instrument lowered. CAD render.",
    "hedge-agents": "System map: data, agents, scoring and the safety layer.",
    "argos-h1": "Artistic render built from the CFD fields. Appearance only, not a measurement.",
    "quantum-book": "Home of the book. Screenshot.",
    "ai-bubble": "The dashboard. Screenshot.",
    "cool-bench": "System map of the bench.",
    "robotic-arm-fea": "Mesh around the mounting bore. Ansys.",
    "flood-drone": "The assembled drone. Photo.",
    "robot-dog": "Left: the finished prototype. Right: the design render.",
    "interstellar-game": "From webcam frame to game input.",
}

PLAYS = [
    ("https://gasparamiune.github.io/ARGus/surface-test/", ("img", "argus/04_leg_closeup.webp"), "Game · 3D",
     "Drive ARGUS on the Moon", "The real rover CAD in three.js: drive it, switch design revisions, open every part."),
    ("https://gasparamiune.github.io/quantum-physics-book/", ("img", "quantum/home.webp"), "Interactive book",
     "Beat the quantum bosses", "Simulations, hint ladders and four final bosses for the exam."),
    ("https://gasparamiune.github.io/ai-buble/", ("img", "aibubble/home.webp"), "Dashboard",
     "Check the AI boom", "Eight triggers that would pop the AI investment boom, refreshed after every US market close."),
]

TIMELINE = [
    ("Now", "Turbocor compressor Failure Investigator, Danfoss", "Since Nov 2026. Oil-free magnetic-bearing compressors returned after a failure: diagnosis of six boards, full teardown and a root-cause report with photos for the customer."),
    ("Now", "Founder, PourStock", "Operations software for restaurants and hotels. Live prototype at pourstock.com."),
    ("2027", "BSc Mechatronics Engineering, SDU Sønderborg", "Final year. Graduating June 2027."),
    ("2021–26", "Restaurants and hotels, Italy and Denmark", "Manager, waiter and head waiter, Nov 2021 – Jul 2026. It is where PourStock comes from."),
    ("2017", "Programming Technician (Java)", "Technical secondary school diploma, Argentina."),
]
# CEFR level on a six-step scale (A1 = 1 ... C2 / native = 6)
LANGS = [("Spanish", 6, "Native"), ("English", 5, "C1"), ("Italian", 5, "C1"), ("Danish", 3, "B1"), ("Russian", 1, "A1")]
