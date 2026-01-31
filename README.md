# Image Captionizer

A lightweight Streamlit web application for generating natural-language captions and descriptions for images using OpenAI’s multimodal models.

The project is intentionally minimalistic: upload an image, provide a prompt, and receive a model-generated textual description of the image.

---

## Features

* Image upload (`.png`, `.jpg`, `.jpeg`)
* Image preview directly in the browser
* Custom text prompt to guide the caption generation
* Uses OpenAI’s multimodal API (image + text input)
* Simple, clean Streamlit interface

---

## Tech Stack

* **Python 3.10+**
* **Streamlit** – UI and app framework
* **OpenAI API** – image understanding and caption generation
* **Pillow (PIL)** – image handling
* **python-dotenv** – environment variable management


---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/mzivro/img-captionizer.git
cd img-captionizer
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate  # Linux / macOS
venv\Scripts\activate     # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=<Your OpenAI API key>
```

The application uses `python-dotenv` to load the key automatically.

---

## Running the App

Start the Streamlit application with:

```bash
streamlit run src/main.py
```

The app will open in your browser (usually at `http://localhost:8501`).

---

## How It Works

1. The user uploads an image via the Streamlit interface.
2. The image is encoded to Base64 in memory.
3. A prompt (e.g. *"What’s in the image?"*) is combined with the image.
4. Both text and image are sent to OpenAI’s multimodal model.
5. The model’s textual output is displayed in the UI.

---

## Example Prompts

* "What's in the image?"
* "Describe this image in detail."
* "What objects and actions are visible?"
* "Generate a creative short story for this image."
* "Generate a funny meme-style caption for this image."

---

## Limitations & Notes

* Requires a valid OpenAI API key.
* Image size and quality affect latency and results.
* No image persistence — everything is kept in session memory.

---

## License

MIT License. Feel free to use, modify, and build upon this project.
