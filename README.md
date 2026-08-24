
# Art to Tale 🎨📖

**Turn artwork into a description — story generation still to come.**  
Art to Tale is a Gradio web application that generates a caption for an uploaded image
using a pre-trained BLIP model.

> **Known gap:** the narrative step is not implemented. `generate_story()` in `model.py`
> returns the caption unchanged, so the app currently outputs a single descriptive line
> rather than a story. The upstream project this is based on used an OpenAI call to turn
> the caption into prose; that dependency was removed here and nothing has replaced it
> yet. Adding a local generation step is the intended next piece of work.

> **Inspired by:** [pic-to-story by sssingh](https://github.com/sssingh/pic-to-story/tree/main)

---

## Features

- Upload any image to inspire a story  
- Generation length control (30–200) — passed to the model as a token cap, not a word count  
- Creativity index to shape tone and language  
- Dark mode support  
- Built with Hugging Face’s BLIP model and Gradio interface  

---

## Requirements

- Python 3.8+
- `transformers`
- `gradio`
- `Pillow`
- `Pytorch`
- `torchvision`
- `huggingface_hub`
- `python-dotenv` — listed in `requirements.txt` but not currently imported

Pinned to Gradio 3 (`gradio==3.45.2`). The interface uses the Gradio 3 `_js=` argument,
renamed to `js=` in Gradio 4, so the app will not run unchanged on Gradio 4 or later.

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Model

Art to Tale uses the **BLIP (Bootstrapped Language Image Pretraining)** architecture to generate a descriptive caption from an image.

The current model used:
- **Model:** [`Sof22/image-caption-large-copy`](https://huggingface.co/Sof22/image-caption-large-copy)
- **Based on:** `Salesforce/blip-image-captioning-large`
- **Hosted on:** Hugging Face Model Hub

This model takes an image and generates a descriptive caption using a vision-language
transformer. The **creativity index** sets the sampling temperature. The **length**
slider sets `max_length` on the generation call, which counts tokens rather than words —
BLIP captions are short, so raising it has limited effect.

---

## Configuration

Settings are defined in `config.py` using a `dataclass`:

```python
@dataclass
class AppConfig:
    title = "Art to Tale Generator"
    theme = "freddyaboulton/dracula_revamped"
    css = "style.css"
```

---

## Running the App

Launch the app locally:

```bash
python app.py
```

This will start a Gradio server and open the interface in your browser.

### Sample Output

```
Running on local URL:  http://127.0.0.1:7860
Running on public URL: https://05ef9bcad68d489a5a.gradio.live
```

You can open either URL in your browser to interact with the app.

---

## How It Works

1. The user uploads an image.
2. A Hugging Face BLIP model generates a caption.
3. Word count and creativity are adjustable via sliders.
4. The caption is displayed in a text field.

---

## Project Structure

```
.
├── app.py                # Gradio app logic
├── model.py              # Image caption generation
├── config.py             # Application settings
├── style.css             # Custom CSS (optional)
├── requirements.txt      # Project dependencies
└── examples/
    └── example images 
```
