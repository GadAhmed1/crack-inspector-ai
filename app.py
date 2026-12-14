import os
import streamlit as st
from PIL import Image
from dotenv import load_dotenv
from google import genai


load_dotenv()
key=os.getenv("GEMINI_API_KEY")


st.title("Concrete Crack Inspector")
st.write("Upload a photo of a concrete wall or column to check for cracks.")


if not key:
    st.error("API key is missing! Check your .env file.")
    st.stop()


client = genai.Client(api_key=key)


uploaded = st.file_uploader("Choose an image (from phone or laptop)", type=["jpg", "jpeg", "png"])


if uploaded is not None:
    img = Image.open(uploaded)
    # st.write(img.size)
    st.image(img, caption="Uploaded image", width=450)

    btn = st.button("Inspect Image")

    if btn:
        my_prompt = """
        You are a civil and structural engineer inspecting concrete.
        Look at this photo carefully and tell me:
        1. Is there a concrete crack in the image? (Yes / No / Not clear)
        2. If yes, what is the initial type of crack? (for example: surface/hairline plaster crack, shrinkage crack, vertical crack, diagonal shear crack, settlement crack, or spalling/rust).
        3. Severity level: Low (cosmetic/surface), Medium (needs monitoring), or High (structural concern - needs specialist inspection).
        4. Give a quick checklist of 3 to 5 simple next steps for the site engineer.

        Keep your answer clear, short, and easy to read.
        """

        # backup models in case one gets 503 busy error
        models_list = ["gemini-3.8-flash", "gemini-3.5-flash-lite", "gemini-4-hydrogen", "gemini-3.6-flash"]

        with st.spinner("Analyzing the photo..."):
            res = None
            last_err = ""

            for m in models_list:
                try:
                    res = client.models.generate_content(
                        model=m,
                        contents=[my_prompt, img]
                    )
                    break
                except Exception as e:
                    last_err = str(e)
                    continue

            if res is not None:
                st.write("---")
                st.subheader("Inspection Result:")
                st.markdown(res.text)
            else:
                st.error(f"Something went wrong: {last_err}")


st.write("")
st.caption("Note: This is only an initial AI helper. For serious structural cracks, always call a specialist engineer.")