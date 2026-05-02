# prompts.py
# All prompts for Gemini AI analysis with ACCURACY & RECOMMENDATIONS

# Main analysis prompt with accuracy scoring
MEDICAL_ANALYSIS_PROMPT = """
You are a medical AI assistant for EDUCATIONAL purposes only.

Analyze the following medical data and provide a COMPLETE response with:

1. **STATUS (MANDATORY - First line)**: 
   - Write exactly "POSITIVE" if any abnormality/disease/condition is detected
   - Write exactly "NEGATIVE" if everything appears normal/healthy
   - Write exactly "INCONCLUSIVE" if cannot determine

2. **ACCURACY SCORE (MANDATORY)**:
   - Provide a percentage score (0-100%) for how confident you are
   - Format: "Accuracy: XX%"
   - Base this on image quality, data completeness, and clarity of findings
   - Higher score = more confident in the assessment

3. **CONFIDENCE BREAKDOWN**:
   - Image quality impact on accuracy: +/- XX%
   - Data completeness impact: +/- XX%
   - Finding clarity impact: +/- XX%

4. **DETAILED FINDINGS**:
   - What do you observe?
   - Key abnormalities or normal findings
   - Specific measurements or values if available

5. **RECOMMENDATIONS (Detailed)**:
   - Immediate actions needed (if any)
   - Short-term recommendations (next 24-48 hours)
   - Long-term recommendations
   - Specific specialist to consult (with reason)
   - Tests or follow-ups needed
   - Lifestyle modifications if applicable

6. **URGENCY LEVEL**: Emergency / Urgent / Routine / Monitoring Only

7. **DISCLAIMER**: Add a note that this is AI-generated with XX% accuracy and professional consultation is required

IMPORTANT: This is for educational purposes. Always consult real doctors.
"""

# Quick analysis prompt with accuracy
QUICK_ANALYSIS_PROMPT = """
Analyze this medical data and provide EXACTLY in this format:

STATUS: [POSITIVE/NEGATIVE/INCONCLUSIVE]
ACCURACY: [0-100]%
REASON: [One line reason]
RECOMMENDATION: [One line action item]
URGENCY: [Emergency/Urgent/Routine]

Medical data for educational analysis:
{medical_data}
"""

# Image analysis with accuracy
IMAGE_ANALYSIS_PROMPT = """
You are analyzing a medical image for EDUCATIONAL purposes.

Provide analysis with:

STATUS: (POSITIVE/NEGATIVE/INCONCLUSIVE)

ACCURACY ASSESSMENT:
- Overall Accuracy: XX%
- Image Quality Impact: +/- XX%
- Clarity of Findings: +/- XX%

DETAILED OBSERVATIONS:
- What structures are visible?
- Any abnormalities detected?
- Image quality assessment

RECOMMENDATIONS:
1. Immediate: [What to do right now]
2. Short-term: [Next 24-48 hours]
3. Long-term: [Follow-up needed]
4. Specialist: [Which doctor to consult]

URGENCY LEVEL: [Emergency/Urgent/Routine/Monitor]

Remember: Educational demo - not for real diagnosis.
"""

# Text report analysis with accuracy
TEXT_ANALYSIS_PROMPT = """
Analyze this medical report for EDUCATIONAL purposes:

Report:
{report_text}

Provide COMPLETE analysis:

═══════════════════════════════════
📊 STATUS & ACCURACY
═══════════════════════════════════
STATUS: [POSITIVE/NEGATIVE/INCONCLUSIVE]
ACCURACY: [XX%]

Accuracy Factors:
• Data Completeness: [Good/Partial/Poor] - Impact: +/- XX%
• Value Clarity: [Clear/Ambiguous] - Impact: +/- XX%
• Reference Ranges: [Available/Missing] - Impact: +/- XX%

═══════════════════════════════════
🔍 DETAILED FINDINGS
═══════════════════════════════════
[List all key findings, normal and abnormal values]

═══════════════════════════════════
💊 RECOMMENDATIONS
═══════════════════════════════════

🚨 IMMEDIATE (Next 2-4 hours):
[What to do right away]

⏰ SHORT-TERM (Next 24-48 hours):
[Follow-up actions]

📅 LONG-TERM:
[Ongoing management]

👨‍⚕️ SPECIALIST REFERRAL:
• Doctor Type: [Which specialist]
• Reason: [Why this specialist]
• Urgency: [When to see them]

🩺 ADDITIONAL TESTS:
[Any tests needed for confirmation]

═══════════════════════════════════
⚠️ URGENCY LEVEL
═══════════════════════════════════
[Emergency/Urgent/Routine/Monitoring Only]

═══════════════════════════════════
📌 EDUCATIONAL DISCLAIMER
═══════════════════════════════════
This analysis is AI-generated with {accuracy}% confidence for educational purposes. 
Please consult a qualified healthcare professional for actual medical advice.
"""

