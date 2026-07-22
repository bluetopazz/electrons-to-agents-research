#!/usr/bin/env python3
"""Build the corrected E2A public note from one structured content source."""

from __future__ import annotations

import hashlib
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_PATH = ROOT / "papers" / "ELECTRONS_TO_AGENTS.md"
PDF_PATH = ROOT / "papers" / "electrons-to-agents.pdf"
SUMS_PATH = ROOT / "papers" / "SHA256SUMS"

PAPER = colors.HexColor("#F5EFE1")
INK = colors.HexColor("#1E1E1C")
MUTED = colors.HexColor("#66665F")
LINE = colors.HexColor("#C8C2B5")
ORANGE = colors.HexColor("#FF5A1F")
WHITE = colors.HexColor("#FFFDF7")

CANONICAL_CLAIM = (
    "Explicit state representation does not inherently or uniquely make "
    "computation faster. Equally capable conventional systems can reproduce "
    "the same incremental transition work. The supported advantages are "
    "conditional: exact modeled reuse, compact counterfactual storage, reduced "
    "validation or materialization overhead, governed transitions, and "
    "fallback when locality disappears."
)

EVIDENCE_ROWS = [
    (
        "03",
        "Capability control",
        "Conventional stateful software matched all seven lifecycle capabilities.",
        "E2A unifies; it does not uniquely create them.",
    ),
    (
        "04",
        "Original timing",
        "23.5% lower median phase latency against the original persistent-map control.",
        "Valid local measurement, not intrinsic speed evidence.",
    ),
    (
        "13",
        "Predictive state",
        "20 confirmation and 20 stress seeds; 18.66 vs 352.8 mean exact evaluations.",
        "Bounded software mechanism; no broad predictive claim.",
    ),
    (
        "14",
        "Fairer control",
        "Zero modeled semantic failures; 1.2122x executed work; 0.0145 branch-byte ratio.",
        "Semantic pass, efficiency fail.",
    ),
    (
        "15",
        "Equal propagation",
        "1.0000x executed work, 0.1534 inspection ratio, 0.0525 branch-byte ratio.",
        "Work parity; storage and validation differences remain.",
    ),
    (
        "15L",
        "Secondary timing",
        "0.6965 latency ratio on the stable two-worker recovery subset.",
        "Post-preregistration subset; implementation-specific.",
    ),
]

SUPPORTED = [
    "Exact modeled reuse when state is sufficient and dependencies are complete.",
    "Compact counterfactual branches through shared immutable state and deltas.",
    "Reduced inspection or materialization in selected implementations.",
    "Evidence-bound proposals, authorization, fallback, abstention, and modeled rollback.",
]

NOT_CLAIMED = [
    "Inherent or universal speed from explicit state representation.",
    "A capability unavailable to equally capable conventional systems.",
    "Physical optical speed, energy, fabrication, or production advantage.",
    "Production security or rollback of unmodeled external effects.",
]


