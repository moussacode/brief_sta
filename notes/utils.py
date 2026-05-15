from PIL import Image
import pytesseract
import ollama

pytesseract.pytesseract.tesseract_cmd = r"C:\Users\7MAKSACOD PC\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"


def extract_text(image_path):

    image = Image.open(image_path)
    image = image.convert("L")
    text = pytesseract.image_to_string( image)

    return text

def ask_ollama(prompt):

    response = ollama.chat(
        model="mistral",
        messages=[
            {
                "role": "user", 
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]

def analyze_text(text, categorie, description=""):

    prompt = f"""
        {categorie.prompt_template}

        CONTEXTE UTILISATEUR :
        {description}

        TEXTE OCR :
        {text}
        """
    result = ask_ollama(prompt)
    return result

def process_image(image_path,categorie,contenu):

    # Extraction du texte de l'image
    text = extract_text(image_path)

    # Analyse du texte par l'IA
    result = analyze_text(text,categorie,contenu)

    return result ,text
