import streamlit as st

from model import Model
from PIL import Image


class ImgCaptionizer:
    """
    Streamlit-based web application for generating textual captions
    or descriptions for uploaded images using a multimodal language model.

    The class manages the full application lifecycle, including UI layout,
    session state, user input handling, and displaying model outputs.
    """

    def __init__(self):
        """
        Initialize the Streamlit application and session state.

        Sets page configuration, application title, and initializes
        persistent session variables used across reruns:
        - model: instance of the Model wrapper
        - img_bin: uploaded image file (binary)
        - image: PIL.Image object for preview
        - output: generated caption text
        """
        st.set_page_config(page_title="Image Captionizer", layout="centered")
        st.title("Image Caption Generator")

        if "submitted" not in st.session_state:
            st.session_state.submitted = False

        if "model" not in st.session_state:
            st.session_state.model = None

        if "img_bin" not in st.session_state:
            st.session_state.img_bin = None

        if "image" not in st.session_state:
            st.session_state.image = None

        if "output" not in st.session_state:
            st.session_state.output = None

    def run(self):
        """
        Run the Streamlit application.

        This method orchestrates the rendering of all UI sections
        in the correct order:
        - image upload
        - image preview
        - prompt input
        - output display
        """
        self._submit_section()

        if st.session_state.submitted:
            self._upload_section()
            self._view_section()
            self._prompt_section()
            self._output_section()

    def _submit_section(self):
        api_key = st.text_input("Enter your OpenAI API key")
        model = st.text_input("Enter OpenAI model", value="gpt-4.1-mini")

        if st.button("Submit", width="stretch"):
            try:
                st.session_state.model = Model(api_key, model)

                st.session_state.submitted = True
            except Exception as e:
                st.session_state.submitted = False

                st.error(f"An error has occured: {e}")

    def _upload_section(self):
        """
        Render the image upload section.

        Allows the user to upload an image file and stores both
        the raw binary and PIL image representation in session state.
        """
        uploaded_file = st.file_uploader(
            "Upload an image", type=["png", "jpg", "jpeg"], max_upload_size=50
        )

        if uploaded_file is not None:
            st.session_state.img_bin = uploaded_file
            st.session_state.image = Image.open(uploaded_file)

    def _view_section(self):
        """
        Render the image preview section.

        Displays the uploaded image if it exists in session state.
        """
        if st.session_state.image is not None:
            st.image(st.session_state.image, width="stretch")

    def _prompt_section(self):
        """
        Render the text prompt input section.

        Uses a Streamlit form to collect a user-defined prompt
        that guides the image caption generation.
        """
        with st.form("Input"):
            prompt = st.text_input("Enter prompt", value="What's in the image?")
            submitted = st.form_submit_button("Send", width="stretch")

        if submitted:
            self._on_send(prompt)

    def _output_section(self):
        """
        Render the model output section.

        Displays the generated caption or description
        as preformatted text once available.
        """
        if st.session_state.output is not None:
            st.code(st.session_state.output, language="text", wrap_lines=True)

    def _on_send(self, prompt):
        """
        Handle prompt submission and model inference.

        Parameters
        ----------
        prompt : str
            User-provided text prompt guiding the caption generation.

        Notes
        -----
        If no image has been uploaded, an error message is shown
        and the request is aborted.
        """
        if st.session_state.img_bin is None:
            st.error("Load an image first!")
            return

        st.session_state.output = st.session_state.model.send(
            st.session_state.img_bin, prompt
        )

        st.rerun()