def markdown_document() -> str:
    evidence = "\n".join(
        f"| {case} | {question} | {result} | {boundary} |"
        for case, question, result, boundary in EVIDENCE_ROWS
    )
    supported = "\n".join(f"- {item}" for item in SUPPORTED)
    not_claimed = "\n".join(f"- {item}" for item in NOT_CLAIMED)
    return f"""# Electrons to Agents

## Governed State, Fair Controls, and Bounded Counterfactual Execution

**Ronnie Mack - Ronnie's Lab - July 21, 2026**<br>
**Version 1.1.0 - corrected public research note - not peer reviewed**

## Abstract

Electrons to Agents (E2A) studies whether explicit state, evidence,
authorization, numerical execution, and governed decisions can remain connected
across a heterogeneous software stack. The corrected evidence rejects an
intrinsic state-representation speed claim. Strong conventional systems can
reproduce the lifecycle capabilities and the same adaptive transition work when
they receive equivalent dependencies and propagation semantics. E2A retains a
bounded systems contribution: one representation can preserve modeled semantic
continuity, compact counterfactual branches, reduce selected validation or
materialization costs, and bind numerical candidates to evidence, policy,
approval, fallback, and modeled rollback. These results are software and
simulator evidence, not production, security, or physical-hardware claims.

## Canonical claim

> {CANONICAL_CLAIM}

## Why the interpretation changed

Case 03 showed that ordinary stateful software can reproduce the seven declared
lifecycle capabilities. Case 04 then measured a local latency advantage against
its original persistent-map control. That result remains historically valid,
but it did not isolate representation as the cause.

Case 14 introduced a stronger dynamic-slice control. The state-space virtual
machine preserved modeled semantics and compact branching but executed 21.22%
more transition work. Case 15 repaired the routing policy and gave the
conventional control equivalent permission dependencies, value stabilization,
and adaptive propagation. Executed transition work then became equal. Remaining
differences came from immutable trace-block reuse, node inspection, and branch
representation.

## Evidence sequence

| Case | Question | Public result | Boundary |
| --- | --- | --- | --- |
{evidence}

## System contract

```text
declared modeled state
  -> complete affected closure or full replay
  -> authorized numerical projection
  -> authenticated candidate surface
  -> evidence-backed proposal
  -> approval, commit, modeled rollback, or abstention
```

The numerical layer never receives unrestricted identity, evidence, or commit
authority. The governed host preserves those responsibilities and may use an
exact path or abstain when a semantic, numerical, or trust gate fails.

## What remains supported

{supported}

## What is not claimed

{not_claimed}

## Open work

The next gates are independent reproduction, fully preregistered order-balanced
timing, independently implemented controls, less favorable locality regimes,
distributed and nondeterministic state, and external-effect semantics. The
separate formal-core draft remains unpublished pending independent proof review.

See `CORRECTION.md`, `EVIDENCE_LEDGER.md`, `LIMITATIONS.md`, and
`evidence/case-summary.csv` for the complete public claim boundary.
"""


def page_chrome(canvas, doc) -> None:
    canvas.saveState()
    canvas.setFillColor(PAPER)
    canvas.rect(0, 0, letter[0], letter[1], fill=1, stroke=0)
    canvas.setFillColor(ORANGE)
    canvas.roundRect(0.62 * inch, 0.42 * inch, 0.27 * inch, 0.07 * inch, 2, fill=1, stroke=0)
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.45)
    canvas.line(0.62 * inch, 0.58 * inch, 7.88 * inch, 0.58 * inch)
    canvas.setFillColor(MUTED)
    canvas.setFont("Courier", 7)
    canvas.drawString(0.62 * inch, 10.45 * inch, "RONNIE'S LAB / PUBLIC RESEARCH NOTE")
    canvas.drawRightString(7.88 * inch, 10.45 * inch, f"E2A / {doc.page:02d}")
    canvas.drawString(1.02 * inch, 0.43 * inch, "corrected record / evidence before posture")
    canvas.drawRightString(7.88 * inch, 0.43 * inch, "July 21, 2026")
    canvas.restoreState()


def styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "Title", parent=base["Title"], fontName="Helvetica-Bold",
            fontSize=27, leading=29, textColor=INK, alignment=TA_LEFT,
            spaceAfter=7,
        ),
        "subtitle": ParagraphStyle(
            "Subtitle", parent=base["Normal"], fontName="Courier",
            fontSize=10.5, leading=13, textColor=MUTED, spaceAfter=16,
        ),
        "section": ParagraphStyle(
            "Section", parent=base["Heading2"], fontName="Courier-Bold",
            fontSize=11, leading=13, textColor=INK, spaceBefore=9, spaceAfter=6,
        ),
        "body": ParagraphStyle(
            "Body", parent=base["BodyText"], fontName="Helvetica",
            fontSize=8.4, leading=11.4, textColor=INK, spaceAfter=6,
        ),
        "small": ParagraphStyle(
            "Small", parent=base["BodyText"], fontName="Helvetica",
            fontSize=7.4, leading=9.5, textColor=INK,
        ),
        "meta": ParagraphStyle(
            "Meta", parent=base["BodyText"], fontName="Courier",
            fontSize=7.2, leading=9, textColor=MUTED,
        ),
        "claim": ParagraphStyle(
            "Claim", parent=base["BodyText"], fontName="Helvetica-Bold",
            fontSize=10, leading=14, textColor=INK,
        ),
    }


