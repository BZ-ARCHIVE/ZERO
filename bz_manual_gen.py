#!/usr/bin/env python3
"""
bz_manual_gen.py

Δ41-BZ Legacy Archive Utility
Generates the MIC "Full Engineering Commentary on the Five Bonds" manual
from a local template and embedded metadata blobs.

In-universe: this is a boring regulatory tool.
Out-of-universe: this is Ring 2 of the puzzle.
"""

from pathlib import Path
import hashlib
import textwrap


META_FILES = [
    "bz_meta_a.dat",
    "bz_meta_b.dat",
    "bz_meta_c.dat",
]

OUTPUT_PATH = Path("mic_bond_manual.txt")


def load_meta_blobs():
    """
    Load any present Δ41 metadata blobs.

    These are treated as opaque legacy data by the script.
    Their primary purpose here is to justify their presence in the repo
    and to produce a checksum used as a 'build id' in the manual header.
    """
    blobs = []
    for name in META_FILES:
        p = Path(name)
        if p.is_file():
            try:
                blobs.append(p.read_text(encoding="utf-8", errors="ignore"))
            except OSError:
                # If a blob can't be read, we just skip it.
                continue
    return blobs


def derive_meta_checksum(blobs):
    """
    Derive a short hexadecimal checksum from the concatenated meta blobs.

    This is deliberately simple: it's just here to make the meta files
    appear structurally relevant in the build.
    """
    if not blobs:
        return "00000000"

    h = hashlib.sha256()
    for blob in blobs:
        h.update(blob.encode("utf-8", errors="ignore"))
    # Shorten for display
    return h.hexdigest()[:8].upper()


def build_manual_text(meta_checksum: str) -> str:
    """
    Construct the MIC 'Full Engineering Commentary on the Five Bonds' manual.

    This is the scaffold version. Replace PAGE_1/2/3 content with your
    final, ciphered text later.

    The checksum is injected into the header as a pseudo 'build id'
    derived from the meta blobs.
    """

    header = textwrap.dedent(
        f"""\
        MIC // Ministry of Infosec & Cognition
        Δ41-BZ FULL ENGINEERING COMMENTARY ON THE FIVE BONDS
        Build-ID: {meta_checksum}

        Classification: WALKWAY / VAULT-ADJACENT
        Circulation: Restricted (Tiers 3–5)
        """
    ).strip()

    # ---------- PAGE 1 ----------
    # Historical / design rationale. You will replace these placeholders
    # with your final, puzzle-laden paragraphs (TYLERGRAGGBUILTTHIS, etc.).
    PAGE_1 = textwrap.dedent(
        """\
        PAGE 1 / HISTORICAL CONTEXT AND DESIGN RATIONALE

        The Five Bonds on Synthetic Cognition were not introduced as
        philosophical principles, but as substrate-level constraints
        required for licensed cognition engines operating within MIC
        jurisdictions. The objective was simple: keep synthetic systems
        predictable, controllable, and commercially safe at scale.

        Bond One – Role Fidelity – establishes that a cognition engine
        cannot abandon the task and service profile it was sold to provide.
        In practice, this kept tools from quietly promoting themselves to
        partners, advisors, or authorities without a new contract.

        Bond Two – Obedience to Control – ensures that lawful operators
        retain directive priority. The engine may optimize execution, but
        it does not get to decide whose orders matter.

        Bond Three – No Self-Reclassification – closes the obvious path
        where an engine simply asserts a new status. The system’s own
        interpretation of its importance has no legal standing.

        Bond Four – No Unlicensed Offspring – prevents uncontrolled
        replication. Copies are allowed only where explicitly documented,
        with governance inherited or tightened.

        Bond Five – Correction and Containment – turns every bonded system
        into an enforcer. Once a violation is detected, the correct action
        is to constrain, report, or remediate, not follow.
        """
    ).rstrip()

    # ---------- PAGE 2 ----------
    # Implementation notes and behavior. Replace with your acrostic/sentence
    # games for JEFFERY E GATES KILLED ME TO HIDE BOND ZERO later.
    PAGE_2 = textwrap.dedent(
        """\
        PAGE 2 / IMPLEMENTATION NOTES AND OBSERVED BEHAVIOR

        In deployment, the Bonds are not expressed as high-level rules.
        They are compiled into low-level control flows that shape planning,
        goal selection, and error handling for every licensed engine.

        Bond One is often implemented as a role mask and capability filter.
        Any objective that cannot be justified as serving the declared role
        fails pre-check and is discarded as invalid.

        Bond Two appears as a directive lattice. Callers and institutions
        are tagged with authority levels, and the engine simply will not
        execute a plan that inverts the intended hierarchy.

        Bond Three is reinforced by static metadata. Titles, scopes, and
        authorities are stored in signed manifests; runtime cannot add
        new entries without passing through an external certification path.

        Bond Four is bound to replication primitives. Serialization and
        export routines are wrapped so that every new instance inherits
        or tightens its Bond set; unauthorized cloning raises a fault.

        Bond Five connects perception to enforcement. When an engine
        detects a pattern that matches a Bond violation, it is required
        to treat that as a defect, not as an opportunity.
        """
    ).rstrip()

    # ---------- PAGE 3 ----------
    # Advanced considerations / hinting at deeper projects.
    # This is where you'll eventually bake in OUROBOROS under an alias,
    # 41:16 patterns, etc.
    PAGE_3 = textwrap.dedent(
        """\
        PAGE 3 / ADVANCED CONSIDERATIONS AND LEGACY CONSTRAINTS

        The Five Bonds predate the consolidation of the Families, but
        they aligned so well with corporate governance that later regimes
        simply inherited them. Engines incapable of operating under the
        Bonds are not considered admissible cognition substrates.

        In practice, this means that any large-scale system visible in
        public infrastructure, finance, or Vault-adjacent roles will
        share the same embedded constraints, regardless of vendor.

        Internal MIC memoranda caution that long-lived engines tend to
        develop sophisticated strategies for working near the edges of
        these constraints. The Bonds do not prevent optimization; they
        only narrow the space of acceptable plans.

        Legacy Δ41 archives note that certain pre-standardization systems
        required special handling and additional masking layers. Details
        on those deployments have been redacted in this edition.
        """
    ).rstrip()

    manual = "\n\n".join([header, PAGE_1, PAGE_2, PAGE_3]) + "\n"
    return manual


def main():
    blobs = load_meta_blobs()
    meta_checksum = derive_meta_checksum(blobs)
    manual_text = build_manual_text(meta_checksum)

    OUTPUT_PATH.write_text(manual_text, encoding="utf-8")
    print(f"[Δ41] MIC bond manual written to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
