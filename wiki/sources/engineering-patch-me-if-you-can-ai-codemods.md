---
title: "Patch Me If You Can: AI Codemods for Secure-by-Default Android Apps"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Pascal Hartig (Engineering at Meta)
date: 2026-03-13
source_url: https://engineering.fb.com/2026/03/13/android/ai-codemods-secure-by-default-android-apps-meta-tech-podcast/
source_path: raw/engineering-patch-me-if-you-can-ai-codemods.md
source_id: S020
publisher: Engineering at Meta
evidence: vendor-claim
tags: [meta, android, secure-by-default, codemods, podcast]
---

# Patch Me If You Can: AI Codemods for Secure-by-Default Android Apps

> A short Meta post that introduces a podcast episode about secure-by-default Android frameworks and AI-generated migration patches.

## Summary

This page is a show note, not a technical report. It states Meta's two-part approach: wrap unsafe Android APIs in secure-by-default frameworks, then use generative AI to move existing call sites to those frameworks. Meta reports the system can propose, validate, and submit patches across millions of lines with little friction for code owners.

The substance is in the audio and in the linked written post. This capture covers only the text on the page. It holds no figures.

## Key points

- Problem: one class of vulnerability can repeat across hundreds of call sites in a multi-app codebase.
- Strategy part 1: secure-by-default frameworks that wrap unsafe OS APIs.
- Strategy part 2: generative AI that migrates existing code to the frameworks.
- Meta claims an end-to-end flow of propose, validate, and submit.

## Practical takeaways

- Fix a vulnerability class once in a wrapper API, then migrate call sites with a codemod. Do not patch each site by hand.
- Send migration patches to the code owner for a one-click review, as Meta describes. See the written post for the loop details.
- For design and validation details, use [[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]], not this page.

## Entities

[[meta]]

## Concepts

[[secure-by-design]], [[ai-patching]], [[secure-coding]]

## Notable claims & data

- Meta claims the system can propose, validate, and submit security patches across millions of lines. The page gives no evidence for the claim.

## Connections

- [[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]] is the written post with the framework design and AI workflow that this podcast discusses.
