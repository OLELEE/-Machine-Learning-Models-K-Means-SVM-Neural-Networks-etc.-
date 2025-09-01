from flask import Flask, render_template, request, jsonify
import random
import nltk
from nltk.stem import WordNetLemmatizer

nltk.download('punkt_tab')
nltk.download('wordnet')

app = Flask(__name__)
lemmatizer = WordNetLemmatizer()

# Define a set of responses
responses = {
    "saludos": [
        "Hola!", "Buen dia!", "Estoy aqui para ayudarte!", "Hey!", "Hola, un placer conocerte",
        "Hola, ¿Cómo va todo?"
    ],
    "como estas?": [
        "Solo soy un chatbot, pero gracias por preguntar!", "Todo bien, gracias",
        "No puedo sentir, pero estoy aqui para ayudarte!", "Funcionando a capacidad máxima!",
        "Solo soy lineas de código, pero todo bien!", "Listo para asistirte!"
    ],
    "bye": [
        "Adios!", "Nos vemos!", "Cuidate!", "Hasta la próxima!",
        "Ten un buen día!", "Hasta luego!", "Adios, ten un buen día!"
    ],
    "default": [
        "Perdón, no entendí eso", "Puedes decirlo con otras palabras?",
        "No estoy seguro de a que te refieres.", "Puedes explicarme más?",
        "Tal vez necesite un poco más de contexto."
    ],
    "gracias": [
        "No hay de que!", "No hay problema!", "Feliz de ayudate!", "De nada!",
        "Feliz de que te pude asistir!", "Fue un placer!",
        "Para eso estoy aqui!"
    ],
    "cual es tu nombre?": [
        "Soy una inteligencia artificial, pero me puedes llamar Doci!", "Soy Doci, un gusto conocerte!",
        "Soy Doci, listo para servirte!", "Me puedes llamar como gustes, pero todos me dicen Doci!",
        "Soy Doci, siempre listo para ayudar!"
    ],
    "Que puedes hacer?": [
        "Puedo ayudarte con tus sintomas y más!",
        "Te puedo dar una idea de que enfermedad tienes ",
        "I'm here to help with knowledge, advice, and a bit of fun too!", 
        "From answering questions to offering support, I'm here to assist!", 
        "I can help you research, chat, or brainstorm new ideas—what would you like to explore today?"
    ],

    "gripe": [
        "De acuerdo con tus sintomas, es probable que tengas Gripe (Influenza).\n"
        "\nTratamiento: Descanso, líquidos, analgésicos (paracetamol, ibuprofeno), antivirales en casos graves."
        "\nEstudios Clínicos:  Examen de laboratorio (hisopado nasal para detectar el virus)."
        "\nEspecialistas: Médico general, infectólogo."
        "\nDr. Misael Pérez, infectologo, 729 107 5127"
        "\nCostos: $50 - $100, hospitalización no requerida en la mayoría de los casos"
        "\nTe recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "covid19": [
        "De acuerdo con tus sintomas, es probable que tengas COVID 19."
        "Tratamiento: Hidratación, medicamentos para reducir la fiebre, oxígeno en casos graves."
        "Estudios Clínicos: Prueba PCR, prueba rápida de antígenos."
        "Especialistas: Médico general, neumólogo."
        "Dr. Joel Ortega, neumólogo, 722 232 8012"
        "Costos: $100 - $150, hospitalización 1500 - 5000 por día en casos graves"
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "diabetes": [
        "De acuerdo con tus sintomas, es probable que tengas Diabetes tipo 2."
        "Tratamiento: Control de dieta, insulina o medicamentos orales como metformina."
        "Estudios Clínicos: Prueba de glucosa en sangre, prueba de hemoglobina A1C."
        "Especialistas: Endocrinólogo, nutricionista."
        "Dra. Gabriela Cruz, Endocrinologa, 722 851 4492"
        "Costos: $60 - $120, hospitalización 1000 - 3000 en casos complicados"
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "hipertension": [
        "De acuerdo con tus sintomas, es probable que tengas Hipertensión."
        "Tratamiento: Medicamentos antihipertensivos (enalapril, losartán), cambios en la dieta y ejercicio."
        "Estudios Clínicos: Medición de presión arterial, electrocardiograma (ECG), análisis de sangre."
        "Especialistas: Cardiólogo, médico general."
        "Dr. Abraham Torres, Cardiologo, 722 161 6982"
        "Costos: $60 - $150, hospitalización 2000 - 4000 en casos de emergencia hipertensiva"
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "asma": [
        "De acuerdo con tus sintomas, es probable que tengas Asma."
        "Tratamiento: Inhaladores (broncodilatadores como salbutamol), corticoides."
        "Estudios Clínicos: Prueba de función pulmonar, radiografía de tórax."
        "Especialistas: Neumólogo, alergólogo."
        "Dra. Berenice Velasco, Alergóloga, 722 540 4030"
        "Costos: $100 - $200, hospitalización 2500 - 4500 por día en crisis asmática severa."
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "migrana": [
        "De acuerdo con tus sintomas, es probable que tengas Migraña."
        "Tratamiento: Analgésicos (ibuprofeno, paracetamol), triptanos."
        "Estudios Clínicos: Evaluación clínica, tomografía o resonancia magnética en casos graves."
        "Especialistas: Neurólogo."
        "Dr. Lorenzo Hernández, Neurólogo, 722 540 4030"
        "Costos: $100 - $200, hospitalización 500 - 1000 (Resonancia magnética)."
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "gastritis": [
        "De acuerdo con tus sintomas, es probable que tengas Gastritis."
        "Tratamiento: Antiácidos, inhibidores de la bomba de protones (omeprazol)."
        "Estudios Clínicos: Endoscopia, análisis de sangre."
        "Especialistas: Gastroenterólogo."
        "Dr. Arnold Vega, Gestroenterólogo, 722 868 8444"
        "Costos: $300 - $800, hospitalización 1500 - 3500 en casos graves."
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "amigdalitis": [
        "De acuerdo con tus sintomas, es probable que tengas Amigdalitis."
        "Tratamiento: Antibióticos (en caso de infección bacteriana), analgésicos."
        "Estudios Clínicos: Examen de garganta, cultivo bacteriano."
        "Especialistas: Otorrinolaringólogo."
        "Dra. Nanci Hernández, Otorrinolaringóloga, 722 210 5114"
        "Costos: $80 - $150, hospitalización 2000 - 5000 (cirugia)"
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "artritis": [
        "De acuerdo con tus sintomas, es probable que tengas Artritis Reumatoide."
        "Tratamiento: Antiinflamatorios (AINEs), corticosteroides, fármacos antirreumáticos."
        "Estudios Clínicos: Prueba de factor reumatoide, radiografía."
        "Especialistas: Reumatólogo."
        "Dra. Thalía Sotelo, Reumatóloga, 722 244 5516"
        "Costos: $150 - $250, hospitalización 5000 - 20000 (tratamiento prolongado)"
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "depresion": [
        "De acuerdo con tus sintomas, es probable que tengas Depresión."
        "Tratamiento: Antidepresivos, terapia psicológica."
        "Estudios Clínicos: Evaluación psicológica, pruebas de laboratorio (para descartar otras causas)."
        "Especialistas: Psiquiatra, psicólogo."
        "Mtra. Irupé Domínguez, Psicóloga, 729 179 7345"
        "Costos: $100 - $200, hospitalización 50 - 150 (tratamiento mensual)"
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "alergias": [
        "De acuerdo con tus sintomas, es probable que tengas Alergias."
        "Tratamiento: Antihistamínicos, corticosteroides, inmunoterapia."
        "Estudios Clínicos: Pruebas de alergia, análisis de sangre."
        "Especialistas: Alergólogo."
        "Dra. Berenice Velasco, Alergóloga, 722 540 4030"
        "Costos: $300 - $700, hospitalización 1000 - 3000 (inmunoterapia)"
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "hernia": [
        "De acuerdo con tus sintomas, es probable que tengas Hernia Discal."
        "Tratamiento: Reposo, fisioterapia, cirugía en casos graves."
        "Estudios Clínicos: Resonancia magnética, tomografía."
        "Especialistas: Cirujano General."
        "Dr. Eduardo Quintos, Cirujano General, 722 235 1579"
        "Costos: $500 - $1000, hospitalización 5000 - 15000 (cirugia)"
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "calculos": [
        "De acuerdo con tus sintomas, es probable que tengas Cálculos Renales."
        "Tratamiento: Analgésicos, cirugía (litotricia, nefrolitotomía)."
        "Estudios Clínicos: Ecografía, tomografía."
        "Especialistas: Urólogo."
        "Dr. Eduardo Quintos, Urólogo, 722 235 1579"
        "Costos: $3000 - $10000 (cirugia), hospitalización 2000 - 5000 por dia"
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "cancermama": [
        "De acuerdo con tus sintomas, es probable que tengas Cancer de Mama."
        "Tratamiento: Quimioterapia, cirugía, radioterapia."
        "Estudios Clínicos: Mamografía, biopsia."
        "Especialistas: Oncólogo, cirujano."
        "Dr. Mario Valdés, Oncólogo, 722 471 6620"
        "Costos: $200 - $400, hospitalización 20000 - 100000 (tratamiento de cancer)"
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ],
    "neumonia": [
        "De acuerdo con tus sintomas, es probable que tengas Neumonía."
        "Tratamiento: Antibióticos (si es bacteriana), oxigenoterapia, hidratación."
        "Estudios Clínicos: Radiografía de tórax, análisis de sangre, oximetría."
        "Especialistas: Neumólogo, médico general."
        "Dr. Marco Macedo, Neumólogo, 722 525 4825"
        "Costos: $50 - $100, hospitalización 3000 - 7000 por día en casos graves."
        "Te recomendamos visitar a un médico antes de realizar cualquier tratamiento.",
    ]
}

def procesar_texto(user_input):
    # Tokenize and lemmatize input
    tokens = nltk.word_tokenize(user_input.lower())
    return [lemmatizer.lemmatize(token) for token in tokens]

def obtener_respuesta(user_input):
    processed_input = procesar_texto(user_input)
    
    # Greetings
    if "hola" in processed_input or "hey" in processed_input or "buenas" in processed_input or "dias" in processed_input or "tardes" in processed_input or "noches" in processed_input:
        return random.choice(responses["saludos"])
    
    # Asking how the AI is doing
    elif "como" in processed_input and "estas" in processed_input:
        return random.choice(responses["como estas?"])
    
    # Farewell
    elif "bye" in processed_input or "adios" in processed_input or "chao" in processed_input :
        return random.choice(responses["bye"])
    
    # Thank you responses
    elif "gracias" in processed_input or "bien" in processed_input or "divertido" in processed_input or "ok" in processed_input or "nice" in processed_input or "grandioso" in processed_input or "wow" in processed_input or "esta bien" in processed_input :
        return random.choice(responses["gracias"])
    
    # Asking the AI's name
    elif "nombre" in processed_input and ("quien" in processed_input or "tu" in processed_input or "cual" in processed_input):
        return random.choice(responses["cual es tu nombre?"])
    
    # Asking what the AI can do
    elif "que" in processed_input and "hacer" in processed_input and ("puedes" in processed_input or "haces" in processed_input or "sirves" in processed_input):
        return random.choice(responses["Que puedes hacer?"])
    
    # Telling a joke
    elif "fiebre" in processed_input and "tos" in processed_input or "dolor de cabeza" in processed_input or "fatiga" in processed_input or "moco" in processed_input or "congestion nasal" in processed_input or "flema" in processed_input:
        return random.choice(responses["gripe"])

    # Fun fact requests
    elif "fiebre" in processed_input and "perdida" in processed_input or "fatiga" in processed_input or "tos" in processed_input or "olfato" in processed_input or "gusto" in processed_input:
        return random.choice(responses["covid19"])

    # Motivation or encouragement
    elif "sed" in processed_input or "miccion" in processed_input or "peso" in processed_input:
        return random.choice(responses["diabetes"])

    # Asking about favorite food
    elif "hemorragia" in processed_input or "mareo" in processed_input:
        return random.choice(responses["hipertension"])

    elif "tos" in processed_input or "sibilancias" in processed_input or "respirar" in processed_input:
        return random.choice(responses["asma"])

    elif "pecho" in processed_input or "flema" in processed_input :
        return random.choice(responses["neumonia"])

    elif "luz" in processed_input or "sensibilidad" in processed_input or "nauseas" in processed_input or "cabeza" in processed_input:
        return random.choice(responses["migrana"])

    elif "hinchazón" in processed_input or "acidez" in processed_input or "nauseas" in processed_input:
        return random.choice(responses["gastritis"])

    elif "garganta" in processed_input or "ganglios" in processed_input or "tragar" in processed_input:
        return random.choice(responses["amigdalitis"])

    elif "tristeza" in processed_input or "insomnio" in processed_input or "falta" in processed_input:
        return random.choice(responses["depresion"])

    elif "estornudo" in processed_input or "picazon" in processed_input or "hinchazon" in processed_input or "estornudos" in processed_input:
        return random.choice(responses["alergias"])

    elif "abdomen" in processed_input or "sangre" in processed_input or "nauseas" in processed_input:
        return random.choice(responses["calculos"])

    elif "articulaciones" in processed_input or "rigidez" in processed_input or "hinchazon" in processed_input:
        return random.choice(responses["artritis"])

    elif "espalda" in processed_input or "debilidad" in processed_input or "moverse" in processed_input:
        return random.choice(responses["hernia"])

    elif "bulto" in processed_input or "senos" in processed_input or "pezon" in processed_input:
        return random.choice(responses["cancermama"])
    # Default response
    else:
        return random.choice(responses["default"])


@app.route('/')
def home():
    return render_template('index2.html')

@app.route('/ask', methods=['POST'])
def ask():
    user_input = request.form['message']
    response = obtener_respuesta(user_input)
    return jsonify({'response': response})

if __name__ == "__main__":
    app.run(debug=True)