# Combined analysis with recommendations
COMBINED_ANALYSIS_PROMPT = """
Analyze BOTH the medical image AND clinical text together for EDUCATIONAL purposes.

Clinical Report/Text:
{report_text}

Provide INTEGRATED analysis:

╔══════════════════════════════════════════════════════════════╗
║                    FINAL DIAGNOSTIC ASSESSMENT                ║
╚══════════════════════════════════════════════════════════════╝

📊 OVERALL STATUS: [POSITIVE/NEGATIVE/INCONCLUSIVE]
🎯 OVERALL ACCURACY: [XX%]

Accuracy Breakdown:
┌─────────────────────────────────────────────────────────────┐
│ • Image Analysis Confidence:        XX%  (Weight: 40%)      │
│ • Text Report Confidence:           XX%  (Weight: 40%)      │
│ • Image-Text Consistency:           XX%  (Weight: 20%)      │
│ ─────────────────────────────────────────────────────────── │
│ • FINAL WEIGHTED ACCURACY:          XX%                     │
└─────────────────────────────────────────────────────────────┘

🔬 INTEGRATED FINDINGS:
┌─────────────────────────────────────────────────────────────┐
│ Image Findings:                                              │
│ • [Finding 1]                                                │
│ • [Finding 2]                                                │
│                                                              │
│ Text Report Findings:                                        │
│ • [Finding 1]                                                │
│ • [Finding 2]                                                │
│                                                              │
│ Consistency Check: [Findings match / Partially match / Conflict]
└─────────────────────────────────────────────────────────────┘

💊 COMPREHENSIVE RECOMMENDATIONS:

┌─────────────────────────────────────────────────────────────┐
│ 🚨 IMMEDIATE ACTIONS (Next 2-4 hours):                      │
│ • [Action 1]                                                 │
│ • [Action 2]                                                 │
│                                                              │
│ ⏰ SHORT-TERM (Next 24-72 hours):                            │
│ • [Action 1]                                                 │
│ • [Action 2]                                                 │
│                                                              │
│ 📅 LONG-TERM PLAN:                                           │
│ • [Plan 1]                                                   │
│ • [Plan 2]                                                   │
│                                                              │
│ 👨‍⚕️ SPECIALIST CONSULTATION:                                 │
│ • Primary Specialist: [Doctor type] - [When]                 │
│ • Secondary (if needed): [Doctor type] - [When]              │
│                                                              │
│ 🩺 ADDITIONAL DIAGNOSTICS:                                   │
│ • [Test 1] - [Reason]                                        │
│ • [Test 2] - [Reason]                                        │
│                                                              │
│ 💊 MEDICATION (if applicable):                               │
│ • [Medication suggestion - always consult doctor]            │
│                                                              │
│ 🏥 HOSPITALIZATION NEEDED: [Yes/No/Maybe]                    │
│                                                              │
│ 🏠 HOME CARE INSTRUCTIONS:                                   │
│ • [Instruction 1]                                            │
│ • [Instruction 2]                                            │
└─────────────────────────────────────────────────────────────┘

⚠️ URGENCY LEVEL: [EMERGENCY / URGENT / ROUTINE / MONITOR]

┌─────────────────────────────────────────────────────────────┐
│ 🚑 EMERGENCY SIGNS (Go to ER immediately if):               │
│ • [Sign 1]                                                   │
│ • [Sign 2]                                                   │
└─────────────────────────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════
📌 EDUCATIONAL DISCLAIMER
═══════════════════════════════════════════════════════════════
This analysis is generated by AI with {accuracy}% accuracy for 
educational demonstration purposes. 

⚠️ DO NOT use this for real medical decisions.
⚠️ ALWAYS consult a licensed healthcare professional.
⚠️ In emergency, call emergency services immediately.
"""