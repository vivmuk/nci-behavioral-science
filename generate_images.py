#!/usr/bin/env python3
import urllib.request, json, base64, os, time

API_KEY = "VENICE_INFERENCE_KEY_g9lMRHQtrPlonwmkZO9l81SiYCZfPN3QmxCR0Z-usc"
OUT_DIR = "/home/vivgates/.openclaw/workspace/nci-course/images"
os.makedirs(OUT_DIR, exist_ok=True)

def generate(filename, prompt, seed):
    path = os.path.join(OUT_DIR, filename)
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        print(f"⏭  {filename} (already exists)")
        return
    data = json.dumps({
        "model": "nano-banana-2",
        "prompt": prompt,
        "aspect_ratio": "16:9",
        "seed": seed,
        "steps": 1
    }).encode()
    req = urllib.request.Request(
        "https://api.venice.ai/api/v1/image/generate",
        data=data,
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    )
    resp = urllib.request.urlopen(req, timeout=120)
    result = json.loads(resp.read())
    if "images" in result:
        img_b64 = result["images"][0]
    elif "data" in result:
        img_b64 = result["data"]
    else:
        print(f"✗ {filename} - unexpected response: {list(result.keys())}")
        return
    if isinstance(img_b64, list):
        img_b64 = img_b64[0]
    img_data = base64.b64decode(img_b64)
    with open(path, "wb") as f:
        f.write(img_data)
    print(f"✓ {filename} ({len(img_data):,} bytes)")
    time.sleep(3)

