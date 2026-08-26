import os
import base64
from dotenv import load_dotenv
from flask import Flask, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Nano Banana 2 (Gemini 3.1 Flash Image) is optimized for high-speed editing
#MODEL_ID = "gemini-3.1-flash-image"
MODEL_ID = "gemini-2.5-flash-image"

@app.route('/')
def index():
    return open('index.html',encoding='utf-8').read()

@app.route('/style', methods=['POST'])
def style_image():
    try:
        data = request.json
        # Extract base64 image and convert to bytes
        image_b64 = data['image'].split(',')[1]
        image_bytes = base64.b64decode(image_b64)
        
        styles = data['styles']
        
        # Craft the prompt using the selected presets
        prompt = (
            f"Modify this person's photo with these styles: "
            f"Hair: {styles['hair']}, Glasses: {styles['glass']}, Skin Tone: {styles['skin']}. Background: {styles['background']}. "
            "Maintain the person's identity and facial structure."
        )

        # Call the Gemini 3.1 Image Generation/Editing pipeline
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=[
                prompt,
                types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg")
            ],
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE"]
            )
        )

        # Search the response parts for the generated image
        for part in response.candidates[0].content.parts:
            if part.inline_data:
                # Re-encode to base64 to send back to the browser
                new_image_b64 = base64.b64encode(part.inline_data.data).decode('utf-8')
                return jsonify({"styled_image": f"data:image/jpeg;base64,{new_image_b64}"})

        return jsonify({"error": "AI refused to generate an image (Safety Filter)."}), 400

    except Exception as e:
        print(f"Server Error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Fix for Render: Use PORT env var if available, else default to 5000
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
    #app.run(debug=True, host='0.0.0.0', port=port,  ssl_context="adhoc")
