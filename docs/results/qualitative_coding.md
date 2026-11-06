# Qualitative Thematic Analysis: Open-Ended Survey Responses

This document outlines the inductive thematic analysis (Braun & Clarke, 2006) conducted on the open-ended survey responses from the 18 participants.

## Phase 1 & 2: Familiarization and Initial Codes
The raw responses were reviewed across all groups (G1, G2, G3). The following initial codes were extracted from the participants' text:
- **Conciseness:** "shorter bits", "don't want long paragraphs", "too long", "concise", "shorter version".
- **Structure:** "logical structure", "well structured", "usage of lists".
- **Verification:** "practical example", "concrete example with expected output", "showing the repaired code".
- **Accuracy/Distrust:** "confident even if wrong", "technical inaccuracies", "logical flaw ", "extra changes", "would never trust it automatically".

## Phase 3 & 4: Theme Generation and Review
The initial codes were grouped into three overarching themes that explain *why* participants voted the way they did in the quantitative section:

1. **Theme 1: Cognitive Alignment Through Structure and Conciseness.**
   Developers prefer information that can be scanned quickly. Long, unconstrained reasoning (CoT/Free-form) causes cognitive overload.
2. **Theme 2: The Demand for Concrete Verification.**
   Developers require explicit before/after code snippets and expected outputs to verify the AI's claims.
3. **Theme 3: The Illusion of Confidence.**
   Developers maintain baseline skepticism because LLMs sound confident even when they make logical or technical errors. 

---

## Phase 6: Thesis Text (Section 5.7)


### 5.7 Qualitative Findings
An inductive thematic analysis was conducted on the open-ended survey responses to understand the reasoning behind participant preferences. Three primary themes emerged from the data providing deeper insight into how developers consume AI-generated explanations.

#### 5.7.1 Theme 1: Cognitive Alignment Through Structure and Conciseness
The most dominant theme across all groups was a strong preference for concise, well-structured information. Participants frequently expressed frustration with the long explanation texts showing that they preferred the "usage of lists, shorter bits of information." Long, stepwise reasoning traces (CoT) were often described as "too repetitive" and containing "unnecessary details." 

As one participant explicitly stated:
*"I don't want to be reading long paragraphs. I'd rather have a condensed version and if I lack knowledge, I can confirm it from other sources."*

This directly explains why structured explanations achieved the highest comprehension scores in the quantitative analysis. The headings and bullet points allowed developers to scan the explanation efficiently without cognitive overload.

#### 5.7.2 Theme 2: The Demand for Concrete Verification
Participants heavily valued explanations that included a "Before and After" code snippet and a concrete example of the expected output. When asked why they preferred a specific explanation, participants noted that it "provided a concrete example with the expected output" and that "showing the repaired code also made the explanation easier to verify." 

This highlights a critical requirement for XAI in software engineering that developers do not blindly trust natural language rationales. They require concrete evidence. Explanations that merely describe the change in code (like Free-form) force the developer to manually cross-reference the code whereas structured explanations provide the necessary verifiable evidence.

#### 5.7.3 Theme 3: The Illusion of Confidence and Baseline Skepticism
An important theme emerged regarding developer trust. Participants noted that although LLM explanations often contained "technical inaccuracies" or "extra changes," the model presented them with absolute confidence. One participant observed:

*"All the explanations are confident even if they would be wrong... I think it can be a useful tool... but I would never trust it to do it automatically."*

Another participant noted a "logical flaw in C's analytical derivation" (the CoT explanation). This perfectly aligns with the literature on plausibility vs. faithfulness (Jacovi & Goldberg, 2020). The LLM generates highly plausible, confident-sounding text that actually masks factual errors. This baseline skepticism explains why the Trust (L5) scores were uniformly low across all three styles in the quantitative results: developers inherently distrust the AI's explanation because they know the model can hallucinate.