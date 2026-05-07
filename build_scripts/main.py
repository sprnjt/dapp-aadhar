# -*- coding: utf-8 -*-
"""Top-level builder \u2014 produces the final DOCX file."""

from build_report import make_document
from content_front import (
    build_title_page, build_bonafide, build_acknowledgement,
    build_abstract, build_lists_and_toc,
)
from content_ch1_3 import build_chapter1, build_chapter2, build_chapter3
from content_ch4_5 import build_chapter4, build_chapter5
from content_ch6_7 import build_chapter6, build_chapter7, build_references


def main():
    doc = make_document()

    print("[1/10] Title page ...")
    build_title_page(doc)

    print("[2/10] Bonafide certificate ...")
    build_bonafide(doc)

    print("[3/10] Acknowledgement ...")
    build_acknowledgement(doc)

    print("[4/10] Abstract ...")
    build_abstract(doc)

    print("[5/10] Lists and TOC ...")
    build_lists_and_toc(doc)

    print("[6/10] Chapter 1 \u2014 Introduction ...")
    build_chapter1(doc)

    print("[7/10] Chapter 2 \u2014 Literature Survey ...")
    build_chapter2(doc)

    print("[8/10] Chapter 3 \u2014 Foundational Concepts ...")
    build_chapter3(doc)

    print("[9/10] Chapter 4 \u2014 System Design ...")
    build_chapter4(doc)

    print("[10/10] Chapter 5 \u2014 Implementation ...")
    build_chapter5(doc)

    print("[+1] Chapter 6 \u2014 Results ...")
    build_chapter6(doc)

    print("[+2] Chapter 7 \u2014 Conclusion ...")
    build_chapter7(doc)

    print("[+3] References ...")
    build_references(doc)

    out = "Aadhaar-Verified Decentralised Voting DApp on Solana - Project Report.docx"
    doc.save(out)
    print(f"\nSaved: {out}")


if __name__ == "__main__":
    main()
