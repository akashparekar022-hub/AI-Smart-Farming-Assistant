
def farming_chatbot(question):

    question = question.lower().strip()

    knowledge = {
        # English
        "sugarcane": "Sugarcane needs proper irrigation, balanced nutrition, weed control and suitable varieties.",
        "rice": "Rice requires suitable soil, proper water management and balanced fertilizers.",
        "tomato": "Tomato needs well-drained soil, proper spacing and regular irrigation.",
        "fertilizer": "Fertilizer requirements depend on crop, soil and growth stage. Get a soil test before deciding doses.",
        "irrigation": "Manage irrigation according to soil moisture, crop stage and weather.",
        "water": "Give water according to crop requirements, soil moisture and weather.",
        "disease": "Upload a clear crop leaf image in the Disease Detection section for an AI prediction.",
        "weather": "Check the Weather Information section for current weather and the seven-day forecast.",
        "hello": "Hello! Welcome to AI Smart Farming Assistant.",

        # Marathi
        "ऊस": "ऊस पिकासाठी योग्य जात, ठिबक सिंचन, संतुलित खत व्यवस्थापन आणि तण नियंत्रण महत्त्वाचे आहे.",
        "भात": "भात पिकासाठी योग्य पाणी व्यवस्थापन, चांगली जमीन आणि संतुलित खत व्यवस्थापन आवश्यक आहे.",
        "टोमॅटो": "टोमॅटो पिकासाठी चांगला निचरा होणारी जमीन, योग्य अंतर आणि नियमित पाणी व्यवस्थापन आवश्यक आहे.",
        "खत": "खताचे प्रमाण पिकाचा प्रकार, जमिनीची स्थिती आणि माती परीक्षणानुसार ठरवा.",
        "पाणी": "पिकाला जमिनीतील ओलावा, पिकाची अवस्था आणि हवामानानुसार पाणी द्या.",
        "सिंचन": "ठिबक किंवा इतर सिंचन पद्धतीने पिकाला गरजेनुसार पाणी द्या. पाणी साचू देऊ नका.",
        "रोग": "पिकाच्या पानाचा स्पष्ट फोटो Disease Detection विभागात अपलोड करा. AI रोगाचा अंदाज देईल.",
        "हवामान": "सध्याचे हवामान आणि सात दिवसांचा अंदाज Weather Information विभागात पाहा.",
        "नमस्कार": "नमस्कार! AI Smart Farming Assistant मध्ये तुमचे स्वागत आहे."
    }

    for keyword, answer in knowledge.items():
        if keyword in question:
            return answer

    return "माफ करा, या प्रश्नाचे उत्तर सध्या उपलब्ध नाही. दुसरा प्रश्न विचारा."


if __name__ == "__main__":

    print("AI Farming Chatbot")
    print("Type 'exit' to close.")

    while True:
        user_question = input("\nYou: ")

        if user_question.lower() == "exit":
            break

        print("\nChatbot:", farming_chatbot(user_question))
