
import streamlit as st
from content_generator import generate_post

st.set_page_config(
    page_title="LinkedIn Content Agent",
    page_icon="🚀",
    layout="wide"
)

st.title("LinkedIn Content Creation Agent")

st.markdown(
    "Generate LinkedIn posts using pre-trained Style DNA."
)

topic = st.text_input(
    "Enter Topic",
    placeholder="e.g. AI Agents replacing customer support"
)

if st.button(
    "Generate Post",
    use_container_width=True
):

    if not topic.strip():

        st.warning(
            "Please enter a topic"
        )

    else:

        with st.spinner(
            "Generating..."
        ):

            result = generate_post(
                topic
            )

        st.success(
            "Post Generated Successfully"
        )

        st.text_area(
            "Generated Post",
            result,
            height=500
        )

        st.download_button(
            "Download Post",
            data=result,
            file_name="linkedin_post.txt",
            mime="text/plain"
        )

