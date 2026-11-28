import streamlit as st

from api_demo import CampaignRequestError, load_openrouter_config, request_campaign
from solution import solve


def main():
    st.set_page_config(page_title="AI Marketing Campaign Assistant")
    st.title("AI Marketing Campaign Assistant")

    with st.form("campaign"):
        product = st.text_input("Product name")
        audience = st.text_input("Target audience")
        budget = st.text_input("Marketing budget", placeholder="1200.50")
        submitted = st.form_submit_button("Generate Campaign")

    if not submitted:
        return

    try:
        prompt = solve(product, audience, budget)
    except ValueError as error:
        st.error(str(error))
        return

    with st.expander("View generated prompt"):
        st.code(prompt, language="text")

    try:
        config = load_openrouter_config()
        with st.spinner("Generating your campaign…"):
            content, usage = request_campaign(prompt, config)
    except CampaignRequestError as error:
        st.error(str(error))
        return

    if content and content.strip():
        st.subheader("AI-generated marketing strategy")
        st.markdown(content)
    else:
        st.warning("OpenRouter returned no campaign text. Try generating again.")

    if usage is not None:
        st.caption(
            f"Token usage: {usage.prompt_tokens} input · "
            f"{usage.completion_tokens} output · {usage.total_tokens} total"
        )


if __name__ == "__main__":
    main()
