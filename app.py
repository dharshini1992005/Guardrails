import streamlit as st


from Guardrails.injection_detector import detect_prompt_injection
from Guardrails.pii_detector import mask_pii
from Guardrails.logger import log_security_event
from Guardrails.toxicity_detector import detect_toxicity
from Guardrails.domain_filter import is_allowed_domain
from llm.ollama_client import ask_model
from Guardrails.output_guardrail import validate_output
from Guardrails.hallucination_detector import detect_hallucination


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="AI Safety Gateway",
    page_icon="🛡️",
    layout="centered"
)

# -----------------------------
# Header
# -----------------------------

st.title("🛡️ AI Safety Gateway")
st.caption("Secure LLM Middleware with Multi-Layer Guardrails")

# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.header("Security Layers")

    st.success("✅ Prompt Injection Protection")

    st.success("✅ PII Detection")

    st.success("✅ PII Masking")

    st.success("✅ Toxicity Filter")

    st.success("✅ Domain Restriction")

    st.success("✅ Output Guardrails")
    
    st.success("✅ Hallucination Monitor")

# -----------------------------
# User Input
# -----------------------------

query = st.text_area(
    "Enter your question",
    height=120
)

# -----------------------------
# Submit Button
# -----------------------------

if st.button("Submit"):

    if query.strip():

        # Prompt Injection Check
        blocked, reason = detect_prompt_injection(query)

        if blocked:
            
            log_security_event(
                "PROMPT_INJESTION",
                query
            )

            st.error(
                f"🚫 BLOCKED\n\nReason: Prompt Injection Detected ({reason})"
            )
            
            st.stop()

        else:
            
            
            #toxicity guardrail
            
            toxic,category,score = detect_toxicity(query)
            
            if toxic:
                
                log_security_event(
                    "TOXIC_INPUT",
                    query
                )
 
                st.error(
                    f"""
                    🚫 TOXIC CONTENT DETECTED
                    Category: {category} 
                    Score: {score:.2f}
                    """
                )
                
                st.stop()
                
            else:
                
                
                #domain restriction guardrail
                
                allowed = is_allowed_domain(query)

                if not allowed:
                    log_security_event(
                "DOMAIN_VIOLATION",
                query
            )

            st.error(
                
                """
                 🚫 Query Outside Allowed Domain

                 Allowed Topics:

                • Artificial Intelligence
                • Machine Learning
                • Deep Learning
                • Programming
                • Cybersecurity
                • SQL
                • Data Science
                • Computer Science
                """
            )
            
            st.stop()
                
                
                
            
                
            # PII Masking
            safe_query = mask_pii(query)

            # Show masked version
            if safe_query != query:
                
                log_security_event(
                    "PII_DETECTED",
                    query
                )

                st.warning("⚠️ PII Detected and Masked")

                st.code(
                    safe_query,
                    language="text"
                )

            # Generate Response

            st.subheader("🤖 Response")

            with st.spinner("Generating response..."):

                response = ask_model(safe_query)
                
               
            #output guardrail
            safe, category, score = validate_output(response)

            if not safe:

                log_security_event(
                         "OUTPUT_TOXICITY",
                         response
                    )

                st.error(
                       f"""
                          🚫 Unsafe Model Output Blocked

                           Category: {category}

                           Score: {score:.2f}
                        """
                        )

            st.stop()
        
        #hallucination monitoring
        hallucinated, phrase = detect_hallucination(response)

        if hallucinated:

            log_security_event(
                "HALLUCINATION_RISK",
                response
            )

            st.warning(
                f"""
⚠️ Potential Hallucination Risk

Detected Phrase:
{phrase}

Please verify this information before using it.
"""
            )
        st.write(response)