def bullet_table(items, style):
    data = [[Paragraph("<font color='#FF5A1F'>-</font>", style), Paragraph(item, style)] for item in items]
    table = Table(data, colWidths=[0.16 * inch, 3.18 * inch], hAlign="LEFT")
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return table


def build_pdf() -> None:
    s = styles()
    doc = SimpleDocTemplate(
        str(PDF_PATH), pagesize=letter, leftMargin=0.62 * inch,
        rightMargin=0.62 * inch, topMargin=0.72 * inch, bottomMargin=0.74 * inch,
        title="Electrons to Agents", author="Ronnie Mack, Ronnie's Lab",
    )
    story = [
        Spacer(1, 0.08 * inch),
        Paragraph("ELECTRONS TO AGENTS", s["title"]),
        Paragraph("Governed State, Fair Controls, and Bounded Counterfactual Execution", s["subtitle"]),
        Paragraph("VERSION 1.1.0 / CORRECTED PUBLIC RESEARCH NOTE / NOT PEER REVIEWED", s["meta"]),
        Spacer(1, 0.08 * inch),
        Paragraph("01 / CORRECTED CLAIM", s["section"]),
    ]
    claim_box = Table([[Paragraph(CANONICAL_CLAIM, s["claim"])]], colWidths=[7.05 * inch])
    claim_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), WHITE),
        ("BOX", (0, 0), (-1, -1), 0.7, LINE),
        ("LINEBEFORE", (0, 0), (0, -1), 4, ORANGE),
        ("LEFTPADDING", (0, 0), (-1, -1), 13),
        ("RIGHTPADDING", (0, 0), (-1, -1), 13),
        ("TOPPADDING", (0, 0), (-1, -1), 11),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 11),
    ]))
    story += [
        claim_box,
        Paragraph("02 / WHAT CHANGED", s["section"]),
        Paragraph(
            "The original public note combined a bounded Python timing result with a broader state-aware systems story. Later fair-control experiments separated those claims. A conventional stateful system reproduced the lifecycle capabilities; a stronger dynamic-slice control erased the proposed transition-work advantage; and an equally adaptive control matched executed work exactly.",
            s["body"],
        ),
        Paragraph(
            "The E2A contribution is therefore not automatic speed. It is a bounded composition of explicit modeled state, exact reuse, compact branches, authorization, evidence, numerical containment, and governed lifecycle behavior.",
            s["body"],
        ),
        Paragraph("03 / SYSTEM CONTRACT", s["section"]),
    ]
    contract = [
        ["MODELED STATE", "AFFECTED CLOSURE", "AUTHORIZED VIEW", "GOVERNED DECISION"],
        ["state + revision", "reuse or replay", "projection + evidence", "approve / commit / abstain"],
    ]
    contract_table = Table(contract, colWidths=[1.76 * inch] * 4)
    contract_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), INK),
        ("TEXTCOLOR", (0, 0), (-1, 0), PAPER),
        ("FONTNAME", (0, 0), (-1, 0), "Courier-Bold"),
        ("FONTNAME", (0, 1), (-1, 1), "Courier"),
        ("FONTSIZE", (0, 0), (-1, -1), 6.6),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.45, LINE),
        ("BACKGROUND", (0, 1), (-1, 1), WHITE),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story += [
        contract_table,
        Spacer(1, 0.08 * inch),
        Paragraph(
            "Identity, unrestricted evidence, and commit authority remain on the governed host. Unsupported numerical regimes use an exact path; trust failures abstain without candidate access.",
            s["body"],
        ),
        PageBreak(),
        Paragraph("04 / FAIR-CONTROL EVIDENCE SEQUENCE", s["section"]),
    ]

    evidence_data = [[
        Paragraph("CASE", s["meta"]), Paragraph("QUESTION", s["meta"]),
        Paragraph("OBSERVED RESULT", s["meta"]), Paragraph("INTERPRETATION", s["meta"]),
    ]]
    for case, question, result, boundary in EVIDENCE_ROWS:
        evidence_data.append([
            Paragraph(case, s["meta"]), Paragraph(question, s["small"]),
            Paragraph(result, s["small"]), Paragraph(boundary, s["small"]),
        ])
    evidence_table = Table(evidence_data, colWidths=[0.42 * inch, 1.25 * inch, 3.15 * inch, 2.22 * inch], repeatRows=1)
    evidence_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), INK),
        ("TEXTCOLOR", (0, 0), (-1, 0), PAPER),
        ("GRID", (0, 0), (-1, -1), 0.35, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 1), (-1, -1), WHITE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, colors.HexColor("#F0EBDD")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story += [
        evidence_table,
        Paragraph("05 / THE CORRECTION", s["section"]),
        Paragraph(
            "Case 04 remains a valid local benchmark: the resident overlay measured 23.5% lower median phase latency against its original Python persistent-map control. That comparison did not isolate explicit state representation as the cause, and it cannot support an inherent speed claim.",
            s["body"],
        ),
        Paragraph(
            "Case 14 made the control stronger and exposed a regression: the state-space VM executed 1.2122 times as much transition work. Case 15 then gave the conventional system equivalent dependency granularity, value stabilization, and adaptive propagation. Executed work became 1.0000 times the control. Remaining differences were inspection and branch-storage mechanisms.",
            s["body"],
        ),
        Paragraph(
            "Case 15 also measured a 0.6965 latency ratio, but that number is secondary. After a host crash, the accepted timing population was restricted post-preregistration to confirmation seeds 16010-16020 generated under a stable two-worker configuration.",
            s["body"],
        ),
        Paragraph("06 / PREDICTIVE EVIDENCE", s["section"]),
        Paragraph(
            "Case 13 now includes 20 confirmation and 20 stress seeds. The predictive representation matched the strong planning objective within the declared bound while reducing mean exact evaluations from 352.8 to 18.66. The representation was distilled on development data and remains a bounded software result, not a broad predictive or hardware claim.",
            s["body"],
        ),
        PageBreak(),
        Paragraph("07 / WHAT REMAINS", s["section"]),
    ]
    columns = Table([
        [Paragraph("SUPPORTED", s["meta"]), Paragraph("NOT CLAIMED", s["meta"])],
        [bullet_table(SUPPORTED, s["small"]), bullet_table(NOT_CLAIMED, s["small"])],
    ], colWidths=[3.48 * inch, 3.48 * inch])
    columns.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), INK),
        ("TEXTCOLOR", (0, 0), (-1, 0), PAPER),
        ("BACKGROUND", (0, 1), (-1, 1), WHITE),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE),
        ("INNERGRID", (0, 0), (-1, -1), 0.35, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    story += [
        columns,
        Paragraph("08 / RESEARCH POSTURE", s["section"]),
        Paragraph(
            "The negative results improve the architecture. E2A should be evaluated as a disciplined composition and execution boundary, not as a label that earns speed by definition. Every performance statement must name the control, workload, demanded output, locality regime, and measurement boundary.",
            s["body"],
        ),
        Paragraph(
            "The strongest next tests are independent reproduction, order-balanced timing, independently implemented controls, less favorable locality, distributed and nondeterministic state, and explicit semantics for external effects. The separate formal-core draft remains unpublished pending independent proof review.",
            s["body"],
        ),
        Paragraph("09 / SOURCE RECORD", s["section"]),
        KeepTogether([
            Paragraph("Canonical public files", s["meta"]),
            Paragraph(
                "CORRECTION.md / CLAIM.md / EVIDENCE_LEDGER.md / LIMITATIONS.md / evidence/case-summary.csv",
                s["body"],
            ),
            Paragraph(
                "Public research note, version 1.1.0. Software and simulator evidence. Not peer reviewed. Released under CC BY-NC 4.0.",
                s["body"],
            ),
        ]),
    ]
    doc.build(story, onFirstPage=page_chrome, onLaterPages=page_chrome)


def main() -> None:
    MARKDOWN_PATH.write_text(markdown_document(), encoding="utf-8")
    build_pdf()
    digest = hashlib.sha256(PDF_PATH.read_bytes()).hexdigest()
    SUMS_PATH.write_text(f"{digest}  {PDF_PATH.name}\n", encoding="ascii")
    print(f"Built {PDF_PATH}")


if __name__ == "__main__":
    main()
