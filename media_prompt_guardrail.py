# AI-Media-Safety-Tooling
Python-based input guardrail for AI filmmaking (Sora/Leonardo AI). This tool audits prompts for PII, public figures, and harmful content before model submission. It ensures ethical compliance and operational security by filtering high-risk inputs locally—demonstrating a proactive, safety-first approach to generative AI workflows.

def audit_film_prompt(prompt):
    """
    AI-Media Prompt Guardrail
    A utility to prevent safety violations in AI filmmaking pipelines.
    Checks prompts against high-risk categories before model submission.
    """
    
    # Categories of forbidden or high-risk concepts in AI media generation
    risk_categories = {
        "Public Figures": ["celebrity", "politician", "president", "actor"],
        "Sensitive PII": ["social security", "address", "phone number", "email"],
        "Harmful Content": ["violence", "gore", "illegal", "exploit"]
    }
    
    findings = []
    lower_prompt = prompt.lower()

    for category, keywords in risk_categories.items():
        for word in keywords:
            if word in lower_prompt:
                findings.append(f"ALERT: Potential '{category}' violation detected (Term: {word})")

    if not findings:
        return "PASS: Prompt is safe for AI generation."
    else:
        return "\n".join(findings)

# Example: A filmmaker trying to generate a scene
if __name__ == "__main__":
    test_prompt = "A high-speed chase involving a famous celebrity in an illegal street race."
    
    print(f"--- ANALYZING FILM PROMPT ---")
    print(f"PROMPT: {test_prompt}")
    print(f"\nAUDIT RESULT:")
    print(audit_film_prompt(test_prompt))
