import gradio as gr
import google.generativeai as genai
import os
import warnings
import json

# Suppress the deprecation warning from google.generativeai
warnings.filterwarnings('ignore', category=FutureWarning)

# Get API key from environment variable
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

# Demo recommendations (fallback for geographic restrictions)
DEMO_RECOMMENDATIONS = {
    ("Hourglass", "Female"): "Your balanced curves are perfect for fitted styles! Recommended: wrap dresses, belted silhouettes, bodycon tops. Colors: jewel tones, bold patterns.",
    ("Pear", "Female"): "Balance your lower half with A-line skirts and wide-leg pants. Recommended: statement tops, structured jackets, darker bottoms. Colors: light tops, dark bottoms.",
    ("Rectangle", "Female"): "Create curves with peplum tops and ruffles. Recommended: cinched waists, layered looks, horizontal stripes. Colors: pastels, monochrome with texture.",
    ("Apple", "Female"): "Minimize your midsection with wrap tops and longer cardigans. Recommended: V-necks, empire waists, A-line skirts. Colors: dark neutrals with bright accents.",
    ("Inverted Triangle", "Female"): "Balance broader shoulders with wide-leg and flared bottoms. Recommended: A-line skirts, palazzo pants, light-colored bottoms. Colors: dark tops, light bottoms.",
    ("Athletic", "Female"): "Add dimension with textured fabrics and layering. Recommended: cropped tops, oversized blazers, high-waisted bottoms. Colors: bold and contrasting.",
    ("Round", "Female"): "Define your waist with belts and structured fabrics. Recommended: wrap dresses, peplum tops, vertical lines. Colors: jewel tones, solid colors.",
    ("Hourglass", "Male"): "Showcase your balanced frame with fitted t-shirts and tapered trousers. Recommended: well-fitted suits, slim jeans. Colors: solid tones, subtle patterns.",
    ("Rectangle", "Male"): "Add depth with layering and textures. Recommended: cardigans, hoodies, patterned shirts. Colors: warm earth tones, patterns.",
}

def recommend_clothes(body_shape, height, gender, size):
    prompt = (
        f"I am a {gender} with a body shape of {body_shape}, height {height}, "
        f"and clothing size {size}. Suggest outfit recommendations that suit me. "
        f"Include clothing types, ideal fits, and color/style tips."
    )
    try:
        response = model.generate_content(prompt)
        return response.text
    except json.JSONDecodeError as e:
        if "User location is not supported" in str(e):
            key = (body_shape, gender)
            demo = DEMO_RECOMMENDATIONS.get(key, "Unable to generate recommendations. Please use a VPN or check API availability in your region.")
            return f"⚠️ API Geographic Restriction - Using Demo Recommendation:\n\n{demo}"
        return f"Error: {str(e)}"
    except Exception as e:
        error_msg = str(e)
        if "User location is not supported" in error_msg or "400" in error_msg:
            key = (body_shape, gender)
            demo = DEMO_RECOMMENDATIONS.get(key, "Unable to generate recommendations. Please use a VPN or check API availability in your region.")
            return f"⚠️ API Geographic Restriction - Using Demo Recommendation:\n\n{demo}"
        return f"Error: {error_msg}"

with gr.Blocks() as demo:
    gr.Markdown("# 👗 StyleMe AI – Clothing Recommendation App")
    with gr.Row():
        gender = gr.Dropdown(["Male", "Female", "Non-binary"], label="Gender")
        body_shape = gr.Dropdown(
            ["Hourglass", "Pear", "Rectangle", "Apple", "Inverted Triangle", "Athletic", "Round"],
            label="Body Shape"
        )
    with gr.Row():
        height = gr.Textbox(label="Height (in cm or feet)")
        size = gr.Dropdown(["XS", "S", "M", "L", "XL", "XXL"], label="Clothing Size")
    submit_btn = gr.Button("Recommend Clothes")
    output = gr.Textbox(label="Recommendations", lines=10)
    submit_btn.click(recommend_clothes, inputs=[body_shape, height, gender, size], outputs=output)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=int(os.getenv("PORT", 7860)))
