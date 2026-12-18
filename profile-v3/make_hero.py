"""Generate the custom SVG header and execution pipeline in two color schemes."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from refresh import THEMES, svg, label
import xml.etree.ElementTree as ET
ROOT=Path(__file__).parent
for theme,(bg,fg,muted,accent,border) in THEMES.items():
    grid=''.join(f'<path d="M{x} 0V330" stroke="{border}" opacity=".36"/>' for x in range(0,1000,40))
    grid+=''.join(f'<path d="M0 {y}H1000" stroke="{border}" opacity=".36"/>' for y in range(0,330,40))
    hero=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 330" role="img" aria-labelledby="title desc">
<title id="title">Febin Francis · CodesbyFebin</title><desc id="desc">Systems engineering, AI infrastructure, sovereign systems and verifiable compute. Proof over promises.</desc>
<defs><clipPath id="clip"><rect x="1" y="1" width="998" height="328" rx="20"/></clipPath><linearGradient id="wash"><stop stop-color="{bg}"/><stop offset="1" stop-color="{border}"/></linearGradient></defs>
<style>@media (prefers-reduced-motion: reduce){{.pulse{{display:none}}}} </style>
<g clip-path="url(#clip)"><rect width="1000" height="330" fill="url(#wash)"/>{grid}
<g fill="none" stroke="{accent}" stroke-width="2" opacity=".6"><path d="M690 82H785V126H865V190H945"/><path d="M645 240H742V205H820V255H940"/><path d="M790 35V82M865 190V265"/></g>
<g fill="{accent}"><circle cx="785" cy="82" r="4"/><circle cx="865" cy="190" r="5"/><circle cx="742" cy="205" r="4"/><circle cx="820" cy="255" r="5"/></g>
<circle class="pulse" r="6" fill="{accent}"><animateMotion dur="6s" repeatCount="indefinite" path="M690 82H785V126H865V190H945"/></circle>
<circle class="pulse" r="5" fill="{accent}"><animateMotion dur="8s" repeatCount="indefinite" path="M645 240H742V205H820V255H940"/></circle>
<g font-family="Arial,Helvetica,sans-serif">{label(55,62,"CODESBYFEBIN  /  OPEN SOURCE ENGINEERING",accent,16,700)}
{label(51,139,"FEBIN FRANCIS",fg,61,700)}
{label(55,183,"AI infrastructure · Sovereign systems · Verifiable compute",muted,21)}
<path d="M55 215H570" stroke="{accent}" stroke-width="2"/>
{label(55,253,"PROOF > PROMISES",accent,28,700)}
{label(55,284,"BUILD · MEASURE · VERIFY · IMPROVE",muted,15,700)}</g>
<g transform="translate(840 75)" fill="none" stroke="{accent}" opacity=".9">
<path d="M0 40 L45 14 L90 40 L90 92 L45 118 L0 92Z" stroke-width="2"/>
<path d="M0 40L45 66L90 40M45 66V118" stroke-width="2"/>
<path d="M12 48L45 28L78 48L45 87Z" opacity=".5"/>
</g></g><rect x="1" y="1" width="998" height="328" rx="20" fill="none" stroke="{border}"/></svg>'''
    body=label(25,36,"EXECUTION MODEL",accent,17,700)
    stages=["INTENT","SIGN","POLICY","ADMIT?","EXECUTE","OBSERVE","VERIFY","EVIDENCE"]
    for i,s in enumerate(stages):
        x=25+i*120
        body+=f'<rect x="{x}" y="65" width="108" height="48" rx="9" fill="{border}"/>'
        body+=f'<text x="{x+54}" y="94" text-anchor="middle" fill="{fg}" font-size="13" font-weight="700">{s}</text>'
        if i<7: body+=f'<path d="M{x+109} 89h10l-4 -4m4 4l-4 4" stroke="{accent}" fill="none"/>'
    body+=label(25,150,"DESIRED ≠ ADMITTED ≠ EXECUTING ≠ OBSERVED ≠ VERIFIED",muted,17,700)
    pipeline=svg(theme,"Evidence-first execution model","Intent, sign, policy, admission decision, execute, observe, verify, evidence.",body,176)
    for name,value in [("hero",hero),("execution",pipeline)]:
        ET.fromstring(value)
        (ROOT/f"{name}-{theme}.svg").write_text(value+"\n")
