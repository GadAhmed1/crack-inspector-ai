# AI Concrete Crack Inspector

## Application Screenshots

![Screenshot 1](./screen%201.png)
<br>
![Screenshot 2](./screen%202.png)
<br>
![Screenshot 3](./screen%203.png)

A simple computer vision web app that helps site engineers do a quick initial check on concrete cracks using just a photo from a phone or laptop.

## What is this project?

When engineers see a crack in a concrete wall, beam, or column on site, they need to quickly decide if it is just a harmless surface crack in the paint/plaster or a serious structural crack that needs an expert right away.

Instead of training a deep learning model from scratch on thousands of photos, this project uses a multimodal Vision AI model (**Gemini 4 Hydrogen** via the Google GenAI API). You upload a photo, and the AI inspects it like a structural engineer and gives an immediate report.

## How it works

1. The user opens the **Streamlit** web app on a laptop or mobile browser.
2. They upload a picture (`.jpg`, `.jpeg`, or `.png`) of a concrete surface.
3. Python opens the image using **Pillow** and sends it along with a structured civil engineering prompt to Google's **Gemini Vision** API (`gemini-4-hydrogen`).
4. The app displays:
   - Whether a crack is detected or not.
   - The likely initial crack type (e.g., hairline/surface, shrinkage, vertical, diagonal shear, or spalling).
   - A severity rating (**Low**, **Medium**, or **High**).
   - A quick checklist of 3 to 5 practical next steps to follow up on site.

## Project Files

```text
crack-inspector-ai/
│
├── test_images/        # Sample crack photos used for testing
├── app.py              # Main Streamlit interface + Gemini Vision API call
├── .env                # Stores the secret GEMINI_API_KEY (not uploaded to GitHub)
├── .gitignore          # Tells Git to ignore .env and cache files
├── requirements.txt    # Python libraries needed to run the app
└── README.md           # Project documentation
```

## How to run it

1. Install the required libraries:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file in the main folder and add your free API key from Google AI Studio:
```env
GEMINI_API_KEY=your_api_key_here
```

3. Run the Streamlit app:
```bash
streamlit run app.py
```