---
title: Frama-C
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, c, static-analysis, acsl, abstract-interpretation]
---

# Frama-C

> Frama-C is a platform of analyzers for C code. Eva finds undefined behavior, WP proves ACSL contracts, and E-ACSL checks them at run time.

## Overview

Frama-C combines analyses as plug-ins ([[frama-c-documentation]], `docs`). All claims in the wiki about it are the project's own.

## Key facts

- Current release: Frama-C 34.0 "Selenium", released 2026-12-14. The previous release is 33.0 "Arsenic" ([[frama-c-documentation]]).
- Eva uses sound abstract interpretation. It targets invalid memory access, uninitialized reads, integer overflow, division by zero, and dangling pointers within the supported class ([[frama-c-documentation]]).
- WP needs ACSL contracts and loop invariants. It makes one verification condition per annotation and uses Alt-Ergo, CVC5, and Z3. The page says solvers prove "up to 98%" of conditions on real case studies ([[frama-c-documentation]], `vendor-claim`).
- E-ACSL checks annotations during one execution. It gives no guarantee for other executions ([[frama-c-documentation]]).
- The page lists certification use for DO-178, IEC 60880, and Common Criteria EAL 6-7. The capture did not check these ([[frama-c-documentation]]).
- Harmonic names Frama-C as an open alternative to Aristotle for C ([[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]).

## Relationships

- Peers for C: [[cbmc]], [[saw-and-cryptol]], [[aristotle]]. Uses ACSL contracts ([[program-logics]]).
- Concepts: [[static-analysis]], [[memory-safety]], [[formal-verification]].

## Appears in

- [[frama-c-documentation]], [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]

## Contradictions / open questions

- Only two source pages cover Frama-C. The wiki has no case study of Frama-C on a security-relevant code base.