images = [
    ("hero-banner.png", 5001, "Epic dark military intelligence academy hero image. A human silhouette with neural network pattern overlaid on their profile, surrounded by floating behavioral data points, micro-expression diagrams, and influence vectors. Deep black background with gold and amber glowing accents. Text overlay area left blank. Professional, elite, cinematic quality. Neuro-Cognitive Intelligence academy aesthetic."),
    ("lesson-baseline.png", 5002, "Scientific infographic: Establishing Behavioral Baseline. Split diagram showing Normal State on left vs Deviation on right. Shows body posture, facial zones, vocal tone graph, eye movement patterns. Annotated with scientific labels. Dark navy background, gold annotation lines, clinical precision aesthetic. Educational infographic style."),
    ("lesson-micro-expressions.png", 5003, "Scientific infographic: The 7 Universal Micro-Expressions. Seven facial emotion diagrams arranged in a grid: Anger, Disgust, Fear, Happiness, Sadness, Surprise, Contempt. Each face shows key muscle groups highlighted. Duration label 1/25 to 1/5 second. Dark background, gold labels, clinical neuroscience style."),
    ("lesson-pcp-model.png", 5004, "Educational diagram: The Predictive Compliance Protocol PCP Model. Three-stage circular flow: Stage 1 PRIME establish rapport and priming conditions, Stage 2 COMPRESS introduce compliance trigger, Stage 3 PULL execute influence. Each stage with icon and sub-bullets. Dark background, gold and teal accent colors, elite intelligence training aesthetic."),
    ("lesson-fate-model.png", 5005, "Scientific framework diagram: The FATE Model for behavioral assessment. Four quadrants labeled F Fear response indicators, A Aggression markers, T Trust signals, E Engagement level. Central intersection point shows composite reading. Behavioral indicators listed in each quadrant. Dark background, crimson and gold accents, military intelligence style."),
    ("lesson-bte.png", 5006, "Scientific infographic: Behavioral Table of Elements. Periodic-table style grid showing behavioral elements organized by category: Comfort Behaviors, Pacifying Behaviors, Dominance Displays, Submission Signals, Deception Indicators, Stress Responses. Each element has a 2-letter symbol, behavioral name, intensity rating. Dark background, gold grid lines, elegant scientific design."),
    ("lesson-6mx.png", 5007, "Infographic: The Six-Minute X-Ray Behavior Profiling System. Timeline diagram showing a 6-minute interaction broken into phases. Minutes 1-2 Baseline Collection, Minutes 2-3 Probing Questions, Minutes 3-4 Stress Induction, Minutes 4-5 Cluster Analysis, Minutes 5-6 Profile Synthesis. Dark background with stopwatch motif, gold timeline, teal phase highlights."),
    ("lesson-deception.png", 5008, "Educational infographic: Science of Deception Detection. Shows three channels: Verbal what they say, Vocal how they say it, Visual body language. For each channel shows reliable vs unreliable deception cues based on research. Includes accuracy statistics. Truth bias phenomenon explained. Dark navy background, red and green indicators for reliable vs unreliable, clinical data visualization style."),
    ("lesson-cognitive-bias.png", 5009, "Scientific infographic: Cognitive Biases in Decision Making. Circular brain diagram with 8 cognitive biases shown as sectors: Confirmation Bias, Anchoring Effect, Availability Heuristic, Social Proof, Authority Bias, Scarcity Effect, Reciprocity, Commitment-Consistency. Each sector shows the bias mechanism and influence application. Dark background, amber sector highlights, neuroscience aesthetic."),
    ("lesson-influence-pyramid.png", 5010, "Infographic: The Influence Hierarchy Pyramid. 5 levels from base to apex: Level 1 Rapport foundation, Level 2 Trust credibility, Level 3 Authority expertise signals, Level 4 Compliance specific asks, Level 5 Commitment identity-level change. Each level shows key techniques. Gold pyramid on dark background, amber glow, elite persuasion science."),
    ("lesson-elicitation.png", 5011, "Educational infographic: Intelligence Elicitation Techniques. Eight technique cards arranged in a grid: Flattery, Provocative Statement, Bracketing, Deliberate False Statement, Feigned Ignorance, Quid Pro Quo, Assumed Knowledge, Third Party. Each card shows the technique mechanism and trigger conditions. Dark background, military intelligence aesthetic, gold cards."),
    ("lesson-neurology-influence.png", 5012, "Scientific diagram: Neurology of Influence. Human brain cross-section showing key regions: Prefrontal Cortex rational analysis, Amygdala emotional response and fear, Hippocampus memory and context, Nucleus Accumbens reward, Anterior Cingulate conflict detection. Arrows show how influence bypasses rational analysis via emotional pathways. Dark background, gold brain anatomy labels, neuroscience style."),
    ("lesson-authority-triangle.png", 5013, "Diagram: The Authority Triangle. Three vertices: Competence demonstrated skill and knowledge, Character integrity and values signals, Care genuine interest in others. Triangle interior shows Authentic Authority Zone. Outside triangle shows what happens when each element is missing. Dark background, gold triangle with amber glow, elite leadership aesthetic."),
    ("lesson-linguistics.png", 5014, "Infographic: Linguistic Influence Architecture. Shows sentence structure analysis with influence patterns highlighted. Examples of embedded commands, presuppositions, tag questions, nominalization, and pacing-and-leading in formatted text boxes. Arrows show how language patterns bypass critical factor. Dark background, teal text highlights, gold analysis brackets."),
    ("lesson-6axis.png", 5015, "Scientific diagram: The 6-Axis Behavioral Model. Three-dimensional axis system with 6 behavioral poles: Dominant/Submissive axis vertical, Approach/Avoidance axis horizontal, Comfort/Discomfort axis depth. Human figure at center. Behavioral indicators shown at each pole. Dark background, gold 3D axes, amber data points, elite behavioral science aesthetic."),
    ("lesson-identity-influence.png", 5016, "Infographic: Identity-Based Influence Model. Concentric circles from inside out: Core Values, Beliefs, Attitudes, Behaviors, Actions. Shows how influence at each level produces different durability of behavior change. Arrows showing deep vs surface influence. Identity lock-in mechanism labeled. Dark background, gold concentric rings, amber highlights."),
]

print(f"Generating {len(images)} images...")
for filename, seed, prompt in images:
    try:
        generate(filename, prompt, seed)
    except Exception as e:
        print(f"✗ {filename} - ERROR: {e}")
        time.sleep(5)

print("\nDone!")
for f in sorted(os.listdir(OUT_DIR)):
    size = os.path.getsize(os.path.join(OUT_DIR, f))
    print(f"  {f}: {size:,} bytes")
